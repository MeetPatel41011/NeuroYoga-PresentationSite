import json
import logging
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from pydantic import ValidationError
from app.schemas.websocket_models import InferenceRequest, InferenceResponse, MessageStatus
from app.services.inference_service import InferenceService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()
inference_service = InferenceService()

@router.websocket("/ws/inference")
async def websocket_inference_endpoint(websocket: WebSocket):
    await websocket.accept()
    logger.info("Client connected to inference stream")
    
    try:
        while True:
            # Receive data from client
            try:
                # Setting a timeout or waiting for data
                data = await websocket.receive_text()
                raw_json = json.loads(data)
                
                # Strict validation of incoming payload
                request = InferenceRequest(**raw_json)
                
            except (json.JSONDecodeError, ValidationError) as e:
                error_res = InferenceResponse(
                    request_id="unknown",
                    status=MessageStatus.ERROR,
                    error_message=f"Invalid payload format: {str(e)}"
                )
                await websocket.send_text(error_res.json())
                continue
            except WebSocketDisconnect:
                break
            except Exception as e:
                logger.error(f"Unexpected error receiving data: {e}")
                break

            # Process inference and stream back
            try:
                # Send acknowledgement
                ack = InferenceResponse(
                    request_id=request.request_id,
                    status=MessageStatus.PROCESSING,
                    payload={"detail": "Inference started"}
                )
                await websocket.send_text(ack.json())

                # Execute streaming inference
                async for chunk in inference_service.stream_inference(request.input_data):
                    # Check for malformed data from the "model"
                    if chunk is None or not isinstance(chunk, dict):
                        raise ValueError("Malformed output from inference engine")

                    response = InferenceResponse(
                        request_id=request.request_id,
                        status=MessageStatus.PROCESSING,
                        payload=chunk
                    )
                    await websocket.send_text(response.json())

                # Final success message
                final_res = InferenceResponse(
                    request_id=request.request_id,
                    status=MessageStatus.SUCCESS,
                    payload={"detail": "Inference complete"}
                )
                await websocket.send_text(final_res.json())

            except ValueError as ve:
                logger.warning(f"Inference logic error: {ve}")
                error_res = InferenceResponse(
                    request_id=request.request_id,
                    status=MessageStatus.ERROR,
                    error_message=str(ve)
                )
                await websocket.send_text(error_res.json())
            except Exception as e:
                logger.error(f"Critical inference failure: {e}")
                error_res = InferenceResponse(
                    request_id=request.request_id,
                    status=MessageStatus.ERROR,
                    error_message="Internal Server Error"
                )
                await websocket.send_text(error_res.json())
                # Depending on severity, we might want to close the connection
                # await websocket.close(code=1011)
                # break

    except WebSocketDisconnect:
        logger.info("Client disconnected normally (mobile/network interruption)")
    except Exception as e:
        logger.error(f"WebSocket connection error: {e}")
    finally:
        # Cleanup code if needed (e.g. canceling background tasks)
        logger.info("WebSocket connection closed and cleaned up")
