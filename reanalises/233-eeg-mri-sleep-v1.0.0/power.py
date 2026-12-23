#!/usr/bin/env python3
"""Monte Carlo power for a signed EEG-predicted template projected onto 3-echo MRI.
The model works on participant-level condition summaries; no human effect/variance is fitted.
"""
import csv,json, pathlib as p,sys
import numpy as np
from scipy.stats import t
O=p.Path(sys.argv[1] if len(sys.argv)>1 else 'results');O.mkdir(exist_ok=True)
M=5000; SEED=2331223; NGRID=np.arange(12,401,4); MIN_N=8; TARGET=.8; ALPHA=.05
GAMMA=267.52218744e6
PROFILES={
 'favoravel':dict(t2star_ms=55.,noise_ref=5.,between_sd=8.,phys_between_sd=6.,echo_corr=.35,phys_corr=.35,administrative_loss=.08,min_n23=.10),
 'central':dict(t2star_ms=42.,noise_ref=8.,between_sd=12.,phys_between_sd=10.,echo_corr=.55,phys_corr=.65,administrative_loss=.15,min_n23=.15),
 'adverso':dict(t2star_ms=35.,noise_ref=13.,between_sd=18.,phys_between_sd=16.,echo_corr=.70,phys_corr=.85,administrative_loss=.25,min_n23=.20),
}
DESIGNS={'tres_TE_PE_duplo':([12.,24.,36.],[1.,-1.]),'tres_TE_PE_unico':([12.,24.,36.],[1.]),'TE_unico_PE_duplo':([36.],[1.,-1.])}
# [neuronal TE-even, TE-independent, PE-odd, measured TE-even physiological covariate].
SCENARIOS={
 'nulo':(0.,0.,0.,0.),'neuronal_5':(5.,0.,0.,0.),'neuronal_10':(10.,0.,0.,0.),'neuronal_15':(15.,0.,0.,0.),'neuronal_20':(20.,0.,0.,0.),'neuronal_30':(30.,0.,0.,0.),
 'TE0_20':(0.,20.,0.,0.),'fluxo_PE_impar_20':(0.,0.,20.,0.),'fisio_PE_par_mensurada_20':(0.,0.,0.,20.),'misto_neural20_fisio20_fluxo20':(20.,0.,20.,20.),
 'artefato_perfeitamente_aliasado_20':(20.,0.,0.,0.), # ground-truth neuronal 0; same observable law as neuronal_20
}
def read_rows(path):
 with path.open(newline='') as f:return list(csv.DictReader(f))
P=read_rows(O/'participantes.csv'); y=np.array([int(q['n_ER_both_modalities_reviewable'])/int(q['n_magnitude']) for q in P]);

def design(te,pe,cfg,phys_corr=None):
 n=len(te);m=len(pe);u=np.tile(np.array(te)/36.,m); p=np.repeat(pe,n); z=np.zeros_like(u)
 rho=cfg['phys_corr'] if phys_corr is None else phys_corr
 # Orthogonalized observed lag/space control provides a second projection, not a new participant.
 X=np.vstack([np.column_stack([u,np.ones_like(u),p*u,rho*u]),np.column_stack([z,z,z,np.sqrt(1-rho**2)*u])])
 # Equal total scan time: split observations over polarities. Echoes acquired within the same TR.
 sig=np.exp((np.array(te)-36.)/cfg['t2star_ms'])*np.sqrt(m)
 C=np.kron(np.eye(2*m),np.outer(sig,sig)*(cfg['echo_corr']+(1.-cfg['echo_corr'])*np.eye(n)))
 W=np.linalg.solve(np.linalg.cholesky(C),X); rk=np.linalg.matrix_rank(W)
 return rk, np.linalg.inv(W.T@W) if rk==4 else None

