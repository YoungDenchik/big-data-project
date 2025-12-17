from llama_cpp import Llama

def load_llm():
    llm = Llama(
        model_path="/home/ec2-user/model-deploy/biomistral/BioMistral-7B.Q3_K_L.gguf",
        n_ctx=8192,
        n_threads=2,    
        n_gpu_layers=0  # якщо CPU inference
    )
    return llm

llm_instance = load_llm()
