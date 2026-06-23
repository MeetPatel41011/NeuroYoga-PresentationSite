# NeuroYoga Architecture Showcase

This repository hosts the interactive frontend presentation for **NeuroYoga**, a cutting-edge Machine Learning pipeline that fuses real-time smartwatch biometrics with a Two-Tower (Dual Encoder) recommendation system.

## 🧠 Project Architecture

The core of this project revolves around bridging complex ML architectures with high-performance, on-device edge execution:

1. **Two-Tower Dual Encoder:** A scalable recommendation engine trained to map user biometric states (HR, HRV, sleep, noise levels) and user constraints (injuries, goals) into a shared latent space with pose embeddings.
2. **On-Device Inference:** The model has been compiled to `ONNX` and deployed directly to the browser using `onnxruntime-web`, ensuring zero-latency inference and 100% data privacy.
3. **Graph Neural Networks (GNN):** Leveraged for resolving complex spatial dependencies and classifying interconnected biometric data.
4. **Local SLM Orchestration:** A Small Language Model (SLM) running via Web Workers generates dynamic, conversational recommendations natively on the user's device.

## 🚀 Tech Stack

- **Machine Learning:** PyTorch, ONNX Runtime, LlamaParse, CoreML
- **Frontend Presentation:** React, TypeScript, Vite, Framer Motion, TailwindCSS
- **Deployment:** Vercel (Frontend), Edge Inference (Client-Side)

## 📂 Repository Structure

- `ml/`: Contains the core Jupyter Notebooks detailing the Two-Tower Architecture training pipeline, data extraction logic, and CoreML/ONNX exports.
- `src/`: The React application powering the interactive, scroll-driven visualization of the pipeline.
- `public/`: Hosts the exported `user_tower.onnx` models, scaler parameters, and precomputed embeddings for the edge-inference engine.

## 🛠️ Running Locally

1. Clone the repository
2. Install dependencies: `npm install`
3. Run the dev server: `npm run dev`

---
*Built to demonstrate scalable ML architecture and edge deployment strategies.*
