import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add Import
content = content.replace("import { InferenceSession, Tensor } from 'onnxruntime-web';", "import { InferenceSession, Tensor } from 'onnxruntime-web';\nimport SketchyArrow from './SketchyArrow';")

# 2. Replace UserOptionsNode
old_node = """const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
  return (
    <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10 mb-4">
      <p className="text-[10px] text-slate-300 font-medium leading-relaxed text-center mb-4">
        User just need to specify these 3 thing and rest of the part will be automatic of captuing sensor data from watch and run whole system locally on the mobile.
      </p>
      <div className="w-full flex flex-col gap-3">
        {[
          { key: 'injury', label: 'INJURY', options: ['None', 'Back Pain', 'Knee Pain', 'Neck Pain', 'Wrist Pain'] },
          { key: 'goal', label: 'GOAL', options: ['Balance', 'Flexibility', 'Relaxation', 'Strength'] },
          { key: 'location', label: 'LOCATION', options: ['Gym', 'Home', 'Office'] },
        ].map((s, i) => (
           <div key={i} className="flex flex-col w-full gap-1">
             <span className="text-[9px] font-bold text-slate-400">{s.label}</span>
             <select 
               className="w-full bg-slate-800 text-white text-[11px] rounded p-1.5 border border-slate-700 outline-none"
               value={userOptions[s.key as keyof typeof userOptions]}
               onChange={(e) => { if(!isSimulating) setUserOptions({...userOptions, [s.key]: e.target.value}) }}
               disabled={isSimulating}
             >
               {s.options.map(opt => <option key={opt} value={opt}>{opt}</option>)}
             </select>
           </div>
        ))}
      </div>
    </div>
  );
};"""

new_node = """const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
  return (
    <div className="relative flex flex-col items-center z-20">
      <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10 mb-4">
        <div className="w-full flex flex-col gap-3">
          {[
            { key: 'injury', label: 'INJURY', options: ['None', 'Back Pain', 'Knee Pain', 'Neck Pain', 'Wrist Pain'] },
            { key: 'goal', label: 'GOAL', options: ['Balance', 'Flexibility', 'Relaxation', 'Strength'] },
            { key: 'location', label: 'LOCATION', options: ['Gym', 'Home', 'Office'] },
          ].map((s, i) => (
             <div key={i} className="flex flex-col w-full gap-1">
               <span className="text-[9px] font-bold text-slate-400">{s.label}</span>
               <select 
                 className="w-full bg-slate-800 text-white text-[11px] rounded p-1.5 border border-slate-700 outline-none"
                 value={userOptions[s.key as keyof typeof userOptions]}
                 onChange={(e) => { if(!isSimulating) setUserOptions({...userOptions, [s.key]: e.target.value}) }}
                 disabled={isSimulating}
               >
                 {s.options.map(opt => <option key={opt} value={opt}>{opt}</option>)}
               </select>
             </div>
          ))}
        </div>
      </div>

      {/* Floating Explanatory Text with Arrow */}
      <div className="absolute left-full top-1/2 -translate-y-[60%] ml-6 w-[280px] hidden xl:flex items-center gap-4 pointer-events-none">
        <SketchyArrow className="w-16 h-16 text-slate-500 shrink-0 scale-x-[-1]" />
        <p className="text-[12px] text-slate-300 font-medium leading-relaxed italic">
          User just need to specify these 3 thing and rest of the part will be automatic of captuing sensor data from watch and run whole system locally on the mobile.
        </p>
      </div>
    </div>
  );
};"""

content = content.replace(old_node, new_node)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated UserOptionsNode successfully")