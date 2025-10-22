import numpy as np, json, os
from typing import List, Dict, Any
from openai import OpenAI
from ..app_extras import require_api_key

EMB_MODEL = "text-embedding-3-small"
_store_path = os.path.join(os.path.dirname(__file__), "mem_store.jsonl")

def _cosine(a, b):
    denom = (np.linalg.norm(a)*np.linalg.norm(b)) or 1e-8
    return float(np.dot(a,b)/denom)

def _client():
    api_key = require_api_key()
    return OpenAI(api_key=api_key)

def _embed(text:str)->List[float]:
    resp = _client().embeddings.create(model=EMB_MODEL, input=text)
    return resp.data[0].embedding

def add_doc(doc_id: str, text: str)->None:
    vec = _embed(text)
    with open(_store_path,"a",encoding="utf-8") as f:
        f.write(json.dumps({"id":doc_id,"text":text,"vec":vec})+"\\n")

def search(query: str, k:int=4)->List[Dict[str,Any]]:
    if not os.path.exists(_store_path): return []
    qv = np.array(_embed(query), dtype=np.float32)
    results=[]
    with open(_store_path,"r",encoding="utf-8") as f:
        for line in f:
            item=json.loads(line)
            v=np.array(item["vec"], dtype=np.float32)
            results.append({**item,"score":_cosine(qv,v)})
    return sorted(results,key=lambda x:x["score"], reverse=True)[:k]
