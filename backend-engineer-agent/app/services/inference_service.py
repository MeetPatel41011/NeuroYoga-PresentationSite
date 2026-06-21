import asyncio
import random
import logging

logger = logging.getLogger(__name__)

class InferenceService:
    def __init__(self):
        # In a real scenario, this would load the ONNX session
        # self.session = ort.InferenceSession("model.onnx")
        pass

    async def run_inference(self, data: list[float]):
        """
        Simulates running an ONNX model inference.
        Includes simulated malformed outputs and latency.
        """
        # Simulate processing time
        await asyncio.sleep(0.1)

        # Simulate rare malformed output from model
        if random.random() < 0.1:
            logger.error("Model yielded malformed tensor output")
            return None  # Or raise an exception

        # Simulate normal result
        result = [x * 1.1 for x in data]
        return result

    async def stream_inference(self, data: list[float], steps: int = 5):
        """
        Simulates a streaming inference process.
        """
        for i in range(steps):
            await asyncio.sleep(0.2)
            
            # Simulate a failure mid-stream
            if random.random() < 0.05:
                raise ValueError("Internal Model Error during calculation")

            yield {"step": i, "result": [x + i for x in data]}
