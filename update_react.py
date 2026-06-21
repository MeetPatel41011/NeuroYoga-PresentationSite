import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Imports
content = content.replace("import { OfflineArchitectureGrid } from './OfflineArchitectureGrid';", "import { OfflineArchitectureGrid } from './OfflineArchitectureGrid';\nimport { InferenceSession, Tensor } from 'onnxruntime-web';")

# 2. InputHubNode
old_hub = """const InputHubNode = ({ metrics, setMetrics, runSimulation, randomizeMetrics, isSimulating }: any) => {
  return (
    <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10">
      <img src="/Watch-Face.png" alt="Watch" className="w-24 h-auto drop-shadow-2xl mb-4" onError={(e) => e.currentTarget.src = 'https://via.placeholder.com/100'} />
      <div className="w-full flex flex-col gap-4 mb-6">"""

new_hub = """const InputHubNode = ({ metrics, setMetrics, userOptions, setUserOptions, runSimulation, randomizeMetrics, isSimulating }: any) => {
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
content = content.replace(old_hub, new_hub)

# 3. IPhoneNode to accept SLM text
old_iphone = """const IPhoneNode = ({ step, predictedState, sleep }: any) => {
  const active = step >= 8;
  const startTyping = step >= 9;
  const [displayedText, setDisplayedText] = useState("");
  const fullText = `Detected ${predictedState} after ${sleep}h of sleep. Generated a 4-pose restorative flow.`;

  useEffect(() => {
    if (!startTyping) {
      setDisplayedText("");
      return;
    }
    let i = 0;
    const interval = setInterval(() => {
      setDisplayedText(fullText.slice(0, i));
      i++;
      if (i > fullText.length) clearInterval(interval);
    }, 40);
    return () => clearInterval(interval);
  }, [startTyping, fullText]);

  const idx1 = 9;
  const idx2 = 9 + predictedState.length;
  const idx3 = idx2 + 7;
  const idx4 = idx3 + sleep.toString().length;

  const p1 = displayedText.slice(0, idx1);
  const p2 = displayedText.slice(idx1, idx2);
  const p3 = displayedText.slice(idx2, idx3);
  const p4 = displayedText.slice(idx3, idx4);
  const p5 = displayedText.slice(idx4);"""

new_iphone = """const IPhoneNode = ({ step, slmText }: any) => {
  const active = step >= 8;
  const startTyping = step >= 9;
  
  return (
    <div className={`flex flex-col items-center shrink-0 transition-all duration-500 ${active ? 'opacity-100 scale-100' : 'opacity-40 scale-95 grayscale blur-sm'}`}>
      <div className="relative w-[220px] h-[440px] bg-slate-950 border-[8px] border-slate-900 rounded-[2.5rem] overflow-hidden shadow-2xl drop-shadow-2xl">
        {/* Dynamic Island / Notch */}
        <div className="absolute top-2 left-1/2 -translate-x-1/2 w-20 h-5 bg-black rounded-full z-20 flex items-center justify-end px-2">
          <div className="w-2 h-2 bg-[#09090b] border border-white/10 rounded-full"></div>
        </div>

        <div className="w-full h-full bg-black pt-16 px-4 flex flex-col">
          <div className="flex items-center gap-2 mb-4 border-b border-slate-800 pb-3">
            <Smartphone size={14} className="text-[#34C759]" />
            <span className="text-[10px] font-black text-white uppercase tracking-wide">On-Device SLM<br />Generation</span>
          </div>
          <div className="flex-1 bg-slate-900/50 rounded-xl p-3 border border-white/5 relative overflow-y-auto">
            <p className="text-[11px] text-slate-300 font-mono leading-relaxed relative z-10 whitespace-pre-wrap">
              {slmText}
              {startTyping && <span className="animate-pulse">_</span>}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};"""

# I need to use regex since I want to replace the whole IPhoneNode
content = re.sub(r"const IPhoneNode = .*?return \(\n    <div className=\{`flex flex-col items-center.*?\);\n\};\n", new_iphone + "\n", content, flags=re.DOTALL)

# 4. App Component State and Init
app_states_old = """  const [metrics, setMetrics] = useState({ hr: 82, hrv: 45, sleep: 6.5, noise: 40 });
  const [predictedState, setPredictedState] = useState("Neutral");
  const [latentVector, setLatentVector] = useState("[0.00, 0.00, 0.00, ... 0.00]");
  const [selectedPoses, setSelectedPoses] = useState<string[]>([]);"""

app_states_new = """  const [metrics, setMetrics] = useState({ hr: 82, hrv: 45, sleep: 6.5, noise: 40 });
  const [userOptions, setUserOptions] = useState({ injury: 'None', goal: 'Strength', location: 'Gym' });
  const [predictedState, setPredictedState] = useState("Neutral");
  const [latentVector, setLatentVector] = useState("[0.00, 0.00, 0.00, ... 0.00]");
  const [selectedPoses, setSelectedPoses] = useState<string[]>([]);
  const [slmText, setSlmText] = useState("");
  
  // Real models and data
  const [onnxSession, setOnnxSession] = useState<InferenceSession | null>(null);
  const [poseVectors, setPoseVectors] = useState<any>(null);
  const [scalerParams, setScalerParams] = useState<any>(null);
  const worker = useRef<Worker | null>(null);

  useEffect(() => {
    // Load models and JSONs
    const init = async () => {
      try {
        const session = await InferenceSession.create('/user_tower.onnx');
        setOnnxSession(session);
        
        const posesRes = await fetch('/pose_vectors.json');
        setPoseVectors(await posesRes.json());
        
        const scalerRes = await fetch('/scaler_params.json');
        setScalerParams(await scalerRes.json());
      } catch (err) {
        console.error("Failed to load models:", err);
      }
    };
    init();

    // Init SLM Web Worker
    worker.current = new Worker(new URL('./slmWorker.ts', import.meta.url), { type: 'module' });
    worker.current.onmessage = (event) => {
        if (event.data.status === 'complete') {
            setSlmText(event.data.result);
        } else if (event.data.status === 'progress') {
            // Can handle progress if needed
        }
    };
    
    return () => {
        if (worker.current) {
            worker.current.terminate();
        }
    }
  }, []);

  const cosineSimilarity = (A: Float32Array, B: number[]) => {
      let dotProduct = 0;
      let normA = 0;
      let normB = 0;
      for (let i = 0; i < A.length; i++) {
          dotProduct += A[i] * B[i];
          normA += A[i] * A[i];
          normB += B[i] * B[i];
      }
      return dotProduct / (Math.sqrt(normA) * Math.sqrt(normB));
  };"""

content = content.replace(app_states_old, app_states_new)

# 5. Simulation Logic
old_sim = """  const runSimulation = async () => {
    if (isSimulating) return;
    setIsSimulating(true);
    setStep(0);

    let pState = "NEUTRAL";
    if (metrics.hr > 100 || metrics.noise > 75) pState = "ELEVATED STRESS";
    else if (metrics.sleep < 6 && metrics.hrv < 40) pState = "FATIGUED";
    else if (metrics.hrv > 70 && metrics.sleep > 7) pState = "HIGH RECOVERY";
    setPredictedState(pState);

    const vec = `[0.87, -0.42, 0.15, ... 0.91]`;
    setLatentVector(vec);

    const posesOptions = {
      "ELEVATED STRESS": ["Child's Pose", "Legs-Up-The-Wall", "Seated Forward Bend", "Corpse Pose"],
      "FATIGUED": ["Supported Bridge", "Reclined Bound Angle", "Happy Baby", "Corpse Pose"],
      "HIGH RECOVERY": ["Vinyasa Flow", "Warrior II", "Boat Pose", "Headstand"],
      "NEUTRAL": ["Seated Stretch", "Cat-Cow", "Downward Dog", "Corpse Pose"]
    };
    setSelectedPoses(posesOptions[pState as keyof typeof posesOptions] || posesOptions["NEUTRAL"]);

    setStep(1); // Edge 1 active
    await new Promise(r => setTimeout(r, 1000));
    setStep(2); // Node 2 active
    await new Promise(r => setTimeout(r, 1000));
    setStep(3); // Node 2 cycling
    await new Promise(r => setTimeout(r, 1000));
    setStep(4); // Node 2 locked. Edge 2 active
    await new Promise(r => setTimeout(r, 1000));
    setStep(5); // Node 3 active (flashing)
    await new Promise(r => setTimeout(r, 1000));
    setStep(6); // Node 3 locked. Edge 3 active
    await new Promise(r => setTimeout(r, 1000));
    setStep(7); // Node 4 active (scanning)
    await new Promise(r => setTimeout(r, 1000));
    setStep(8); // Node 4 locked. Edge 4 active
    await new Promise(r => setTimeout(r, 1000));
    setStep(9); // Node 5 typing starts

    setIsSimulating(false);
  };"""

new_sim = """  const runSimulation = async () => {
    if (isSimulating || !onnxSession || !poseVectors || !scalerParams) return;
    setIsSimulating(true);
    setStep(0);
    setSlmText("Generating...");

    // 1. Sensor Fusion to Predict State
    let pState = "Energy";
    if (metrics.hr > 100 || metrics.noise > 75) pState = "Stress";
    else if (metrics.sleep > 6 && metrics.hrv > 60) pState = "Relaxation";
    setPredictedState(pState);
    
    // Animate to classification
    setStep(1); 
    await new Promise(r => setTimeout(r, 1000));
    setStep(2);
    await new Promise(r => setTimeout(r, 1000));
    setStep(3); 
    await new Promise(r => setTimeout(r, 1000));
    setStep(4);
    await new Promise(r => setTimeout(r, 1000));

    // 2. Build 17-dim Input Array
    const arr = new Float32Array(17);
    let idx = 0;
    arr[idx++] = pState === 'Energy' ? 1 : 0;
    arr[idx++] = pState === 'Relaxation' ? 1 : 0;
    arr[idx++] = pState === 'Stress' ? 1 : 0;
    
    arr[idx++] = userOptions.injury === 'Back Pain' ? 1 : 0;
    arr[idx++] = userOptions.injury === 'Knee Pain' ? 1 : 0;
    arr[idx++] = userOptions.injury === 'Neck Pain' ? 1 : 0;
    arr[idx++] = userOptions.injury === 'None' ? 1 : 0;
    arr[idx++] = userOptions.injury === 'Wrist Pain' ? 1 : 0;
    
    arr[idx++] = userOptions.goal === 'Balance' ? 1 : 0;
    arr[idx++] = userOptions.goal === 'Flexibility' ? 1 : 0;
    arr[idx++] = userOptions.goal === 'Relaxation' ? 1 : 0;
    arr[idx++] = userOptions.goal === 'Strength' ? 1 : 0;
    
    arr[idx++] = userOptions.location === 'Gym' ? 1 : 0;
    arr[idx++] = userOptions.location === 'Home' ? 1 : 0;
    arr[idx++] = userOptions.location === 'Office' ? 1 : 0;
    
    arr[idx++] = (metrics.sleep - scalerParams.sleep.mean) / scalerParams.sleep.scale;
    arr[idx++] = (metrics.noise - scalerParams.noise.mean) / scalerParams.noise.scale;

    setStep(5);
    await new Promise(r => setTimeout(r, 1000));

    // 3. ONNX Inference
    const tensor = new Tensor('float32', arr, [1, 17]);
    const feeds: Record<string, Tensor> = { user_features: tensor };
    const results = await onnxSession.run(feeds);
    const userEmbedding = results.user_embedding.data as Float32Array;
    
    setLatentVector(`[${userEmbedding[0].toFixed(2)}, ${userEmbedding[1].toFixed(2)}, ${userEmbedding[2].toFixed(2)}, ... ${userEmbedding[31].toFixed(2)}]`);

    setStep(6);
    await new Promise(r => setTimeout(r, 1000));
    setStep(7);

    // 4. Vector Search
    const matches = [];
    for (const pose in poseVectors) {
        const sim = cosineSimilarity(userEmbedding, poseVectors[pose]);
        matches.push({ pose, sim });
    }
    matches.sort((a, b) => b.sim - a.sim);
    const topPoses = matches.slice(0, 4).map(m => m.pose.replace(/-/g, ' '));
    setSelectedPoses(topPoses);
    
    await new Promise(r => setTimeout(r, 1000));
    setStep(8);
    await new Promise(r => setTimeout(r, 1000));
    setStep(9);

    // 5. SLM Generation via Web Worker
    if (worker.current) {
        const prompt = `Write a short 2 sentence natural yoga recommendation. User is in ${pState} state with ${userOptions.injury} injury at ${userOptions.location}. Recommended poses: ${topPoses.join(", ")}.`;
        worker.current.postMessage({ type: 'generate', text: prompt });
    }

    setIsSimulating(false);
  };"""

content = content.replace(old_sim, new_sim)

# 6. Update JSX calls
content = content.replace("<InputHubNode metrics={metrics} setMetrics={setMetrics} runSimulation={runSimulation} randomizeMetrics={randomizeMetrics} isSimulating={isSimulating} />", "<InputHubNode metrics={metrics} setMetrics={setMetrics} userOptions={userOptions} setUserOptions={setUserOptions} runSimulation={runSimulation} randomizeMetrics={randomizeMetrics} isSimulating={isSimulating} />")
content = content.replace("<IPhoneNode step={step} predictedState={predictedState} sleep={metrics.sleep} />", "<IPhoneNode step={step} slmText={slmText} />")

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)
print("Replaced successfully!")
