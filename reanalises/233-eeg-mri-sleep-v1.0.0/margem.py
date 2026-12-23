#!/usr/bin/env python3
"""Decision rule for one prespecified signed, participant-level effect (pT-equivalent)."""
import argparse, json, math

def assess(ci90, ci95, bias_bound, gates_pass, delta=10.0):
    """Intervals must belong to the same effect and model. No gate can be inferred from p-values."""
    lo90, hi90 = ci90; lo95, hi95 = ci95
    if not all(math.isfinite(v) for v in (lo90,hi90,lo95,hi95,delta)) or not lo95 <= lo90 <= hi90 <= hi95 or delta<=0:
        raise ValueError('Use intervalos válidos, aninhados, do mesmo estimando e margem positiva.')
    if bias_bound is not None and (not math.isfinite(bias_bound) or bias_bound<0):
        raise ValueError('Limite de viés deve ser finito e não negativo quando conhecido.')
    if not gates_pass or bias_bound is None:
        return {'decision':'inconclusivo_para_origem_e_equivalencia','reason':'controles não validados ou viés residual não limitado'}
    a90=(lo90-bias_bound,hi90+bias_bound); a95=(lo95-bias_bound,hi95+bias_bound)
    if a95[0]>delta:decision='apoio_ao_componente_previsto_nas_condicoes_testadas'
    elif a90[0]>-delta and a90[1]<delta:decision='equivalente_a_ausencia_de_componente_relevante'
    elif a95[1]<-delta:decision='efeito_relevante_em_sentido_oposto'
    else:decision='inconclusivo'
    return dict(decision=decision,delta_pt=delta,bias_bound_pt=bias_bound,expanded_ci90_pt=a90,expanded_ci95_pt=a95)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ic90',nargs=2,type=float,required=True);p.add_argument('--ic95',nargs=2,type=float,required=True)
    p.add_argument('--vies-limite',type=float);p.add_argument('--controles-validados',action='store_true')
    a=p.parse_args();print(json.dumps(assess(a.ic90,a.ic95,a.vies_limite,a.controles_validados),indent=2,ensure_ascii=False))
