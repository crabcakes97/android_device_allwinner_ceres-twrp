#include "ceres_telemetry.hpp"
#include <iostream>
int main(int argc, char** argv) {
    if (argc != 3) return 2;
    std::cout << ceres_telemetry::battery(argv[1]) << "\n"
              << ceres_telemetry::cpu(argv[2]) << "\n";
}
