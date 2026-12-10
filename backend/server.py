import os, secrets, tempfile, threading
import torch
from fastapi import FastAPI, Form, File, UploadFile, Header, HTTPException
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from diffusers import WanPipeline
from diffusers.utils import export_to_video
app=FastAPI()
lock=threading.Lock()
pipe=None
@app.post('/generate')
def generate(prompt:str=Form(...),ratio:str=Form('16:9'),image:UploadFile|None=File(None),authorization:str=Header('')):
    global pipe
    if not secrets.compare_digest(authorization,'Bearer '+os.environ['DIDA_TOKEN']): raise HTTPException(401)
    if image is not None: raise HTTPException(501,'Image generation not implemented in this version')
    if ratio not in ('16:9','9:16','1:1'): raise HTTPException(400)
    w,h={'16:9':(832,480),'9:16':(480,832),'1:1':(480,480)}[ratio]
    with lock:
        if pipe is None:
            pipe=WanPipeline.from_pretrained('Wan-AI/Wan2.1-T2V-1.3B-Diffusers',torch_dtype=torch.bfloat16)
            pipe.enable_model_cpu_offload()
        frames=pipe(prompt=prompt,width=w,height=h,num_frames=49,num_inference_steps=25).frames[0]
        fd,path=tempfile.mkstemp(suffix='.mp4');os.close(fd)
        export_to_video(frames,path,fps=16)
    return FileResponse(path,media_type='video/mp4',background=BackgroundTask(os.unlink,path))
