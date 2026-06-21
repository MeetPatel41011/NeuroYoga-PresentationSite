import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

old_input_hub = """const InputHubNode = ({ metrics, setMetrics, userOptions, setUserOptions, runSimulation, randomizeMetrics, isSimulating }: any) => {
  return (
    <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10">
      <img src="/Watch-Face.png" alt="Watch" className="w-24 h-auto drop-shadow-2xl mb-4" onError={(e) => e.currentTarget.src = 'https://via.placeholder.com/100'} />
      
      {/* Dropdowns */}
      <div className="w-full flex flex-col gap-2 mb-4">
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

      <div className="w-full flex flex-col gap-4 mb-6">"""

new_user_options_node = """const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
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
};

const InputHubNode = ({ metrics, setMetrics, runSimulation, randomizeMetrics, isSimulating }: any) => {
  return (
    <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10">
      <img src="/Watch-Face.png" alt="Watch" className="w-24 h-auto drop-shadow-2xl mb-4" onError={(e) => e.currentTarget.src = 'https://via.placeholder.com/100'} />
      <div className="w-full flex flex-col gap-4 mb-6">"""

content = content.replace(old_input_hub, new_user_options_node)

old_invocation = "<InputHubNode metrics={metrics} setMetrics={setMetrics} userOptions={userOptions} setUserOptions={setUserOptions} runSimulation={runSimulation} randomizeMetrics={randomizeMetrics} isSimulating={isSimulating} />"

new_invocation = """<div className="flex flex-col items-center">
                <UserOptionsNode userOptions={userOptions} setUserOptions={setUserOptions} isSimulating={isSimulating} />
                <InputHubNode metrics={metrics} setMetrics={setMetrics} runSimulation={runSimulation} randomizeMetrics={randomizeMetrics} isSimulating={isSimulating} />
              </div>"""

content = content.replace(old_invocation, new_invocation)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated successfully")