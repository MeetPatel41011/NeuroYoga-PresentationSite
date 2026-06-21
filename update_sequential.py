import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

# Replace StateDetectionNode
old_state = """const StateDetectionNode = ({ step, predictedState }: any) => {
  const active = step >= 1;
  const cycling = step === 1;
  const locked = step >= 2;"""
new_state = """const StateDetectionNode = ({ step, predictedState }: any) => {
  const active = step >= 1;
  const cycling = step === 1;
  const locked = step >= 2;"""
content = content.replace(old_state, new_state)

# Replace LatentSpaceNode
old_latent = """const LatentSpaceNode = ({ step, latentVector }: any) => {
  const active = step >= 1;
  const locked = step >= 2;"""
new_latent = """const LatentSpaceNode = ({ step, latentVector }: any) => {
  const active = step >= 3;
  const locked = step >= 4;"""
content = content.replace(old_latent, new_latent)

# Replace PoseRotatorNode
old_pose = """const PoseRotatorNode = ({ step, selectedPoses }: any) => {
  const active = step >= 1;
  const locked = step >= 2;"""
new_pose = """const PoseRotatorNode = ({ step, selectedPoses }: any) => {
  const active = step >= 5;
  const locked = step >= 6;"""
content = content.replace(old_pose, new_pose)

# Replace IPhoneNode
old_iphone = """const IPhoneNode = ({ step, slmText }: any) => {
  const active = step >= 2;
  const startTyping = step >= 3;"""
new_iphone = """const IPhoneNode = ({ step, slmText }: any) => {
  const active = step >= 7;
  const startTyping = step >= 8;"""
content = content.replace(old_iphone, new_iphone)

# Replace the pipeline rendering block
old_pipeline = """              <CurvedArcEdge active={step >= 1} note="Sync Biometrics" stepIndex={2} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 1 ? (step < 2 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <StateDetectionNode step={step} predictedState={predictedState} />

              <CurvedArcEdge active={step >= 1} note="Extract State" stepIndex={4} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 1 ? (step < 2 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <LatentSpaceNode step={step} latentVector={latentVector} />

              <CurvedArcEdge active={step >= 1} note="Query Vector DB" stepIndex={6} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 1 ? (step < 2 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>

              <PoseRotatorNode step={step} selectedPoses={selectedPoses} />

              <CurvedArcEdge active={step >= 2} note="Export Schedule" stepIndex={7} />
              <div className="flex lg:hidden justify-center items-center shrink-0 mx-2 my-2">
                <ArrowDown className={`transition-colors ${step >= 2 ? (step < 3 ? "text-[#FF2D55] animate-pulse" : "text-[#FF2D55]") : "text-slate-800"}`} size={32} strokeWidth={2.5} />
              </div>"""

new_pipeline = """              <CurvedArcEdge active={step >= 1} note="Sync Biometrics" stepIndex={2} />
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
              </div>"""
content = content.replace(old_pipeline, new_pipeline)

# Replace runSimulation logic
old_sim = """  const runSimulation = async () => {
    if (isSimulating || !onnxSession || !poseVectors || !scalerParams) return;
    setIsSimulating(true);
    setStep(0);
    setSlmText("Generating...");

    // 1. Sensor Fusion to Predict State
    let pState = "Energy";
    if (metrics.hr > 100 || metrics.noise > 75) pState = "Stress";
    else if (metrics.sleep > 6 && metrics.hrv > 60) pState = "Relaxation";
    setPredictedState(pState);
    
    // Start animation for all 3 cards simultaneously
    setStep(1); 
    
    // Artificial delay to make the process feel weighty before locking in
    await new Promise(r => setTimeout(r, 2000));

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

    // 3. ONNX Inference
    const tensor = new Tensor('float32', arr, [1, 17]);
    const feeds: Record<string, Tensor> = { user_features: tensor };
    const results = await onnxSession.run(feeds);
    const userEmbedding = results.user_embedding.data as Float32Array;
    
    setLatentVector(`[${userEmbedding[0].toFixed(2)}, ${userEmbedding[1].toFixed(2)}, ${userEmbedding[2].toFixed(2)}, ... ${userEmbedding[31].toFixed(2)}]`);

    // 4. Vector Search
    const matches = [];
    for (const pose in poseVectors) {
        const sim = cosineSimilarity(userEmbedding, poseVectors[pose]);
        matches.push({ pose, sim });
    }
    matches.sort((a, b) => b.sim - a.sim);
    const topPoses = matches.slice(0, 4).map(m => m.pose.replace(/-/g, ' '));
    setSelectedPoses(topPoses);
    
    // Lock all 3 cards
    setStep(2);
    await new Promise(r => setTimeout(r, 1000));
    
    // Trigger iPhone SLM typing
    setStep(3);

    // 5. SLM Generation via Web Worker
    if (worker.current) {
        const prompt = `Write a short 2 sentence natural yoga recommendation. User is in ${pState} state with ${userOptions.injury} injury at ${userOptions.location}. Recommended poses: ${topPoses.join(", ")}.`;
        worker.current.postMessage({ type: 'generate', text: prompt });
    }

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

    // 3. ONNX Inference (runs instantly in background)
    const tensor = new Tensor('float32', arr, [1, 17]);
    const feeds: Record<string, Tensor> = { user_features: tensor };
    const results = await onnxSession.run(feeds);
    const userEmbedding = results.user_embedding.data as Float32Array;
    
    setLatentVector(`[${userEmbedding[0].toFixed(2)}, ${userEmbedding[1].toFixed(2)}, ${userEmbedding[2].toFixed(2)}, ... ${userEmbedding[31].toFixed(2)}]`);

    // 4. Vector Search
    const matches = [];
    for (const pose in poseVectors) {
        const sim = cosineSimilarity(userEmbedding, poseVectors[pose]);
        matches.push({ pose, sim });
    }
    matches.sort((a, b) => b.sim - a.sim);
    const topPoses = matches.slice(0, 4).map(m => m.pose.replace(/-/g, ' '));
    setSelectedPoses(topPoses);
    
    // Now sequence the animations fast, one by one
    setStep(1); // Card 1 active
    await new Promise(r => setTimeout(r, 600));
    setStep(2); // Card 1 locked
    await new Promise(r => setTimeout(r, 200));
    
    setStep(3); // Card 2 active
    await new Promise(r => setTimeout(r, 600));
    setStep(4); // Card 2 locked
    await new Promise(r => setTimeout(r, 200));

    setStep(5); // Card 3 active
    await new Promise(r => setTimeout(r, 600));
    setStep(6); // Card 3 locked
    await new Promise(r => setTimeout(r, 200));

    setStep(7); // iPhone active
    await new Promise(r => setTimeout(r, 200));
    
    // Trigger iPhone SLM typing quickly
    setStep(8);

    // 5. SLM Generation via Web Worker
    if (worker.current) {
        const prompt = `Write a short 2 sentence natural yoga recommendation. User is in ${pState} state with ${userOptions.injury} injury at ${userOptions.location}. Recommended poses: ${topPoses.join(", ")}.`;
        worker.current.postMessage({ type: 'generate', text: prompt });
    }

    setIsSimulating(false);
  };"""
content = content.replace(old_sim, new_sim)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)

print("App.tsx step logic rewritten to sequential!")