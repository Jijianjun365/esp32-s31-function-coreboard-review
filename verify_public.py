"""Standard-library checks for package hashes, complete intervals and headline math."""
import hashlib,json,math,re
from pathlib import Path
from statistics import mean
ROOT=Path(__file__).resolve().parent
def load(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
hashfile=ROOT/'SHA256SUMS.json'
if not hashfile.exists():raise SystemExit('SHA256SUMS.json missing; package has not been sealed')
hashes=load('SHA256SUMS.json')
for name,expected in hashes.items():
    p=(ROOT/name).resolve()
    assert p.is_relative_to(ROOT.resolve()),name
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected,name
for name in ['01_mixed_ethernet','03_wifi_sta','04_wifi_softap','05_diagnosis','06_wired']:
    for r in load('data/'+name+'.json'):
        if name!='01_mixed_ethernet':
            logs=list((ROOT/'logs').glob(name+'__'+r['label']+'_*'))
            assert len(logs)==1,(name,r['label'])
            regex=r'\[\s*\d+\]\s*([\d.]+)\s*-\s*([\d.]+)\s+sec\s+([\d.]+)\s+([KMG]?Bytes)\s+([\d.]+)\s+([KMG]?bits/sec)'
            factor={'bits/sec':1e-6,'Kbits/sec':.001,'Mbits/sec':1,'Gbits/sec':1000}
            extracted=[]
            for m in re.finditer(regex,logs[0].read_text(encoding='utf-8')):
                start,end=map(float,m.group(1,2))
                if 0<=start<end<=r['requested_seconds'] and abs(end-start-1)<.01:
                    extracted.append(dict(start=start,end=end,mbps=float(m[5])*factor[m[6]]))
            assert sorted(extracted,key=lambda x:x['start'])==r['intervals'],r['label']
        if r['complete_receiver_window']:
            assert r['interval_count']==r['requested_seconds']==len(r['intervals'])
            for i,interval in enumerate(r['intervals']):
                assert math.isclose(interval['start'],i,abs_tol=.001)
                assert math.isclose(interval['end'],i+1,abs_tol=.001)
            assert math.isclose(mean(x['mbps'] for x in r['intervals']),r['receiver_mbps'],abs_tol=1e-6)
usb=load('data/07_usb_read.json')
assert len(usb)==9 and len({r['crc32'] for r in usb})==1
usb_log=(ROOT/'logs/07_usb__flashdrive_formal.log').read_text(encoding='utf-8')
usb_raw=[json.loads(x) for x in re.findall(r'BENCH_RESULT (\{[^\r\n]+\})',usb_log)]
assert usb_raw==[{k:v for k,v in r.items() if k!='timestamp_local'} for r in usb]
for r in usb:
    assert r['complete'] and r['bytes']==64*1024*1024 and r['io_errors']==0
    assert math.isclose(r['bytes']*8/r['io_us'],r['io_mbps'],abs_tol=1e-6)
    assert math.isclose(r['bytes']*8/r['wall_us'],r['wall_mbps'],abs_tol=1e-6)
loop=load('data/02_external_loop.json')
assert len(loop)==19
for r in loop:
    assert r['rx_unique']<=r['sent']<=r['attempts']
    assert math.isclose(r['rx_window']*r['payload_bytes']*8/r['seconds']/1e6,r['rx_mbps'],abs_tol=1e-6)
summary=load('data/key_results.json')
for r in summary:
    if r['test']=='07_usb_read':
        subset=[x for x in usb if x['chunk_bytes']==r['chunk_bytes']]
        assert len(subset)==r['n']
        assert math.isclose(mean(x['io_mbps'] for x in subset),r['io_mean_mbps'],abs_tol=1e-6)
    else:
        subset=[x for x in load('data/'+r['test']+'.json') if x['protocol']=='tcp' and x['direction']==r['direction'] and (r['test']!='06_wired' or x['label'].startswith('wired_'))]
        assert len(subset)==r['n']
        assert math.isclose(mean(x['receiver_mbps'] for x in subset),r['mean_mbps'],abs_tol=1e-6)
failed=[x for x in load('data/06_wired.json') if x['label']=='wired_udp_rx_300000000_r1'][0]
assert not failed['complete_receiver_window'] and failed['receiver_mbps'] is None
html=(ROOT/'index.html').read_text(encoding='utf-8')
for link in re.findall(r'href="([^\"]+)"',html):
    if not link.startswith(('http:','https:','#')):assert (ROOT/link).is_file(),link
print(f'PASS: {len(hashes)} hashes; 7 measurement groups; 9 USB runs; 19 loop runs; headline arithmetic and report links. This checks internal consistency, not independent reproduction of hardware measurements.')
