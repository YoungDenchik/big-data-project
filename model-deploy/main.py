from fastapi import FastAPI
from pydantic import BaseModel

from model_loader import llm_instance

app = FastAPI(title="Llama.cpp Medical Inference Server")

# ------------ Request Model ------------

class InferenceRequest(BaseModel):
    system_instruction: str
    patient_history: str


# ------------ Helper Function ------------

def run_inference(system_instruction: str, patient_history: str) -> str:

    messages = [
        {"role": "system", "content": system_instruction},
        {"role": "user",   "content": f"Patient history: {patient_history}"}
    ]

    response = llm_instance.create_chat_completion(
        messages=messages,
        temperature=0.1,
        top_p=0.9,
        top_k=40,
        repeat_penalty=1.02,
        max_tokens=None,
        stop=["<|im_end|>"]
    )
    
    return response["choices"][0]["message"]["content"]


# ------------ API Endpoint ------------

@app.post("/infer")
def infer(request: InferenceRequest):
    output = run_inference(
        system_instruction=request.system_instruction,
        patient_history=request.patient_history,
    )
    return {"response": output}
