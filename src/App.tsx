import { useState, useEffect, useRef, useCallback } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Activity, Brain, Smartphone, Scan, ArrowDown, Dices } from 'lucide-react';
import { OfflineArchitectureGrid } from './OfflineArchitectureGrid';
import { InferenceSession, Tensor } from 'onnxruntime-web';
import SketchyArrow from './SketchyArrow';

const CurvedArcEdge = ({ active, note, stepIndex }: { active: boolean, note: string, stepIndex: number }) => (
  <div className="flex flex-col items-center justify-center shrink-0 w-12 2xl:w-24 relative z-0 mx-1 hidden 2xl:flex h-24 self-center">
    <AnimatePresence>
      {active && (
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, y: -10 }}
          className="absolute top-0 left-1/2 -translate-x-1/2 whitespace-nowrap z-10 px-2.5 py-1 rounded-full bg-slate-900/90 backdrop-blur-md border border-[#FF2D55]/30 text-[8px] font-bold text-[#FF2D55] uppercase tracking-widest shadow-sm"
        >
          {note}
        </motion.div>
      )}
    </AnimatePresence>
    <svg className="w-full h-full" viewBox="0 0 100 100" preserveAspectRatio="none">
      <defs>
        <marker id={`arrow-${stepIndex}`} viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 0 L 10 5 L 0 10 z" fill="#FF2D55" />
        </marker>
        <clipPath id={`clip-${stepIndex}`}>
          <motion.rect
            x="0" y="0" height="100"
            initial={{ width: 0 }}
            animate={{ width: active ? 100 : 0 }}
            transition={{ duration: 1, ease: "easeInOut" }}
          />
        </clipPath>
      </defs>
      <path d="M 0,70 C 30,20 70,20 100,70" stroke="#334155" strokeWidth="2" strokeDasharray="4 4" fill="transparent" />
      <g clipPath={`url(#clip-${stepIndex})`}>
        <motion.path
          d="M 0,70 C 30,20 70,20 100,70"
          stroke="#FF2D55"
          strokeWidth="2.5"
          strokeDasharray="6 6"
          fill="transparent"
          markerEnd={`url(#arrow-${stepIndex})`}
          initial={{ strokeDashoffset: 24 }}
          animate={{ strokeDashoffset: active ? 0 : 24 }}
          transition={{ duration: 1, ease: "easeOut" }}
          style={{ filter: "drop-shadow(0 0 4px rgba(255,45,85,0.4))" }}
        />
      </g>
    </svg>
  </div>
);

const UserOptionsNode = ({ userOptions, setUserOptions, isSimulating }: any) => {
  return (
    <div className="relative flex flex-col items-center z-20">
      <div className="flex flex-col items-center w-56 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-4 rounded-[1.5rem] shadow-2xl relative z-10 mb-4">
        <div className="w-full flex flex-col gap-2">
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
      <div className="absolute left-full top-1/2 -translate-y-[50%] ml-2 w-[400px] hidden xl:flex flex-col items-start pointer-events-none">
        <p className="text-[11px] text-slate-300 font-medium leading-relaxed italic ml-[130px] mb-[-15px] max-w-[270px]">
          Specify constraints here. The system autonomously fuses real-time smartwatch biometrics and executes the complete Dual-Encoder pipeline locally on the edge—ensuring zero latency and total data privacy.
        </p>
        <SketchyArrow className="w-[180px] h-auto shrink-0 invert brightness-200 opacity-80" />
      </div>
    </div>
  );
};

