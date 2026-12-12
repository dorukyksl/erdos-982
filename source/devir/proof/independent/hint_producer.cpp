// Untrusted acceleration: discover chains of unit reasons for plain RUP proofs.
// Produced hints are fully rechecked by semantic_rup.cpp without any watches.
#include <algorithm>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using Clause=std::vector<int>;
struct Watch { int clause; int other; };
struct Binary { int literal; int clause; };
class Hints {
    std::vector<Clause> db{{}};
    std::vector<std::vector<Watch>> watch;
    std::vector<std::vector<Binary>> binary;
    std::vector<int> units, trail, val, source;
    std::vector<bool> used;
    static int idx(int lit){return 2*std::abs(lit)+(lit<0);}
    int truth(int lit)const{return (lit>0?1:-1)*val[std::abs(lit)];}
    void set(int l,int reason){int h=std::abs(l);val[h]=(l>0)?1:-1;source[h]=reason;trail.push_back(l);}
    int propagate(){
        for(std::size_t head=0;head<trail.size();++head){
            int l=trail[head];
            for(auto x:binary[idx(l)]){
                int t=truth(x.literal);
                if(t<0)return x.clause;
                if(!t)set(x.literal,x.clause);
            }
            auto& list=watch[idx(l)];
            for(std::size_t q=0;q<list.size();){
                Watch w=list[q];
                if(truth(w.other)>0){++q;continue;}
                Clause& c=db[w.clause];
                int falsified=-l;
                if(c[0]==falsified)std::swap(c[0],c[1]);
                if(c[1]!=falsified)throw std::runtime_error("broken cache");
                int partner=c[0];
                if(truth(partner)>0){list[q].other=partner;++q;continue;}
                std::size_t r=2;
                while(r<c.size()&&truth(c[r])<0)++r;
                if(r<c.size()){
                    std::swap(c[r],c[1]);
                    watch[idx(-c[1])].push_back({w.clause,partner});
                    list[q]=list.back();list.pop_back();
                }else{
                    list[q].other=partner;
                    if(truth(partner)<0)return w.clause;
                    set(partner,w.clause);++q;
                }
            }
        }
        return 0;
    }
public:
    explicit Hints(int n):watch(2*n+2),binary(2*n+2),val(n+1),source(n+1),used(n+1){}
    void add(Clause c){
        std::sort(c.begin(),c.end());c.erase(std::unique(c.begin(),c.end()),c.end());
        int id=static_cast<int>(db.size()); db.push_back(std::move(c));const auto& cl=db.back();
        if(cl.size()<=1){units.push_back(id);return;}
        if(cl.size()==2){binary[idx(-cl[0])].push_back({cl[1],id});binary[idx(-cl[1])].push_back({cl[0],id});return;}
        for(int h=0;h<2;++h)watch[idx(-cl[h])].push_back({id,cl[1-h]});
    }
    Clause construct(const Clause& target){
        for(int l:trail){val[std::abs(l)]=0;used[std::abs(l)]=false;}trail.clear();
        for(int l:target){int t=truth(-l);if(t<0)return {};if(!t)set(-l,0);}
        int conflict=0;
        for(int id:units){
            if(db[id].empty()){conflict=id;break;}
            int l=db[id][0],t=truth(l);
            if(t<0){conflict=id;break;}if(!t)set(l,id);
        }
        if(!conflict)conflict=propagate();
        if(!conflict)throw std::runtime_error("no conflict for addition");
        for(int l:db[conflict])used[std::abs(l)]=true;
        Clause chain{conflict};
        for(auto it=trail.rbegin();it!=trail.rend();++it){
            int v=std::abs(*it),reason=source[v];
            if(!used[v]||!reason)continue;
            chain.push_back(reason);
            for(int l:db[reason])if(std::abs(l)!=v)used[std::abs(l)]=true;
        }
        std::reverse(chain.begin(),chain.end());return chain;
    }
};
static Clause parse(const std::string& line){Clause c;std::istringstream in(line);int l;while(in>>l&&l)c.push_back(l);return c;}
int main(int argc,char**argv){
    try{
        if(argc!=4)return 1;
        std::ifstream cnf(argv[1]),proof(argv[2]);std::ofstream out(argv[3]);
        if(!cnf||!proof||!out)throw std::runtime_error("cannot open input");
        std::string p,form,line;int vars,count;cnf>>p>>form>>vars>>count;std::getline(cnf,line);
        Hints h(vars);
        while(std::getline(cnf,line)){if(!line.empty()&&line[0]!='c')h.add(parse(line));}
        while(std::getline(proof,line)){
            if(line.empty()||line[0]=='c')continue;
            auto target=parse(line);
            auto seq=h.construct(target);for(int r:seq)out<<r<<' ';out<<"0\n";
            h.add(target);
        }
    }catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 1;}
}
