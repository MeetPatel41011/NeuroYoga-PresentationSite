import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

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

new_sim = """  const runSimulation = async () => {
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
  };"""

content = content.replace(old_sim, new_sim)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated App.tsx to use real-time asynchronous inference!")