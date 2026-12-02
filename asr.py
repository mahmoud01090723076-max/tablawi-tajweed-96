import subprocess,numpy as np,glob,os
from faster_whisper import WhisperModel
M=None
def model():
    global M
    if M is None:
        p=glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--OdyAsh--faster-whisper-base-ar-quran/snapshots/*'))[0]
        M=WhisperModel(p,compute_type='int8',cpu_threads=1)
    return M
def load(f,ss=None,t=None):
    c=['ffmpeg','-v','error']
    if ss is not None:c+=['-ss',f'{ss:.3f}']
    if t is not None:c+=['-t',f'{t:.3f}']
    c+=['-i',f,'-ac','1','-ar','16000','-f','f32le','-']
    return np.frombuffer(subprocess.check_output(c),dtype=np.float32)
def dur(f):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
def asr(a):
    segs,_=model().transcribe(a,language='ar',beam_size=1,condition_on_previous_text=False,word_timestamps=True,without_timestamps=False)
    return [(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