const InputHubNode = ({ metrics, setMetrics, runSimulation, randomizeMetrics, isSimulating }: any) => {
  return (
    <div className="flex flex-col items-center w-64 shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-5 rounded-[2rem] shadow-2xl relative z-10">
      <img src="/Watch-Face.png" alt="Watch" className="w-24 h-auto drop-shadow-2xl mb-4" onError={(e) => e.currentTarget.src = 'https://via.placeholder.com/100'} />
      <div className="w-full flex flex-col gap-4 mb-6">
        {[
          { key: 'hr', label: 'HR', unit: 'bpm', min: 40, max: 180 },
          { key: 'hrv', label: 'HRV', unit: 'ms', min: 10, max: 120 },
          { key: 'sleep', label: 'SLEEP', unit: 'h', min: 2, max: 12, step: 0.1 },
          { key: 'noise', label: 'NOISE', unit: 'dB', min: 30, max: 100 }
        ].map((s, i) => (
          <div key={i} className="flex flex-col w-full gap-1">
            <div className="flex justify-between text-[10px] font-bold text-slate-400">
              <span>{s.label}</span>
              <span className="text-white">{metrics[s.key]} {s.unit}</span>
            </div>
            <input
              type="range"
              min={s.min}
              max={s.max}
              step={s.step || 1}
              value={metrics[s.key]}
              onChange={(e) => {
                if (!isSimulating) {
                  setMetrics({ ...metrics, [s.key]: Number(e.target.value) });
                }
              }}
              className="w-full h-1.5 bg-slate-800 rounded-full appearance-none cursor-pointer accent-[#FF2D55]"
            />
          </div>
        ))}
      </div>
      <div className="w-full flex gap-2">
        <button
          onClick={randomizeMetrics} disabled={isSimulating}
          className="flex items-center justify-center p-3 bg-slate-800 hover:bg-slate-700 text-slate-300 rounded-full transition-all active:scale-95 disabled:opacity-50"
          title="Randomize Values"
        >
          <Dices size={16} />
        </button>
        <button
          onClick={runSimulation} disabled={isSimulating}
          className={`flex-1 py-3 bg-[#FF2D55] hover:bg-[#FF3B30] text-white rounded-full text-xs font-bold shadow-[0_0_15px_rgba(255,45,85,0.4)] transition-all active:scale-95 disabled:opacity-50 ${!isSimulating ? 'animate-pulse' : ''}`}
        >
          {isSimulating ? "Processing..." : "Run System"}
        </button>
      </div>
    </div>
  );
};

const StateDetectionNode = ({ step, predictedState }: any) => {
  const active = step >= 1;
  const cycling = step === 1;
  const locked = step >= 2;
  const [displayState, setDisplayState] = useState("WAITING...");
  const options = ["RELAXED", "NEUTRAL", "FATIGUED", "HIGH FOCUS"];

  useEffect(() => {
    if (!active && !cycling && !locked) {
      setDisplayState("WAITING...");
      return;
    }
    if (locked) {
      setDisplayState(predictedState.toUpperCase());
      return;
    }
    if (cycling) {
      let i = 0;
      const interval = setInterval(() => {
        setDisplayState(options[i % options.length]);
        i++;
      }, 100);
      return () => clearInterval(interval);
    }
  }, [active, cycling, locked, predictedState]);

  return (
    <div className={`flex flex-col items-center justify-center w-64 min-w-[240px] h-[260px] shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-6 rounded-[2rem] transition-all duration-500 ${active ? 'opacity-100 scale-100' : 'opacity-40 scale-95 grayscale blur-sm'}`}>
      <Brain size={32} className={`mb-4 transition-all ${locked ? 'text-[#34C759] drop-shadow-[0_0_8px_rgba(52,199,89,0.8)]' : active ? 'text-[#FF2D55] animate-pulse' : 'text-slate-500'}`} />
      <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest text-center mb-2">Biometric Feature<br />Extraction</span>
      <div className="h-px w-full bg-slate-800 my-2" />
      <div className="h-6 overflow-hidden flex items-center justify-center w-full">
        <span className={`font-mono text-[10px] uppercase tracking-widest font-bold text-center ${locked ? 'text-[#34C759]' : 'text-slate-400'}`}>
          {displayState}
        </span>
      </div>
    </div>
  );
};

