// Weighted sales-pipeline forecast calculator for CRM reporting.
// Input CSV columns: stage,deal_value,win_probability_percent
// Build: g++ -std=c++20 -O2 -Wall -Wextra -pedantic pipeline_forecast.cpp -o pipeline_forecast
// Run:   ./pipeline_forecast pipeline.csv
#include <fstream>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

int main(int argc, char** argv) {
    if (argc != 2) { std::cerr << "Usage: pipeline_forecast <pipeline.csv>\n"; return 2; }
    std::ifstream file(argv[1]);
    if (!file) { std::cerr << "Cannot open CSV\n"; return 2; }
    std::string line;
    std::getline(file, line); // header
    double gross = 0, weighted = 0;
    std::size_t count = 0, skipped = 0;
    while (std::getline(file, line)) {
        if (line.empty()) continue;
        std::stringstream row(line);
        std::string stage, valueText, probabilityText;
        if (!std::getline(row, stage, ',') || !std::getline(row, valueText, ',') ||
            !std::getline(row, probabilityText, ',')) { ++skipped; continue; }
        try {
            const double value = std::stod(valueText);
            const double probability = std::stod(probabilityText);
            if (value < 0 || probability < 0 || probability > 100) { ++skipped; continue; }
            gross += value;
            weighted += value * probability / 100.0;
            ++count;
        } catch (...) { ++skipped; }
    }
    std::cout << std::fixed << std::setprecision(2)
              << "Valid deals: " << count << "\nSkipped rows: " << skipped
              << "\nGross pipeline: " << gross
              << "\nWeighted forecast: " << weighted << '\n';
    return skipped == 0 ? 0 : 1;
}
