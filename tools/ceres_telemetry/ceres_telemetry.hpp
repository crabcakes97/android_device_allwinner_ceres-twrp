/* SPDX-License-Identifier: GPL-3.0-or-later */
#pragma once

#include <dirent.h>
#include <fstream>
#include <string>

namespace ceres_telemetry {
inline std::string read(const std::string& path) {
    std::ifstream in(path);
    std::string line;
    if (!std::getline(in, line)) return {};
    const auto first = line.find_first_not_of(" \t\r");
    if (first == std::string::npos) return {};
    return line.substr(first, line.find_last_not_of(" \t\r") - first + 1);
}

inline bool number(const std::string& text, int lo, int hi, int* value) {
    if (text.empty() || text.size() > 7) return false;
    unsigned i = text[0] == '-' ? 1 : 0;
    if (i == text.size()) return false;
    int result = 0;
    for (; i < text.size(); ++i) {
        if (text[i] < '0' || text[i] > '9') return false;
        result = 10 * result + text[i] - '0';
    }
    if (text[0] == '-') result = -result;
    if (result < lo || result > hi) return false;
    *value = result;
    return true;
}

inline std::string battery(const std::string& base = "/sys/class/power_supply") {
    DIR* dir = opendir(base.c_str());
    if (!dir) return "--%";
    std::string selected;
    for (auto* item = readdir(dir); item; item = readdir(dir)) {
        if (item->d_name[0] == '.') continue;
        const std::string path = base + "/" + item->d_name;
        int capacity = 0;
        if (read(path + "/type") != "Battery" ||
            !number(read(path + "/capacity"), 0, 100, &capacity)) continue;
        if (!selected.empty()) { selected.clear(); break; }
        selected = std::to_string(capacity) + "%" +
                   (read(path + "/status") == "Charging" ? "+" : "");
    }
    closedir(dir);
    return selected.empty() ? "--%" : selected;
}

inline std::string cpu(const std::string& base = "/sys/class/thermal") {
    DIR* dir = opendir(base.c_str());
    if (!dir) return "--";
    std::string selected;
    for (auto* item = readdir(dir); item; item = readdir(dir)) {
        const std::string name = item->d_name;
        if (name.compare(0, 12, "thermal_zone") != 0) continue;
        const std::string path = base + "/" + name;
        if (read(path + "/type") != "cpu_thermal_zone") continue;
        int milli_c = 0;
        if (!number(read(path + "/temp"), -40000, 150000, &milli_c)) continue;
        if (!selected.empty()) { selected.clear(); break; }
        selected = std::to_string(milli_c / 1000);
    }
    closedir(dir);
    return selected.empty() ? "--" : selected;
}
}  // namespace ceres_telemetry
