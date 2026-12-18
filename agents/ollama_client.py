import os, requests
BASE=os.getenv("OLLAMA_BASE_URL","http://localhost:11434").rstrip("/")
MODEL=os.getenv("OLLAMA_MODEL","llama3.2:3b")
def ask(system, prompt):
    r=requests.post(BASE+"/api/chat",json={"model":MODEL,"stream":False,"messages":[{"role":"system","content":system},{"role":"user","content":str(prompt)}],"options":{"temperature":0.1}},timeout=180)
    r.raise_for_status(); return r.json()["message"]["content"]