const LatentSpaceNode = ({ step, latentVector }: any) => {
  const active = step >= 3;
  const locked = step >= 4;
  const [displayVector, setDisplayVector] = useState("[0.00, 0.00, 0.00, ... 0.00]");

  useEffect(() => {
    if (!active) {
      setDisplayVector("[0.00, 0.00, 0.00, ... 0.00]");
      return;
    }
    if (locked) {
      setDisplayVector(latentVector);
      return;
    }
    const interval = setInterval(() => {
      setDisplayVector(`[${(Math.random() * 2 - 1).toFixed(2)}, ${(Math.random() * 2 - 1).toFixed(2)}, ${(Math.random() * 2 - 1).toFixed(2)}, ... ${(Math.random() * 2 - 1).toFixed(2)}]`);
    }, 50);
    return () => clearInterval(interval);
  }, [active, locked, latentVector]);

  return (
    <div className={`flex flex-col items-center justify-center w-64 min-w-[240px] h-[260px] shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-6 rounded-[2rem] transition-all duration-500 ${active ? 'opacity-100 scale-100' : 'opacity-40 scale-95 grayscale blur-sm'}`}>
      <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest text-center mb-4">Latent Space<br />Projection</span>
      <div className="w-full bg-slate-950 border border-slate-800 rounded-lg p-3 text-center shadow-inner overflow-hidden">
        <motion.span
          animate={{ opacity: active && !locked ? [0.4, 1, 0.4] : 1 }}
          transition={{ repeat: active && !locked ? Infinity : 0, duration: 0.2 }}
          className={`whitespace-nowrap font-mono text-[10px] uppercase tracking-widest font-bold ${locked ? 'text-[#34C759] drop-shadow-[0_0_5px_rgba(52,199,89,0.8)]' : 'text-slate-400'}`}
        >
          {displayVector}
        </motion.span>
      </div>
    </div>
  );
};

const PoseRotatorNode = ({ step, selectedPoses }: any) => {
  const active = step >= 5;
  const locked = step >= 6;

  return (
    <div className={`flex flex-col items-center justify-center w-64 min-w-[240px] h-[260px] shrink-0 bg-white/5 border border-white/10 backdrop-blur-xl p-6 rounded-[2rem] transition-allduration-500 ${active ? 'opacity-100 scale-100' : 'opacity-40 scale-95 grayscale blur-sm'}`}>
      <div className="flex items-center gap-2 mb-4">
        <Scan size={16} className={locked ? "text-[#34C759]" : active ? "text-[#FF2D55] animate-pulse" : "text-slate-500"} />
        <span className="text-[10px] font-bold text-slate-400 uppercase tracking-widest text-center">Cosine Similarity<br />Search</span>
      </div>

      <div className="w-full flex flex-col gap-2 min-h-[130px] justify-center">
        {!locked ? (
          <span className={`text-[10px] font-mono text-center ${active ? 'text-[#FF2D55] animate-pulse drop-shadow-[0_0_5px_rgba(255,45,85,0.8)]' : 'text-slate-600'}`}>
            {active ? "[Scanning 192 Poses...]" : "Waiting..."}
          </span>
        ) : (
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="flex flex-col gap-2 w-full">
            {selectedPoses.map((pose: string, i: number) => (
              <motion.div
                key={i} initial={{ opacity: 0, y: 5 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.1 }}
                className="w-full bg-white/10 border border-white/20 rounded-full py-1.5 px-3 text-center shadow-sm"
              >
                <span className="text-[9px] font-bold text-white uppercase tracking-wider">{pose}</span>
              </motion.div>
            ))}
          </motion.div>
        )}
      </div>
    </div>
  );
};

