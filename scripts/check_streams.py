"""Check streams; automatically promote only explicitly approved, tested alternatives."""
import datetime, json, os, re, subprocess, time, urllib.request
from pathlib import Path
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor

FAM='https://raw.githubusercontent.com/famelack/famelack-data/main/tv/countries/fr.json'
IPTV='https://iptv-org.github.io/api/streams.json'
FAM_NAMES={'tf1':'TF1','france2':'France 2','france3':'France 3 National','france4':'France 4','france5':'France 5','m6':'M6','arte':'arte','w9':'W9','6ter':'6ter','tfx':'TFX','tf1seriesfilms':'TF1 Series Films','africanewsfr':'Africanews French'}
IPTV_IDS={'tf1':'TF1.fr','france2':'France2.fr','france3':'France3.fr','france4':'France4.fr','france5':'France5.fr','m6':'M6.fr','arte':'Arte.fr','w9':'W9.fr','6ter':'6ter.fr','tfx':'TFX.fr','tf1seriesfilms':'TF1SeriesFilms.fr','africanewsfr':'Africanews.fr'}

def safe_url(url):
    try:
        u=urlsplit(url)
        return u.scheme=='https' and bool(u.hostname) and not u.username and not u.password and not u.query and u.port in (None,443) and '.' in u.hostname and not re.fullmatch(r'[0-9.]+',u.hostname) and u.hostname.endswith(('.com','.net','.org','.fr','.media','.tv'))
    except (ValueError,TypeError):return False

def check(url):
    if not safe_url(url):return {'result':'unverified','reason':'URL hors périmètre du contrôle HTTPS conservateur'}
    # FFmpeg decodes real video, with bounded time. No media file is saved.
    cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-rw_timeout','8000000','-protocol_whitelist','https,tls,tcp,crypto','-i',url,'-map','0:v:0','-an','-t','4','-f','null','-','-progress','pipe:1','-nostats']
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=30)
        frames=[int(s) for s in re.findall(r'^frame=(\d+)',r.stdout,re.M)]
        if r.returncode==0 and frames and max(frames)>0:return {'result':'ok','frames':max(frames)}
        return {'result':'failed','reason':'Pas de décodage vidéo confirmé'}
    except subprocess.TimeoutExpired:return {'result':'failed','reason':'Délai dépassé'}
    except OSError:return {'result':'unverified','reason':'FFmpeg indisponible'}

def confirm(c):
    results=[]
    for i in range(3):
        result=check(c['url']);results.append(result)
        if result['result']!='failed':break
        if i<2:time.sleep(5)
    return {'id':c['id'],'name':c['name'],'checks':results,'result':results[-1]['result']}

def fetch(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Ma-TV-maintenance/0.5'})
    with urllib.request.urlopen(req,timeout=20) as r:return json.loads(r.read(16*1024*1024))

def suggestions(c,fam,iptv):
    candidates=[];seen={c['url']}
    for item in fam:
        if (item.get('nanoid')==c.get('famelack_id') and c.get('famelack_id') or item.get('name')==FAM_NAMES.get(c['id'])) and 'fra' in item.get('languages',[]) and not item.get('isGeoBlocked'):
            for u in item.get('sources',{}).get('streams',[]):candidates.append(('Famelack',u))
    # IPTV-org language for Africanews may be ambiguous: do not infer a match.
    for item in iptv:
        if c['id']!='africanewsfr' and item.get('channel')==IPTV_IDS.get(c['id']) and not item.get('http_referrer') and not item.get('user_agent'):candidates.append(('IPTV-org',item.get('url')))
    output=[]
    for source,url in candidates:
        if not safe_url(url) or url in seen:continue
        seen.add(url)
        output.append({'source':source,'url':url,'validation':'à vérifier'})
        if len(output)>=3:break
    return output

def approved_sources(c, policy):
    # Approval is per exact URL and channel, including language/quality/local playback.
    return [u for u in policy.get(c['id'], []) if safe_url(u) and u != c['url']]

def maintain(c, result, candidates, policy, probe=check):
    approved = approved_sources(c, policy)
    candidate_urls = list(dict.fromkeys(approved + [x['url'] for x in candidates]))
    for url in candidate_urls:
        if url not in approved:
            continue
        first, second = probe(url), probe(url)
        result.setdefault('alternative_checks', []).append({'url':url,'checks':[first,second]})
        if first['result'] == second['result'] == 'ok':
            previous = c['url']
            c['url'] = url
            c['status'] = 'approved_replacement_checked'
            c['fallback_urls'] = [u for u in approved if u != url]
            return {'id':c['id'],'previous':previous,'replacement':url}
    return None

def main():
    path=Path('channels.json')
    catalogue=json.loads(path.read_text(encoding='utf-8'))
    policy=json.loads(Path('approved-streams.json').read_text(encoding='utf-8'))['approved']
    channels=[c for c in catalogue['channels'] if c.get('enabled') and c.get('id')!='demo']
    with ThreadPoolExecutor(max_workers=3) as pool: results=list(pool.map(confirm,channels))
    report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'mode':'automatic_approved_only','limitations':'GitHub ne valide ni le Portugal, ni Titan OS, ni les droits de diffusion. Les URL alternatives doivent être préapprouvées.','catalogue_errors':[],'channels':results,'changes':[]}
    failed=[r for r in results if r['result']=='failed']
    if failed:
        datasets=[]
        for name,url in [('Famelack',FAM),('IPTV-org',IPTV)]:
            try:
                data=fetch(url)
                if not isinstance(data,list):raise ValueError('Format inattendu')
                datasets.append(data)
            except Exception as e:
                report['catalogue_errors'].append({'source':name,'error':type(e).__name__});datasets.append([])
        for r in failed:
            c=next(c for c in channels if c['id']==r['id']);r['candidates']=suggestions(c,*datasets)
            change=maintain(c,r,r['candidates'],policy)
            if change:report['changes'].append(change)
            else:r['action']='Conservé : aucun secours approuvé et fonctionnel'
    # Expose only approved backup URLs to the browser; never overwrite a working primary.
    changed=bool(report['changes'])
    for c in channels:
        backups=approved_sources(c,policy)
        if c.get('fallback_urls',[])!=backups:
            c['fallback_urls']=backups;changed=True
    if changed:
        path.write_text(json.dumps(catalogue,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if report['changes']:
        with open('stream-history.jsonl','a',encoding='utf-8') as f:
            for change in report['changes']:f.write(json.dumps({'timestamp_utc':report['timestamp_utc'],**change},ensure_ascii=False)+'\n')
    Path('stream-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    summary='\n'.join(f"- {r['name']} : {r['result']}" for r in results)+f"\n- Remplacements : {len(report['changes'])}"
    print(summary)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf-8') as f:f.write('## Contrôle Ma-TV\n\n'+summary+'\n')
if __name__=='__main__':main()
