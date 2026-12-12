// Verify explicit local unit-reason lists, keeping only ancestors of the empty clause.
// Inputs: independently produced DIMACS, additions-only text RUP, ASCII hint file.
// Every hinted line lists 1-based formula/prior proof clause IDs then 0.
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Clause = std::vector<int>;

Clause parse(const std::string& line, int limit, bool signed_values) {
    std::istringstream in(line);
    Clause out;
    long long x;
    while (in >> x) {
        if (!x) {
            std::string extra;
            if (in >> extra) throw std::runtime_error("text after terminator");
            return out;
        }
        if (x > limit || x < (signed_values ? -limit : 1))
            throw std::runtime_error("entry outside declared range");
        out.push_back(static_cast<int>(x));
    }
    throw std::runtime_error("no zero terminator");
}

Clause signed_clause(const std::string& line, int variables) {
    Clause c = parse(line, variables, true);
    std::sort(c.begin(),c.end());
    c.erase(std::unique(c.begin(),c.end()),c.end());
    return c;
}

// This checker has no watched literals and does not search for unit clauses.
// It replays explicit reasons, verifying every literal in every active reason.
class Replay {
    std::vector<int> value;
    std::vector<int> touched;
public:
    explicit Replay(int variables):value(variables+1){}
    bool assign(int literal) {
        int variable = std::abs(literal), sign = literal>0 ? 1 : -1;
        if (value[variable]) return value[variable] == sign;
        value[variable]=sign;
        touched.push_back(variable);
        return true;
    }
    bool follows(const Clause& target,const Clause& hints,const std::vector<Clause>& clauses){
        for (int variable:touched) value[variable]=0;
        touched.clear();
        for (int literal:target) if (!assign(-literal)) return true;
        for (std::size_t h=0;h<hints.size();++h){
            int candidate=0;
            for (int literal:clauses[hints[h]]) {
                int v=(literal>0?1:-1)*value[std::abs(literal)];
                if(v>0) throw std::runtime_error("hinted clause already true");
                if(!v){
                    if(candidate)throw std::runtime_error("hinted clause not unit");
                    candidate=literal;
                }
            }
            if(!candidate) return h+1==hints.size();
            if(!assign(candidate)) throw std::runtime_error("inconsistent unit assignment");
        }
        return false;
    }
};

int main(int argc,char** argv){
    try{
        if(argc!=4)throw std::runtime_error("expected CNF, RUP, hints");
        std::ifstream inp(argv[1]),proof(argv[2]),reasons(argv[3]);
        if(!inp||!proof||!reasons)throw std::runtime_error("unreadable input");
        int vars,count;
        std::string p,fmt,line,rline,tail;
        if(!(inp>>p>>fmt>>vars>>count)||p!="p"||fmt!="cnf"||vars<1||count<1)
            throw std::runtime_error("invalid header");
        std::getline(inp,line);
        std::vector<Clause> clauses(1),chains(1);
        while(std::getline(inp,line)){
            if(line.empty()||line[0]=='c')continue;
            clauses.push_back(signed_clause(line,vars));chains.emplace_back();
        }
        if(static_cast<int>(clauses.size())!=count+1)throw std::runtime_error("clause count");
        bool found_empty=false;
        while(std::getline(proof,line)){
            if(line.empty()||line[0]=='c')continue;
            if(!std::getline(reasons,rline))throw std::runtime_error("missing reason chain");
            int max_reason=static_cast<int>(clauses.size())-1;
            chains.push_back(parse(rline,max_reason,false));
            clauses.push_back(signed_clause(line,vars));
            if(clauses.back().empty())found_empty=true;
        }
        int last=static_cast<int>(clauses.size())-1;
        if(std::getline(reasons,tail))throw std::runtime_error("trailing unmatched hint");
        if(!found_empty||last<=count||!clauses[last].empty())throw std::runtime_error("missing empty clause");
        std::vector<bool> need(last+1,false);
        need[last]=true;
        for(int i=last;i>count;--i)if(need[i]){
            for(int dep:chains[i])need[dep]=true;
        }
        Replay replay(vars);
        int kept=0,original=0;
        long long used=0;
        for(int i=1;i<=count;i++)original+=need[i];
        for(int i=count+1;i<=last;++i)if(need[i]){
            ++kept;used+=chains[i].size();
            if(!replay.follows(clauses[i],chains[i],clauses))
                throw std::runtime_error("reason replay failed at clause "+std::to_string(i));
        }
        std::cout<<"verified empty clause; proof steps "<<last-count<<", core steps "<<kept
                 <<", original clauses in core "<<original<<", unit/conflict reasons "<<used<<'\n';
    }catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
}
