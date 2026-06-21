import re

with open("src/App.tsx", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Arrow Text
old_arrow_text = """        <p className="text-[12px] text-slate-300 font-medium leading-relaxed italic">
          User just need to specify these 3 thing and rest of the part will be automatic of captuing sensor data from watch and run whole system locally on the mobile.
        </p>"""
new_arrow_text = """        <p className="text-[12px] text-slate-300 font-medium leading-relaxed italic">
          Specify constraints here. The system autonomously fuses real-time smartwatch biometrics and executes the complete Dual-Encoder pipeline locally on the edge—ensuring zero latency and total data privacy.
        </p>"""
content = content.replace(old_arrow_text, new_arrow_text)

# 2. Card Titles
content = content.replace("Sensor Fusion<br />Classifier", "Biometric Feature<br />Extraction")
content = content.replace("User Latent<br />Vector", "Latent Space<br />Projection")
content = content.replace("Vector-to-Pose<br />Matching", "Cosine Similarity<br />Search")

# 3. Hero Text
old_hero = """          <p style={{
            fontSize: 'clamp(1rem, 2.5vw, 1.5rem)',
            color: 'rgba(255,255,255,0.9)',
            fontWeight: 300,
            letterSpacing: '0.02em',
            lineHeight: 1.6,
            maxWidth: '700px',
            margin: '0 auto',
          }}>
            An on-device AI pipeline that predicts the perfect yoga schedule based exactly on what your body needs—powered by smartwatch biometrics.
          </p>"""
new_hero = """          <p style={{
            fontSize: 'clamp(1rem, 2vw, 1.25rem)',
            color: 'rgba(255,255,255,0.9)',
            fontWeight: 300,
            letterSpacing: '0.02em',
            lineHeight: 1.6,
            maxWidth: '800px',
            margin: '0 auto',
          }}>
            An end-to-end edge AI architecture translating raw smartwatch biometrics into precision wellness protocols. Built from the ground up utilizing custom Dual-Encoder contrastive learning and local SLMs to deliver zero-latency, absolute-privacy inference.
          </p>"""
content = content.replace(old_hero, new_hero)

# 4. Scroll Quote
old_quote = """          <h2 style={{
            fontSize: 'clamp(1.5rem, 4.5vw, 3.5rem)',
            lineHeight: 1.25,
            fontWeight: 700,
            color: 'white',
          }}>
            "100% on-device AI. Under 10ms latency with minimal computation. Good for your watch, perfect for your body. It's not magic, it's structured architecture."
          </h2>"""
new_quote = """          <h2 style={{
            fontSize: 'clamp(1.5rem, 3.5vw, 2.5rem)',
            lineHeight: 1.3,
            fontWeight: 700,
            color: 'white',
          }}>
            "Zero-latency on-device inference. By shifting computation to the edge using ONNX and Transformers.js, this architecture guarantees absolute data privacy while maintaining high-fidelity semantic matching."
          </h2>"""
content = content.replace(old_quote, new_quote)

with open("src/App.tsx", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated ML Portfolio text!")