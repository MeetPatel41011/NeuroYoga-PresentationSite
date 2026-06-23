import { Database, Users, ArrowRight, ArrowDown, Binary, BrainCircuit, Smartphone, Settings } from 'lucide-react';

export const OfflineArchitectureGrid = () => {
  return (
    <section className="w-full py-16 px-4">
      <div className="w-full max-w-6xl mx-auto flex flex-col gap-6">
        
        {/* ROW 1 */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          
          {/* Card 1: NLP Extraction Pipeline */}
          <div className="bg-slate-900 border border-slate-800 rounded-[2rem] p-6 flex flex-col relative overflow-hidden group hover:border-slate-700 hover:shadow-[0_0_30px_rgba(255,255,255,0.05)] transition-all duration-500">
            <div className="flex items-center gap-3 mb-10">
              <div className="w-10 h-10 rounded-xl bg-slate-800 flex items-center justify-center text-cyan-400 border border-slate-700 shrink-0">
                <Database size={20} />
              </div>
              <h3 className="text-xl font-bold text-white leading-tight">01. NLP Extraction Pipeline</h3>
            </div>

            {/* Infographic: Horizontal Flow */}
            <div className="flex-1 flex items-center justify-center w-full px-2 mt-4 mb-4">
              <div className="flex items-center w-full justify-between gap-3">
                
                {/* Raw PDFs Block */}
                <div className="bg-slate-800 border border-slate-700 rounded-lg py-3 px-3 text-center shrink-0 w-[25%] shadow-inner">
                  <span className="text-[10px] font-bold text-slate-300 uppercase tracking-wider block leading-tight">Raw Classical<br/>PDFs</span>
                </div>

                <ArrowRight className="text-slate-600 shrink-0" size={16} />

                {/* Central Node */}
                <div className="relative flex flex-col items-center shrink-0 w-[40%]">
                  <div className="w-full bg-slate-950 border border-indigo-500/30 shadow-[0_0_20px_rgba(99,102,241,0.2)] rounded-2xl p-4 flex flex-col items-center justify-center relative z-10">
                    <BrainCircuit size={24} className="mb-1 text-indigo-400" />
                    <span className="text-[10px] font-black text-white uppercase tracking-tight text-center">LlamaParse<br/>+ GPT-4o</span>
                  </div>
                  
                  {/* Tags positioned absolutely below the central node */}
                  <div className="absolute top-full mt-3 flex flex-col items-center gap-1.5 w-[150%] z-20">
                    <div className="bg-slate-800 border border-slate-700 rounded-full px-2.5 py-1 text-[8px] font-bold text-cyan-400 uppercase tracking-wider text-center whitespace-nowrap shadow-md">
                      [Pydantic Schemas]
                    </div>
                    <div className="bg-slate-800 border border-slate-700 rounded-full px-2.5 py-1 text-[8px] font-bold text-emerald-400 uppercase tracking-wider text-center whitespace-nowrap shadow-md">
                      [Fuzzy Fusion &gt; 0.85]
                    </div>
                  </div>
                </div>

                <ArrowRight className="text-slate-600 shrink-0" size={16} />

                {/* Output Block */}
                <div className="flex flex-col gap-2 shrink-0 w-[25%]">
                  <div className="bg-emerald-400/10 border border-emerald-500/20 rounded-lg py-3 px-2 text-center flex items-center justify-center">
                    <span className="text-[8px] font-mono text-emerald-400 block leading-tight break-all">
                      [Master Pose<br/>Dictionary]
                    </span>
                  </div>
                  <div className="bg-slate-950 p-3 rounded-xl border border-slate-800 font-mono text-[10px] text-cyan-300 text-left w-full mt-4">
                    // Example Output<br/>
                    {'{'}<br/>
                    &nbsp;&nbsp;"id": "childs-pose",<br/>
                    &nbsp;&nbsp;"medical_tags": [<br/>
                    &nbsp;&nbsp;&nbsp;&nbsp;"Anxiety", "Back Pain"<br/>
                    &nbsp;&nbsp;]<br/>
                    {'}'}
                  </div>
                </div>

              </div>
            </div>
            
            {/* Spacer to push content up and make room for tags */}
            <div className="h-12" />
          </div>

          {/* Card 2: Synthetic Ground Truth Oracle */}
          <div className="bg-slate-900 border border-slate-800 rounded-[2rem] p-6 flex flex-col relative overflow-hidden group hover:border-slate-700 hover:shadow-[0_0_30px_rgba(255,255,255,0.05)] transition-all duration-500">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-10 h-10 rounded-xl bg-slate-800 flex items-center justify-center text-emerald-400 border border-slate-700 shrink-0">
                <Users size={20} />
              </div>
              <h3 className="text-xl font-bold text-white leading-tight">02. Synthetic Ground Truth Oracle</h3>
            </div>

            {/* Infographic: Vertical Funnel */}
            <div className="flex-1 flex flex-col items-center justify-center w-full relative pt-2 pb-4">
              
              {/* Top Block */}
              <div className="relative z-10 flex flex-col items-center gap-2 mb-2">
                <div className="bg-slate-800/80 border border-slate-700/50 rounded px-2 py-1.5 shadow-sm whitespace-nowrap hidden md:block">
                  <span className="text-[8px] font-mono text-slate-300 block">User: [Stressed, Wrist Pain, at Office]</span>
                </div>
                <div className="bg-slate-800 border border-slate-700 rounded-xl py-3 px-6 text-center w-56 shadow-inner">
                  <span className="text-[11px] font-bold text-white uppercase tracking-widest block">UserSimulator</span>
                  <span className="text-[9px] text-emerald-400 font-mono mt-1 block">100k Profiles</span>
                </div>
              </div>

              <ArrowDown className="text-slate-600 my-1.5" size={14} />

              {/* Funnel Filters */}
              <div className="flex flex-col items-center w-full max-w-[220px] relative">
                <div className="w-full bg-slate-950 border border-slate-800 rounded-md flex items-center justify-center py-2 mb-1.5 shadow-sm">
                  <span className="text-[9px] font-bold text-slate-400 uppercase tracking-widest">1. State Lookup</span>
                </div>
                
                <div className="relative w-[90%]">
                  <div className="absolute -right-24 top-1 bg-rose-500/10 border border-rose-500/20 rounded px-1.5 py-0.5 shadow-lg whitespace-nowrap hidden md:block">
                    <span className="text-[7px] font-bold text-rose-400 block">❌ Drop: Plank Pose</span>
                  </div>
                  <div className="w-full bg-slate-950 border border-slate-800 rounded-md flex items-center justify-center py-2 mb-1.5 shadow-sm">
                    <span className="text-[9px] font-bold text-slate-400 uppercase tracking-widest">2. Injury Ban</span>
                  </div>
                </div>
                
                <div className="relative w-[80%]">
                  <div className="absolute -right-28 top-1 bg-rose-500/10 border border-rose-500/20 rounded px-1.5 py-0.5 shadow-lg whitespace-nowrap hidden md:block">
                    <span className="text-[7px] font-bold text-rose-400 block">❌ Drop: Corpse Pose</span>
                  </div>
                  <div className="w-full bg-slate-950 border border-slate-800 rounded-md flex items-center justify-center py-2 mb-1.5 shadow-sm">
                    <span className="text-[9px] font-bold text-slate-400 uppercase tracking-widest">3. Context Ban</span>
                  </div>
                </div>
                
                <div className="w-[70%] bg-slate-950 border border-slate-800 rounded-md flex items-center justify-center py-2 mb-1.5 shadow-sm">
                  <span className="text-[9px] font-bold text-slate-400 uppercase tracking-widest">4. Goal Bias</span>
                </div>
              </div>

              <ArrowDown className="text-slate-600 my-1.5" size={14} />

              {/* Split Output */}
              <div className="flex flex-wrap gap-3 w-full justify-center relative items-center">
                <div className="absolute -left-20 top-2 bg-emerald-500/10 border border-emerald-500/20 rounded px-1.5 py-0.5 shadow-lg whitespace-nowrap hidden md:block">
                    <span className="text-[7px] font-bold text-emerald-400 block">✅ Selected: Seated Stretch</span>
                </div>
                <div className="bg-emerald-500/10 border border-emerald-500/20 rounded-lg py-2 px-4 shadow-sm">
                  <span className="text-[9px] font-bold text-emerald-400 uppercase tracking-wider block text-center">Match</span>
                  <span className="text-[9px] font-mono text-emerald-300 block text-center mt-1">Target = 1</span>
                </div>
                <div className="bg-amber-950/30 border border-amber-900 rounded-lg py-2 px-4 shadow-sm">
                  <span className="text-[9px] font-bold text-amber-400 uppercase tracking-wider block text-center">Soft Negative</span>
                  <span className="text-[9px] font-mono text-amber-500 block text-center mt-1">Target = 0</span>
                </div>
                <div className="bg-rose-500/10 border border-rose-500/20 rounded-lg py-2 px-4 shadow-sm">
                  <span className="text-[9px] font-bold text-rose-400 uppercase tracking-wider block text-center">Hard Negative</span>
                  <span className="text-[9px] font-mono text-rose-300 block text-center mt-1">Target = 0</span>
                </div>
              </div>

              {/* Final Export */}
              <div className="mt-5 bg-slate-800/50 border border-slate-700 rounded-lg py-2 px-5 text-center shadow-inner">
                <span className="text-[10px] font-mono text-emerald-400 block">
                  [282k Training Pairs]
                </span>
              </div>

            </div>
          </div>
        </div>

        {/* ROW 2 */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          
          {/* Card 3: High-Dimensional Vectorization */}
          <div className="bg-slate-900 border border-slate-800 rounded-[2rem] p-6 flex flex-col relative overflow-hidden group hover:border-slate-700 hover:shadow-[0_0_30px_rgba(255,255,255,0.05)] transition-all duration-500">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-10 h-10 rounded-xl bg-slate-800 flex items-center justify-center text-[#FF2D55] border border-slate-700 shrink-0">
                <Binary size={20} />
              </div>
              <h3 className="text-xl font-bold text-white leading-tight">03. High-Dimensional Vectorization</h3>
            </div>

            <div className="flex-1 flex gap-4 w-full h-full relative pt-2 pb-4">
              {/* Left Side (User Branch) */}
              <div className="flex-1 flex flex-col items-center border-r border-slate-800/50 pr-4">
                <div className="bg-slate-800/50 border border-slate-700 rounded-lg py-2 px-3 text-center shadow-inner mb-2 w-full relative">
                  <span className="text-[9px] font-mono text-emerald-400 block break-all">
                    [282k Training Pairs]
                  </span>
                  
                  {/* Routed flow for label_pose_id */}
                  <div className="absolute -right-6 top-1/2 w-6 h-[145px] border-t border-r border-dashed border-slate-500 rounded-tr-xl hidden md:block z-0" />
                  <div className="absolute left-[calc(100%+1.5rem)] top-[calc(50%+145px)] w-4 h-0 border-t border-dashed border-slate-500 hidden md:block z-0">
                     <ArrowRight size={12} className="absolute -right-2 -top-[6px] text-slate-500" />
                  </div>
                  <div className="absolute -right-6 top-[calc(50%+70px)] translate-x-1/2 bg-slate-800 border border-slate-700 rounded px-1 py-0.5 z-10 whitespace-nowrap hidden md:block">
                     <span className="text-[6px] font-mono text-emerald-300 tracking-tighter">label_pose_id</span>
                  </div>
                </div>

                <ArrowDown className="text-slate-600 my-1" size={14} />
                <div className="bg-slate-950 border border-slate-800 rounded-lg py-2 px-2 text-center w-full shadow-sm mb-2">
                  <span className="text-[9px] font-bold text-slate-300 uppercase tracking-widest block leading-tight">OneHot /<br/>StandardScaler</span>
                </div>
                <ArrowDown className="text-slate-600 my-1" size={14} />
                <div className="bg-cyan-500/10 border border-cyan-500/30 rounded-lg py-3 px-2 text-center w-full shadow-md relative">
                  <span className="text-[10px] font-black text-cyan-400 uppercase tracking-widest block">17-Dim Tensor</span>
                </div>
              </div>

              {/* Right Side (Semantic Branch) */}
              <div className="flex-1 flex flex-col items-center pl-2">
                <div className="bg-slate-800/50 border border-slate-700 rounded-lg py-2 px-3 text-center shadow-inner mb-2 w-full">
                  <span className="text-[9px] font-mono text-emerald-400 block break-all">
                    [Master Pose Dictionary]
                  </span>
                </div>
                <ArrowDown className="text-slate-600 my-1" size={14} />
                <div className="bg-slate-950 border border-slate-800 rounded-lg py-2 px-2 text-center w-full shadow-sm mb-2">
                  <span className="text-[9px] font-bold text-slate-300 uppercase tracking-widest block leading-tight">all-MiniLM-L6-v2</span>
                </div>
                <ArrowDown className="text-slate-600 my-1" size={14} />
                <div className="bg-slate-800 border border-slate-700 rounded-lg py-2 px-2 text-center w-full shadow-sm mb-2 flex flex-col items-center gap-1 relative">
                  <span className="text-[9px] font-bold text-slate-300 uppercase tracking-widest block leading-tight text-center">Pose Database</span>
                  <div className="bg-indigo-500/20 border border-indigo-500/30 rounded py-1 px-2 w-full">
                    <span className="text-[8px] font-bold text-indigo-300 uppercase tracking-widest block leading-tight text-center">Dictionary Lookup</span>
                  </div>
                </div>
                <ArrowDown className="text-slate-600 my-1" size={14} />
                <div className="bg-emerald-500/10 border border-emerald-500/30 rounded-lg py-3 px-2 text-center w-full shadow-md mt-auto relative">
                  <span className="text-[11px] font-black text-emerald-400 uppercase tracking-widest block">384-Dim Tensor</span>
                </div>
              </div>
            </div>
          </div>

          {/* Card 4: Dual-Encoder Training Loop */}
          <div className="bg-slate-900 border border-slate-800 rounded-[2rem] p-6 flex flex-col relative overflow-hidden group hover:border-slate-700 hover:shadow-[0_0_30px_rgba(255,255,255,0.05)] transition-all duration-500">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-10 h-10 rounded-xl bg-slate-800 flex items-center justify-center text-sky-400 border border-slate-700 shrink-0">
                <BrainCircuit size={20} />
              </div>
              <h3 className="text-xl font-bold text-white leading-tight">04. Dual-Encoder Training Loop</h3>
            </div>

            <div className="flex-1 flex flex-col items-center w-full relative pt-2">
              <div className="flex w-full justify-between items-start mb-2">
                {/* Top Left */}
                <div className="flex flex-col items-center w-[40%]">
                  <div className="bg-cyan-500/10 border border-cyan-500/30 rounded-md py-1.5 px-3 text-center mb-2 w-full">
                     <span className="text-[9px] font-black text-cyan-400 uppercase tracking-widest block">17-Dim Tensor</span>
                  </div>
                  <ArrowDown className="text-slate-600 mb-2" size={14} />
                  <div className="bg-slate-950 border border-slate-800 rounded-xl py-3 w-full flex flex-col items-center shadow-sm">
                    <span className="text-[10px] font-bold text-white uppercase tracking-widest block mb-2">User Tower</span>
                    <span className="text-[8px] text-slate-500 font-mono tracking-tighter text-center">(17d → 128d →<br/>64d → 32d)</span>
                  </div>
                </div>

                {/* Top Right */}
                <div className="flex flex-col items-center w-[40%]">
                  <div className="bg-emerald-500/10 border border-emerald-500/30 rounded-md py-1.5 px-3 text-center mb-2 w-full">
                     <span className="text-[9px] font-black text-emerald-400 uppercase tracking-widest block">384-Dim Tensor</span>
                  </div>
                  <ArrowDown className="text-slate-600 mb-2" size={14} />
                  <div className="bg-slate-950 border border-slate-800 rounded-xl py-3 w-full flex flex-col items-center shadow-sm">
                    <span className="text-[10px] font-bold text-white uppercase tracking-widest block mb-2">Pose Tower</span>
                    <span className="text-[8px] text-slate-500 font-mono tracking-tighter text-center">(384d → 256d →<br/>64d → 32d)</span>
                  </div>
                </div>
              </div>

              {/* Center Inward Arrows */}
              <div className="flex w-full justify-center gap-8 mb-2">
                <div className="flex items-center justify-end w-[40%]">
                   <ArrowDown className="text-slate-600 -rotate-45 -mr-2" size={16} />
                </div>
                <div className="flex items-center justify-start w-[40%]">
                   <ArrowDown className="text-slate-600 rotate-45 -ml-2" size={16} />
                </div>
              </div>

              {/* Cosine Similarity Circle */}
              <div className="w-20 h-20 rounded-full bg-slate-950 border-[2px] border-sky-500/50 shadow-[0_0_20px_rgba(14,165,233,0.2)] flex items-center justify-center mb-3 relative z-10">
                <span className="text-[9px] font-black text-sky-400 uppercase tracking-widest text-center leading-tight">Cosine<br/>Similarity</span>
              </div>

              {/* Loss Badge & Rules */}
              <div className="flex flex-col items-center gap-3 mb-4">
                <div className="bg-rose-500/10 border border-rose-500/20 rounded-full py-1 px-4">
                  <span className="text-[9px] font-bold text-rose-400 tracking-widest block text-center">Loss: BCEWithLogitsLoss</span>
                </div>
                <div className="flex flex-col items-start gap-2 max-w-max mx-auto">
                  <div className="bg-slate-950 border border-slate-800 rounded px-3 py-1.5 shadow-sm w-full text-left">
                    <span className="text-[8px] font-mono text-emerald-400">If Target=1: Pull vectors together</span>
                  </div>
                  <div className="bg-slate-950 border border-slate-800 rounded px-3 py-1.5 shadow-sm w-full text-left">
                    <span className="text-[8px] font-mono text-rose-400">If Target=0: Push vectors apart</span>
                  </div>
                </div>
              </div>

              {/* Output Line */}
              <div className="w-full h-px bg-gradient-to-r from-transparent via-slate-700 to-transparent mb-3" />
              <div className="bg-slate-800 border border-slate-700 rounded-md py-2 px-6 text-center shadow-md">
                <span className="text-[10px] font-bold text-slate-300 uppercase tracking-widest block">Optimized PyTorch Weights</span>
              </div>
            </div>
          </div>

        </div>

        {/* ROW 3 (Full Width) */}
        <div className="grid grid-cols-1 gap-6">
          
          {/* Card 5: Asymmetric Edge Export */}
          <div className="bg-slate-900 border border-slate-800 rounded-[2rem] p-6 flex flex-col relative overflow-hidden group hover:border-slate-700 hover:shadow-[0_0_30px_rgba(255,255,255,0.05)] transition-all duration-500">
            <div className="flex items-center gap-3 mb-8">
              <div className="w-10 h-10 rounded-xl bg-slate-800 flex items-center justify-center text-amber-400 border border-slate-700 shrink-0">
                <Smartphone size={20} />
              </div>
              <h3 className="text-xl font-bold text-white leading-tight">05. Asymmetric Edge Export</h3>
            </div>

            <div className="flex flex-col lg:flex-row items-center justify-between w-full relative gap-8 lg:gap-4 px-4 pb-4">
              
              {/* Left Start */}
              <div className="bg-slate-800 border border-slate-700 rounded-xl py-4 px-6 text-center shadow-md shrink-0 z-10 lg:w-48">
                <span className="text-[11px] font-bold text-slate-300 uppercase tracking-widest block leading-tight">Optimized<br/>PyTorch Weights</span>
              </div>

              {/* Forking Paths via CSS/HTML lines (hidden on mobile, shown on lg) */}
              <div className="hidden lg:block absolute left-[210px] w-12 h-[100px] border-l-2 border-t-2 border-b-2 border-slate-700 rounded-l-xl top-1/2 -translate-y-1/2 z-0" />
              
              <div className="flex flex-col gap-6 w-full lg:w-[70%] z-10">
                
                {/* Top Path (Cloud/Static) */}
                <div className="flex flex-col lg:flex-row items-center gap-4 w-full bg-slate-950/50 p-4 rounded-2xl border border-slate-800/50 hover:bg-slate-950 transition-colors">
                  <div className="bg-slate-900 border border-slate-700 rounded-lg py-2 px-4 text-center shrink-0 w-40">
                    <span className="text-[10px] font-bold text-white uppercase tracking-widest block mb-1">Frozen Pose Tower</span>
                    <span className="text-[8px] text-slate-400 font-mono">192 Poses</span>
                  </div>
                  
                  <ArrowRight className="hidden lg:block text-slate-600 shrink-0" size={16} />
                  <ArrowDown className="block lg:hidden text-slate-600 shrink-0" size={16} />

                  <div className="bg-emerald-500/10 border border-emerald-500/20 rounded-lg py-2 px-4 text-center shrink-0 w-44">
                    <span className="text-[10px] font-mono text-emerald-400 block break-all">
                      [Static Vector DB]
                    </span>
                  </div>

                  <div className="lg:ml-auto bg-slate-800/80 rounded-xl px-3 py-1.5 border border-slate-700/50 flex flex-col items-center">
                    <span className="text-[8px] font-bold text-slate-300 uppercase tracking-wider">[LOCAL APP BUNDLE]</span>
                    <span className="text-[7px] font-mono text-slate-500 mt-0.5">(Zero-Latency Inference)</span>
                  </div>
                </div>

                {/* Bottom Path (Edge Silicon) */}
                <div className="flex flex-col lg:flex-row items-center gap-4 w-full bg-slate-950/50 p-4 rounded-2xl border border-slate-800/50 hover:bg-slate-950 transition-colors">
                  <div className="bg-slate-900 border border-slate-700 rounded-lg py-2 px-4 text-center shrink-0 w-40">
                    <span className="text-[10px] font-bold text-white uppercase tracking-widest block mb-1">User Tower</span>
                  </div>
                  
                  <ArrowRight className="hidden lg:block text-slate-600 shrink-0" size={16} />
                  <ArrowDown className="block lg:hidden text-slate-600 shrink-0" size={16} />

                  <div className="flex items-center justify-center gap-2 bg-slate-800 border border-slate-700 rounded-lg py-2 px-3 text-center shrink-0 lg:w-32">
                    <Settings size={14} className="text-slate-400" />
                    <span className="text-[10px] font-mono text-slate-300 block">
                      coremltools
                    </span>
                  </div>

                  <ArrowRight className="hidden lg:block text-slate-600 shrink-0" size={16} />
                  <ArrowDown className="block lg:hidden text-slate-600 shrink-0" size={16} />

                  <div className="bg-amber-500/10 border border-amber-500/30 rounded-lg py-3 px-4 text-center shrink-0 lg:w-48 shadow-[0_0_15px_rgba(245,158,11,0.1)]">
                    <span className="text-[10px] font-bold text-amber-400 uppercase tracking-widest block break-all">
                      [NeuroYogaUser.mlpackage]
                    </span>
                  </div>

                  <div className="lg:ml-auto bg-amber-500/5 rounded-full px-3 py-1 border border-amber-500/20">
                    <span className="text-[8px] font-bold text-amber-400/80 uppercase tracking-wider">Apple Neural Engine</span>
                  </div>
                </div>

              </div>
            </div>
          </div>

        </div>

      </div>
    </section>
  );
};