const IPhoneNode = ({ step, slmText }: any) => {
  const active = step >= 7;
  const startTyping = step >= 8;
  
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
          <div className="flex-1 bg-slate-900/50 rounded-xl p-3 border border-white/5 relative overflow-y-auto custom-scrollbar">
            <p className="text-[11px] text-slate-300 font-mono leading-relaxed relative z-10 whitespace-pre-wrap">
              {slmText}
              {startTyping && <span className="animate-pulse">_</span>}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default function App() {
  const [step, setStep] = useState(0);
  const [isSimulating, setIsSimulating] = useState(false);

  const [metrics, setMetrics] = useState({ hr: 82, hrv: 45, sleep: 6.5, noise: 40 });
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
  };

  // Refs for scroll-driven effects
  const textbox1Ref = useRef<HTMLDivElement>(null);
  const page1Ref = useRef<HTMLDivElement>(null);

  // Page 1 gradient stops: orange
  // #f5a76b = rgb(245,167,107)  #dc714c = rgb(220,113,76)  #c85a3a = rgb(200,90,58)
  // Page 2 gradient stops: navy
  // #1a1a2e = rgb(26,26,46)     #16213e = rgb(22,33,62)    #0f3460 = rgb(15,52,96)
  const lerp = (a: number, b: number, t: number) => Math.round(a + (b - a) * t);

  const handleScrollEffect = useCallback(() => {
    requestAnimationFrame(() => {
      const scrollY = window.scrollY;
      const viewportH = window.innerHeight;

      // We no longer cap progress at 1, we let it grow to trigger Phase 2
      const progress = scrollY / viewportH;

      // Textbox 1: solid → clean dissolve
      if (textbox1Ref.current) {
        const opacity1 = Math.max(1 - (progress * 1.5), 0);
        textbox1Ref.current.style.opacity = String(opacity1);
        textbox1Ref.current.style.filter = 'none';
      }

      // Fixed background: Two-Phase Interpolation
      if (page1Ref.current) {
        let r1, g1, b1, r2, g2, b2, r3, g3, b3;

        if (progress <= 1) {
          // Phase 1: Biometric Tech (Emerald/Blue) → Meditative Focus (Slate/Navy)
          r1 = lerp(110, 15, progress); g1 = lerp(231, 23, progress); b1 = lerp(183, 42, progress);
          r2 = lerp(56, 46, progress); g2 = lerp(189, 16, progress); b2 = lerp(248, 101, progress);
          r3 = lerp(99, 8, progress); g3 = lerp(102, 47, progress); b3 = lerp(241, 73, progress);
        } else {
          // Phase 2: Meditative Focus (Slate/Navy) → Pipeline Black (#09090b -> rgb(9,9,11))
          // Multiplying by 2 forces the transition to complete twice as fast
          // so it is 100% black by the time Section 3 is in view.
          const p2 = Math.min((progress - 1) * 2, 1);
          r1 = lerp(15, 9, p2); g1 = lerp(23, 9, p2); b1 = lerp(42, 11, p2);
          r2 = lerp(46, 9, p2); g2 = lerp(16, 9, p2); b2 = lerp(101, 11, p2);
          r3 = lerp(8, 9, p2); g3 = lerp(47, 9, p2); b3 = lerp(73, 11, p2);
        }

        page1Ref.current.style.background = `linear-gradient(160deg, rgb(${r1},${g1},${b1}) 0%, rgb(${r2},${g2},${b2}) 50%, rgb(${r3},${g3},${b3}) 100%)`;
      }
    });
  }, []);

  useEffect(() => {
    // Set initial state
    handleScrollEffect();
    window.addEventListener('scroll', handleScrollEffect, { passive: true });
    return () => window.removeEventListener('scroll', handleScrollEffect);
  }, [handleScrollEffect]);

  const randomizeMetrics = () => {
    if (isSimulating) return;
    setMetrics({
      hr: Math.floor(Math.random() * (140 - 50) + 50),
      hrv: Math.floor(Math.random() * (100 - 20) + 20),
      sleep: Number((Math.random() * (10 - 4) + 4).toFixed(1)),
      noise: Math.floor(Math.random() * (90 - 30) + 30)
    });
  };

  const runSimulation = async () => {
    if (isSimulating || !onnxSession || !poseVectors || !scalerParams) return;
    setIsSimulating(true);
    setStep(0);
    setSlmText("Generating...");

    // 1. Instant Sensor Fusion Math
    let pState = "Energy";
    if (metrics.hr > 100 || metrics.noise > 75) pState = "Stress";
    else if (metrics.sleep > 6 && metrics.hrv > 60) pState = "Relaxation";
    setPredictedState(pState);

    // 2. Start ONNX Inference + Vector Search asynchronously IMMEDIATELY
    const inferencePromise = (async () => {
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

      const tensor = new Tensor('float32', arr, [1, 17]);
      const feeds: Record<string, Tensor> = { user_features: tensor };
      const results = await onnxSession.run(feeds);
      const userEmbedding = results.user_embedding.data as Float32Array;
      
      const matches = [];
      for (const pose in poseVectors) {
          const sim = cosineSimilarity(userEmbedding, poseVectors[pose]);
          matches.push({ pose, sim });
      }
      matches.sort((a, b) => b.sim - a.sim);
      const topPoses = matches.slice(0, 4).map(m => m.pose.replace(/-/g, ' '));
      return { userEmbedding, topPoses };
    })();

    // 3. Lightning Fast Sequential Animation (Visuals overlap with inference)
    setStep(1); // Card 1 active
    await new Promise(r => setTimeout(r, 200));
    setStep(2); // Card 1 locked

    setStep(3); // Card 2 active (Flashing numbers indicating computation)
    
    // HOLD HERE ONLY IF INFERENCE IS STILL RUNNING
    const { userEmbedding, topPoses } = await inferencePromise;
    
    // Apply actual ONNX results to UI state
    setLatentVector(`[${userEmbedding[0].toFixed(2)}, ${userEmbedding[1].toFixed(2)}, ${userEmbedding[2].toFixed(2)}, ... ${userEmbedding[31].toFixed(2)}]`);
    setSelectedPoses(topPoses);
    
    // Proceed quickly through the rest of the pipeline
    setStep(4); // Card 2 locked with real vector
    await new Promise(r => setTimeout(r, 150));

    setStep(5); // Card 3 active
    await new Promise(r => setTimeout(r, 150));
    setStep(6); // Card 3 locked with matches
    await new Promise(r => setTimeout(r, 150));

    setStep(7); // iPhone active
    setStep(8); // iPhone typing SLM starts immediately

    // 4. Trigger SLM Generation via Web Worker
    if (worker.current) {
        const prompt = `Write a short 2 sentence natural yoga recommendation. User is in ${pState} state with ${userOptions.injury} injury at ${userOptions.location}. Recommended poses: ${topPoses.join(", ")}.`;
        worker.current.postMessage({ type: 'generate', text: prompt });
    }

    setIsSimulating(false);
  };

  return (
    <div
      className="min-h-screen w-full bg-[#09090b] text-white selection:bg-[#FF2D55]/20 overflow-x-hidden"
      style={{ fontFamily: '-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol"' }}
    >

      {/* ========== FIXED BACKGROUND LAYER ========== */}
      <div
        ref={page1Ref}
        style={{
          position: 'fixed',
          top: 0,
          left: 0,
          width: '100%',
          height: '100vh',
          zIndex: 0,
          // Initial state: matches progress = 0
          background: 'linear-gradient(160deg, rgb(110, 231, 183) 0%, rgb(56, 189, 248) 50%, rgb(99, 102, 241) 100%)'
        }}
      />

      {/* ========== PAGE 1 — Textbox 1 ========== */}
      <section
        id="page-1"
        style={{
          position: 'relative',
          zIndex: 10,
          height: '85vh', // <-- Reduced from 100vh to bring Page 2 up 1 scroll faster
          width: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          background: 'transparent',
        }}
      >
        <div ref={textbox1Ref} style={{ maxWidth: '900px', padding: '0 2rem', textAlign: 'center', willChange: 'filter, opacity', transition: 'none' }}>
          <h1 style={{
            fontSize: 'clamp(3rem, 12vw, 10rem)',
            lineHeight: 0.9,
            fontWeight: 700,
            letterSpacing: '-0.02em',
            marginBottom: '1.5rem',
            color: 'white',
          }}>
            NeuroYoga.
          </h1>
          <p style={{
            fontSize: 'clamp(1rem, 2vw, 1.25rem)',
            color: 'rgba(255,255,255,0.9)',
            fontWeight: 300,
            letterSpacing: '0.02em',
            lineHeight: 1.6,
            maxWidth: '800px',
            margin: '0 auto',
          }}>
            An end-to-end edge AI architecture translating raw smartwatch biometrics into precision yoga routines. Built from the ground up utilizing custom Dual-Encoder contrastive learning and local SLMs to deliver zero-latency.
          </p>
        </div>
      </section>

      {/* ========== PAGE 2 — Textbox 2 ========== */}
      <section
        id="page-2"
        style={{
          position: 'relative',
          zIndex: 10,
          height: '100vh',
          width: '100%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          background: 'transparent', // Let the fixed background show through
        }}
      >
        <div style={{ maxWidth: '900px', padding: '0 2rem', textAlign: 'center' }}>
          <h2 style={{
            fontSize: 'clamp(1.5rem, 3.5vw, 2.5rem)',
            lineHeight: 1.3,
            fontWeight: 700,
            color: 'white',
          }}>
            "Zero-latency on-device inference. By shifting computation to the edge using optimized models and ONNX, this architecture guarantees absolute 100% data privacy while maintaining semantic matching."
          </h2>
        </div>
      </section>


      {/* 3. Pipeline Section - Naturally follows native flow */}
      <div className="relative z-20 bg-transparent">
        {/* Pipeline Section */}
        <section className="xl:py-24 border-slate-200/20 w-full flex flex-col items-center overflow-hidden" id="section-3">
          <div className="w-full overflow-x-auto px-4 pb-12 pt-8 flex">
            <div className="flex flex-col lg:flex-row items-center gap-2 lg:gap-2 xl:gap-4 min-w-max m-auto">

              <div className="flex flex-col items-center">
                <UserOptionsNode userOptions={userOptions} setUserOptions={setUserOptions} isSimulating={isSimulating} />
                <InputHubNode metrics={metrics} setMetrics={setMetrics} runSimulation={runSimulation} randomizeMetrics={randomizeMetrics} isSimulating={isSimulating} />
              </div>

              <CurvedArcEdge active={step >= 1} note="Sync Biometrics" stepIndex={2} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 1 ? (step < 2 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <StateDetectionNode step={step} predictedState={predictedState} />

              <CurvedArcEdge active={step >= 3} note="Extract State" stepIndex={4} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 3 ? (step < 4 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <LatentSpaceNode step={step} latentVector={latentVector} />

              <CurvedArcEdge active={step >= 5} note="Query Vector DB" stepIndex={6} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 5 ? (step < 6 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <PoseRotatorNode step={step} selectedPoses={selectedPoses} />

              <CurvedArcEdge active={step >= 7} note="Export Schedule" stepIndex={7} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 7 ? (step < 8 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <IPhoneNode step={step} slmText={slmText} />

            </div>
          </div>
        </section>

        <div id="section-4">
          <OfflineArchitectureGrid />
        </div>

        <footer className="py-20 flex flex-col items-center border-t border-slate-200/20" id="section-5">
          <div className="flex items-center gap-2 mb-2 font-bold text-xl"><Activity className="text-[#FF2D55]" />NeuroYoga</div>
          <p className="opacity-60 text-xs font-medium">Built with Apple Health Precision.</p>
        </footer>
      </div>
    </div>
  );
}