def table(name,rows):
 with (O/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def run():
 rows=[]; checks=[]; designs=[]; attr=[]
 for ip,(profile,cfg) in enumerate(PROFILES.items()):
  rng=np.random.default_rng(SEED+ip)
  fs=y[rng.integers(len(y),size=(M,NGRID[-1]))]
  keep=(fs>=cfg['min_n23']) & (rng.random(fs.shape)>=cfg['administrative_loss']); cnt=np.cumsum(keep,axis=1,dtype=np.int16)[:,NGRID-1]; valid=(cnt>=MIN_N); denom=np.maximum(1,cnt)
  qbase=keep*(fs**0.5)**-1*np.sqrt(np.median(y));
  for ncol,N in enumerate(NGRID):
   a=cnt[:,ncol];attr.append(dict(profile=profile,n_recrutado=N,n_retido_media=round(float(a.mean()),4),n_retido_p10=int(np.quantile(a,.1)),n_retido_p90=int(np.quantile(a,.9)),prob_n_menor8=round(float(np.mean(a<MIN_N)),5)))
  bg=rng.standard_normal((*keep.shape,4))*[cfg['between_sd'],cfg['phys_between_sd'],cfg['phys_between_sd'],cfg['phys_between_sd']]
  measurement=rng.standard_normal(bg.shape)
  tq={alpha:t.ppf(1-alpha,np.maximum(cnt-1,1)) for alpha in (.025,.05,.05/6.)}
  for label,(te,pe) in DESIGNS.items():
   rk,V=design(te,pe,cfg);rkalias,_=design(te,pe,cfg,1.)
   designs.append(dict(design=label,profile=profile,rank=rk,rank_if_exact_TE_even_alias=rkalias,noise_scale_neuronal=None if V is None else round(float(np.sqrt(V[0,0])),4),diagnostic_estimable_jointly=int(rk==4)))
   if V is None:continue
   err=(bg+(measurement@np.linalg.cholesky(V).T)*qbase[:,:,None]*cfg['noise_ref'])*keep[:,:,None]
   c0=np.cumsum(err,axis=1)[:,NGRID-1,:]; c1=np.cumsum(err*err,axis=1)[:,NGRID-1,:]
   mean=c0/denom[:,:,None];std=np.sqrt(np.maximum(0.,c1-c0*c0/denom[:,:,None])/np.maximum(1,cnt-1)[:,:,None]); se=std/np.sqrt(denom)[:,:,None]
   for case,betas in SCENARIOS.items():
    v=mean+betas;lo95=v[:,:,0]-tq[.025]*se[:,:,0]; hi95=v[:,:,0]+tq[.025]*se[:,:,0];lo90=v[:,:,0]-tq[.05]*se[:,:,0]; hi90=v[:,:,0]+tq[.05]*se[:,:,0]
    alternative=np.any(abs(v[:,:,1:])>tq[.05/6.][:,:,None]*se[:,:,1:],axis=2)&valid
    online=valid & (lo95>0);negative=valid & (hi95<0)
    # Stage 3: fixed decision margin with sensitivity to a residual B0/artifact bias bound.
    # This bound is NOT measured or assumed to exist in the actual human acquisition.
    for bound in (0.,3.,5.):
     delta=10.
     support_b=valid&(lo95-bound>delta);equiv_b=valid&(lo90-bound>-delta)&(hi90+bound<delta);opposite_b=valid&(hi95+bound<-delta)
     assert not (support_b&equiv_b).any()
     for N,pa,pb,pc,pd in zip(NGRID,support_b.mean(axis=0),equiv_b.mean(axis=0),(equiv_b&alternative).mean(axis=0),(~(support_b|equiv_b|opposite_b)).mean(axis=0)):
      checks.append(dict(profile=profile,case=case,margin_pt=delta,residual_bias_bound_pt=bound,n_recrutado=N,p_suporte_aparente=round(pa,5),p_equivalencia_aparente=round(pb,5),p_equivalencia_e_detecta_concorrente=round(pc,5),p_inconclusivo_exportado=round(pd,5)))
    for delta in (5.,10.,15.):
     support=valid&(lo95>delta); equiv=valid&(lo90>-delta)&(hi90<delta); opposite=valid&(hi95<-delta); undecided=~(support|equiv|opposite)
     prob=lambda z:np.round(z.mean(axis=0),5)
     pp=zip(prob(support),prob(equiv),prob(alternative),prob(alternative & equiv),prob(undecided),prob(online),prob(opposite),prob(negative))
     for N,pr in zip(NGRID,pp):
      rows.append(dict(profile=profile,case=case,margin_pt=delta,n_recrutado=N,p_suporte_aparente=pr[0],p_equivalencia_aparente=pr[1],p_detecta_concorrente_modelado=pr[2],p_equivalencia_e_detecta_concorrente=pr[3],p_inconclusivo_exportado=pr[4],p_positivo_acima_0=pr[5],p_oposto_relevante=pr[6],p_negativo_abaixo_0=pr[7]))
  del measurement,bg,err
 table('poder_grade.csv',rows);table('poder_desenhos_identificabilidade.csv',designs);table('poder_retencao.csv',attr);table('poder_margem_e_vies.csv',checks)
 bound_summary=[]
 for profile in PROFILES:
  for case in SCENARIOS:
   for bound in (0.,3.,5.):
    r=[q for q in checks if q['profile']==profile and q['case']==case and q['residual_bias_bound_pt']==bound];
    get=lambda key:next((int(x['n_recrutado']) for x in r if x[key]>=TARGET),None)
    bound_summary.append(dict(profile=profile,case=case,margin_pt=10,residual_bias_bound_pt=bound,n80_suporte=get('p_suporte_aparente'),n80_equivalencia=get('p_equivalencia_aparente'),n80_equivalencia_e_concorrente=get('p_equivalencia_e_detecta_concorrente')))
 table('poder_margem_e_vies_resumo.csv',bound_summary)
 rowsum=[]
 for profile in PROFILES:
  for delta in (5.,10.,15.):
   for case in SCENARIOS:
    r=[v for v in rows if v['profile']==profile and v['margin_pt']==delta and v['case']==case];
    at=lambda metric:next((int(u['n_recrutado']) for u in r if u[metric]>=TARGET),None)
    pick=lambda nn:next(v for v in r if v['n_recrutado']==nn)
    rowsum.append(dict(profile=profile,case=case,margin_pt=delta,n80_suporte_aparente=at('p_suporte_aparente'),n80_equivalencia_aparente=at('p_equivalencia_aparente'),n80_equivalencia_e_concorrente=at('p_equivalencia_e_detecta_concorrente'),p_suporte_N80=pick(80)['p_suporte_aparente'],p_equivalencia_N80=pick(80)['p_equivalencia_aparente'],p_suporte_N160=pick(160)['p_suporte_aparente'],p_equiv_N160=pick(160)['p_equivalencia_aparente'],p_alt_N80=pick(80)['p_detecta_concorrente_modelado']))
 table('poder_resumo.csv',rowsum)
 meta=dict(replicates=M,seed=SEED,range_recruited=[int(NGRID[0]),int(NGRID[-1]),4],target=TARGET,min_retained=MIN_N,median_metadata_only_n23=float(np.median(y)),retention_draws=y.tolist(),treat_true_effects_pt_equivalent=SCENARIOS,profiles=PROFILES,designs=DESIGNS,delta_sensitivity_pt=[5,10,15],bias_bound_sensitivity_pt=[0,3,5],alpha=ALPHA,gamma_rad_per_s_per_t=GAMMA,deg_at_36ms_per_10pt=GAMMA*.036*1e-11*180/np.pi,mode='Monte Carlo with participant-level projection and parametric Gaussian GLS; NOT fitted to human phase or adequate for an exact mimic',mc_max_probability_se=float(.5/np.sqrt(M)))
 (O/'poder_parametros.json').write_text(json.dumps(meta,indent=2));
 for r in rowsum:
  if r['case'] in ('nulo','neuronal_20','misto_neural20_fisio20_fluxo20') and r['margin_pt']==10:print(r)
if __name__=='__main__':run()
