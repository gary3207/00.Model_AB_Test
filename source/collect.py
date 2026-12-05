"""이미 켜진 llama-server 하나에 공개 문제만 전송. 서버를 기동/교체하지 않는다."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent

def budget(window, prompt_len, cap):
    return max(0, min(window - prompt_len - 64, cap or window))

def capture(request, q, ctx, cap, model):
    messages=[{'role':'user','content':q['prompt']}]
    row={'id':q['id'],'content':''}; start=time.monotonic()
    try:
        rendered=request('/apply-template',{'messages':messages})['prompt']
        n=len(request('/tokenize',{'content':rendered,'add_special':True,'parse_special':True})['tokens'])
        k=budget(ctx,n,cap); row.update(template_tokens=n,max_tokens=k)
        if k==0: row['finish_reason']='context'; return row
        start=time.monotonic()
        r=request('/v1/chat/completions',dict(model=model,messages=messages,temperature=0,seed=42,max_tokens=k,stream=False))
        ch=r['choices'][0]; u=r.get('usage',{}); t=r.get('timings',{})
        row.update(content=ch['message'].get('content') or '',finish_reason=ch.get('finish_reason') or 'incomplete',prompt_tokens=u.get('prompt_tokens'),completion_tokens=u.get('completion_tokens'),reasoning_tokens=(u.get('completion_tokens_details') or {}).get('reasoning_tokens'),gen_tps=t.get('predicted_per_second'),prefill_tps=t.get('prompt_per_second'))
    except (TimeoutError,urllib.error.URLError) as e:
        detail=str(e); status='timeout' if 'timed out' in detail.lower() else 'api_error'
        if isinstance(e,urllib.error.HTTPError):
            detail+=' '+e.read(8192).decode(errors='replace')
            if e.code in (400,413) and any(x in detail.lower() for x in ['context','n_ctx','exceed_context_size']): status='context'
        row.update(finish_reason=status,error=detail[:500])
    except (KeyError,ValueError,IndexError,TypeError) as e: row.update(finish_reason='api_error',error=str(e)[:500])
    finally: row['wall_s']=round(time.monotonic()-start,3)
    return row

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('output',type=Path); p.add_argument('--port',type=int,default=8080); p.add_argument('--expect',required=True,help='model_path에 들어 있어야 하는 파일명/부분 문자열'); p.add_argument('--only',nargs='+',help='지정 문항만, 기본 전체'); p.add_argument('--cap',type=int,help='공통 출력 상한, 기본 문맥의 남은 공간'); p.add_argument('--timeout',type=int,default=2400); p.add_argument('--effort-label',default='서버 기본값·미확인',help='서버 추론 설정 기록용; 모델 설정을 바꾸지 않음'); a=p.parse_args()
    if a.cap is not None and a.cap<1 or a.timeout<1: p.error('cap/timeout은 양수')
    def request(path,data=None):
        req=urllib.request.Request(f'http://127.0.0.1:{a.port}'+path,None if data is None else json.dumps(data).encode(),{'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=a.timeout) as f: return json.load(f)
    props=request('/props'); path=props.get('model_path') or ''; ctx=props['default_generation_settings']['n_ctx']
    if not a.expect or a.expect.casefold() not in path.casefold(): p.error(f'요청 모델 불일치: {path}')
    model=request('/v1/models')['data'][0]['id']; paper=(ROOT/'모델용_문제_v1.jsonl').read_bytes(); qs=[json.loads(line) for line in paper.splitlines() if line.strip()]; digest=hashlib.sha256(paper).hexdigest()
    if a.only:
        if set(a.only)-{q['id'] for q in qs}: p.error('없는 ID')
        qs=[q for q in qs if q['id'] in a.only]
    with a.output.open('x',encoding='utf-8') as f:
        for q in qs:
            row=capture(request,q,ctx,a.cap,model); row.update(model=model,model_path=path,context=ctx,effort_label=a.effort_label,temperature=0,seed=42,timeout_s=a.timeout,bank_sha256=digest)
            print(json.dumps(row,ensure_ascii=False),file=f,flush=True); print(q['id'],row['finish_reason'],row['wall_s'],flush=True)

if __name__=='__main__': main()
