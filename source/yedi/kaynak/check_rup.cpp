// Verify a reverse-unit-propagation (RUP) proof against a DIMACS CNF.
// Each added clause follows from the current formula if assuming its negation
// produces a conflict by unit propagation. An empty clause proves UNSAT.
// Compilation: c++ -O2 -std=c++17 check_rup.cpp -o check_rup
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

class Checker {
    std::vector<std::vector<int>> clauses, watches;
    std::vector<int> values, trail, units;
    bool has_empty = false;

    static int index(int lit) { return 2 * std::abs(lit) + (lit < 0); }
    int value(int lit) const { return (lit > 0 ? 1 : -1) * values[std::abs(lit)]; }
    bool set_true(int lit) {
        if (value(lit)) return value(lit) > 0;
        values[std::abs(lit)] = lit > 0 ? 1 : -1;
        trail.push_back(lit);
        return true;
    }
    bool propagate() {
        for (std::size_t next = 0; next < trail.size(); ++next) {
            const int falsified = -trail[next];
            auto &watch = watches[index(falsified)];
            for (std::size_t j = 0; j < watch.size();) {
                int id = watch[j];
                auto &cl = clauses[id];
                if (cl[1] != falsified) std::swap(cl[0], cl[1]);
                if (cl[1] != falsified) throw std::logic_error("invalid watch");
                if (value(cl[0]) > 0) { ++j; continue; }
                std::size_t k = 2;
                while (k < cl.size() && value(cl[k]) < 0) ++k;
                if (k < cl.size()) {
                    std::swap(cl[1], cl[k]);
                    watches[index(cl[1])].push_back(id);
                    watch[j] = watch.back();
                    watch.pop_back();
                } else {
                    if (!set_true(cl[0])) return false;
                    ++j;
                }
            }
        }
        return true;
    }

public:
    explicit Checker(int n) : watches(2*n+2), values(n+1) {}
    void validate(int lit) const {
        if (lit == 0 || std::abs(lit) >= static_cast<int>(values.size()))
            throw std::runtime_error("literal out of range");
    }
    void add(const std::vector<int> &cl) {
        if (cl.empty()) { has_empty = true; return; }
        if (cl.size() == 1) { units.push_back(cl[0]); return; }
        int id = static_cast<int>(clauses.size());
        clauses.push_back(cl);
        watches[index(cl[0])].push_back(id);
        watches[index(cl[1])].push_back(id);
    }
    bool follows(const std::vector<int> &cl) {
        for (int x : trail) values[std::abs(x)] = 0;
        trail.clear();
        if (has_empty) return true;
        for (int x : units) if (!set_true(x)) return true;
        for (int x : cl) if (!set_true(-x)) return true;
        return !propagate();
    }
};

static std::vector<int> parse(const std::string &line, const Checker &checker) {
    std::istringstream input(line);
    std::vector<int> cl;
    int lit;
    while (input >> lit) {
        if (lit == 0) {
            std::string tail;
            if (input >> tail) throw std::runtime_error("trailing token");
            std::sort(cl.begin(), cl.end());
            cl.erase(std::unique(cl.begin(), cl.end()), cl.end());
            return cl;
        }
        checker.validate(lit);
        cl.push_back(lit);
    }
    throw std::runtime_error("clause must end in zero");
}

int main(int argc, char **argv) {
    try {
        if (argc != 3) throw std::runtime_error("usage: check_rup formula.cnf proof.rup");
        std::ifstream instance(argv[1]), proof(argv[2]);
        if (!instance || !proof) throw std::runtime_error("cannot open input");
        std::string p, cnf, line;
        int variables, count;
        if (!(instance >> p >> cnf >> variables >> count) || p!="p" || cnf!="cnf" || variables<1 || count<1)
            throw std::runtime_error("invalid DIMACS header");
        std::getline(instance, line);
        Checker checker(variables);
        int read = 0;
        while (std::getline(instance,line)) {
            if (line.empty() || line[0]=='c') continue;
            checker.add(parse(line, checker));
            ++read;
        }
        if (read!=count) throw std::runtime_error("wrong clause count");
        std::size_t steps = 0;
        bool empty_proved = false;
        while (std::getline(proof,line)) {
            if (line.empty() || line[0]=='c') continue;
            auto cl = parse(line, checker);
            ++steps;
            if (!checker.follows(cl)) throw std::runtime_error("RUP fails at step "+std::to_string(steps));
            checker.add(cl);
            if (cl.empty()) { empty_proved = true; break; }
        }
        if (!empty_proved) throw std::runtime_error("missing final contradiction");
        std::cout << "verified UNSAT (" << steps << " RUP steps)\n";
    } catch (const std::exception &e) { std::cerr << e.what() << '\n'; return 1; }
}
