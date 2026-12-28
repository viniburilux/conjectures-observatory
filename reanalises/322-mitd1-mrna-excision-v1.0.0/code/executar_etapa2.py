#!/usr/bin/env python3
"""322 etapa2: held-out PRJNA886429 (786-O siMITD1 vs sicontrol), detector congelado.
PRE-REGISTRO-etapa2-heldout.md. Uso: executar_etapa2.py <scratch> (ref_longest_pc.fa,
ref_meta.json, exon_bounds.json, minimap2-2.28_x64-linux/ no scratch)."""
import hashlib, json, os, subprocess, sys, zlib
BASE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,BASE)
from detector import load_ref, candidates_from_sam
TMP=sys.argv[1]; N=2_000_000
RUNS={ # run: (condicao, url R1 ENA)
 "SRR21782184":("siMITD1_rep1","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/084/SRR21782184/SRR21782184_1.fastq.gz"),
 "SRR21782183":("siMITD1_rep2","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/083/SRR21782183/SRR21782183_1.fastq.gz"),
 "SRR21782182":("siMITD1_rep3","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/082/SRR21782182/SRR21782182_1.fastq.gz"),
 "SRR21782187":("sicontrol_rep1","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/087/SRR21782187/SRR21782187_1.fastq.gz"),
 "SRR21782186":("sicontrol_rep2","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/086/SRR21782186/SRR21782186_1.fastq.gz"),
 "SRR21782185":("sicontrol_rep3","https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR217/085/SRR21782185/SRR21782185_1.fastq.gz"),
}
def head_fq(url,n,out_path):
    gz=out_path+".gz"; CH=4<<20; got=os.path.getsize(gz) if os.path.exists(gz) else 0
    if got%CH: got=0
    def count():
        d=zlib.decompressobj(31); lines=0
        with open(gz,'rb') as fh:
            while True:
                c=fh.read(1<<20)
                if not c: break
                try: lines+=d.decompress(c).count(b'\n')
                except zlib.error: break
        return lines//4
    with open(gz,'ab' if got else 'wb') as fh:
        while got<320<<20:
            chunk=b''
            for att in range(15):
                p=subprocess.run(['curl','-sL','-r',f'{got}-{got+CH-1}',url],capture_output=True)
                chunk=p.stdout
                if len(chunk)==CH: break
                print("range",got,"tentativa",att+1,"bytes",len(chunk),flush=True)
                import time; time.sleep(10)
            if len(chunk)!=CH: raise SystemExit(f"range {got} falhou {url}")
            fh.write(chunk); fh.flush(); got+=CH
            if count()>=n: break
    d=zlib.decompressobj(31); buf=b''; lines=[]; cnt=0
    with open(gz,'rb') as fh, open(out_path,'wb') as out:
        done=False
        while not done:
            c=fh.read(1<<20)
            if not c: break
            try: buf+=d.decompress(c)
            except zlib.error: break
            parts=buf.split(b'\n'); buf=parts.pop()
            for line in parts:
                lines.append(line)
                if len(lines)==4:
                    out.write(b'\n'.join(lines)+b'\n'); lines=[]; cnt+=1
                    if cnt>=n: done=True; break
    os.remove(gz); return cnt

def main():
    refseqs,meta=load_ref(os.path.join(TMP,'ref_longest_pc.fa'),os.path.join(TMP,'ref_meta.json'))
    exon_bounds=json.load(open(os.path.join(TMP,'exon_bounds.json')))
    mm2=os.path.join(TMP,'minimap2-2.28_x64-linux','minimap2')
    out_path=os.path.join(BASE,'results','etapa2-contagem.json')
    out=json.load(open(out_path)) if os.path.exists(out_path) else {"estudo":"PRJNA886429","n_reads_alvo":N,"runs":{}}
    for acc,(cond,url) in RUNS.items():
        if out["runs"].get(acc,{}).get("reads_stream")==N:
            print(acc,"ja completo",flush=True); continue
        fq=os.path.join(TMP,f"head_{acc}.fq")
        n=head_fq(url,N,fq)
        if n<N: raise SystemExit(f"{acc} incompleto {n}")
        proc=subprocess.Popen([mm2,'-ax','sr','-t','2','--secondary=no',os.path.join(TMP,'ref_longest_pc.fa'),fq],
                              stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        r=candidates_from_sam((l.decode() for l in proc.stdout),refseqs,meta,exon_bounds)
        proc.wait(); os.remove(fq)
        out["runs"][acc]=dict(condicao=cond,url=url,reads_stream=n,total_sam=r['total'],
            mapped_mapq30=r['mapped'],reads_motivo=r['reads_motif'],reads_controle=r['reads_control'],
            gene_reads=r['gene_reads'],sites_motivo=sorted(list(s) for s in r['sites_motif']),
            sites_controle=sorted(list(s) for s in r['sites_control']))
        json.dump(out,open(out_path,'w'))
        print(acc,cond,"mapped",r['mapped'],"motivo sitios",len(r['sites_motif']),"controle sitios",len(r['sites_control']),flush=True)
    # painel top2000 por media nos 6 runs, leitura pre-registrada
    import collections
    mean=collections.Counter()
    for acc in RUNS:
        for g,c in out["runs"][acc]["gene_reads"].items(): mean[g]+=c/6
    panel=[g for g,_ in mean.most_common(2000)]; pset=set(panel)
    symbol={v['gene']:v.get('symbol','') for v in meta.values()}
    mitd1=[g for g,s in symbol.items() if s=='MITD1']
    resumo={"painel_top2000":panel,"mitd1_gene_ids":mitd1,"runs":{}}
    for acc in RUNS:
        r=out["runs"][acc]; panel_reads=sum(c for g,c in r["gene_reads"].items() if g in pset)
        sm=[s for s in r["sites_motivo"] if s[0] in pset]; sc=[s for s in r["sites_controle"] if s[0] in pset]
        resumo["runs"][acc]={"condicao":r["condicao"],"mapped_mapq30":r["mapped_mapq30"],
          "panel_reads":panel_reads,"sites_motivo_painel":len(sm),"sites_controle_painel":len(sc),
          "taxa_motivo_M_painel":len(sm)/panel_reads*1e6,"taxa_controle_M_painel":len(sc)/panel_reads*1e6,
          "mitd1_reads":sum(r["gene_reads"].get(g,0) for g in mitd1)}
    def agg(cond_prefix,key):
        vals=[v[key] for v in resumo["runs"].values() if v["condicao"].startswith(cond_prefix)]
        return sum(vals)/len(vals)
    resumo["rr_motivo_si_sobre_controle"]=agg("siMITD1","taxa_motivo_M_painel")/agg("sicontrol","taxa_motivo_M_painel")
    resumo["rr_controle_si_sobre_controle"]=agg("siMITD1","taxa_controle_M_painel")/agg("sicontrol","taxa_controle_M_painel")
    resumo["mitd1_reads_medio_si"]=agg("siMITD1","mitd1_reads"); resumo["mitd1_reads_medio_controle"]=agg("sicontrol","mitd1_reads")
    json.dump(resumo,open(os.path.join(BASE,'results','etapa2-resumo.json'),'w'),indent=1)
    print(json.dumps({k:v for k,v in resumo.items() if k!="painel_top2000"},indent=1))
    print("sha256 contagem",hashlib.sha256(open(out_path,'rb').read()).hexdigest())
if __name__=='__main__': main()
