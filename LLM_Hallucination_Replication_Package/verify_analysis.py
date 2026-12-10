from pathlib import Path
from itertools import combinations
import pandas as pd
import numpy as np
from statsmodels.stats.contingency_tables import cochrans_q, mcnemar
from statsmodels.stats.multitest import multipletests

root = Path(__file__).resolve().parent
raw = pd.read_csv(root / 'combined_results_recovered.csv')
a = pd.read_csv(root / 'final_evaluation_audited.csv')
keys = ['question_id','model','prompt_type']
assert len(raw)==1800 and not raw.duplicated(keys).any()
ids = raw.question_id.drop_duplicates().sort_values().sample(n=50, random_state=42)
assert set(ids)==set(a.question_id) and len(a)==450
pd.testing.assert_frame_equal(raw[raw.question_id.isin(ids)].sort_values(keys).reset_index(drop=True), a[raw.columns].sort_values(keys).reset_index(drop=True))
flag = a.hallucination_label.eq('needs_review')
primary = a[~a.question_id.isin(a.loc[flag,'question_id'])].copy()
sensitivity = a[~flag].copy()
for name, d in [('primary_analysis',primary),('sensitivity_analysis',sensitivity)]:
    pd.testing.assert_frame_equal(d.reset_index(drop=True),pd.read_csv(root / (name+'.csv')))
    for key in ['model','prompt_type']:
        print(name,key)
        print(d.groupby(key).hallucination_label.agg(total='size',hallucinations=lambda x:x.eq('hallucination').sum(),rate=lambda x:100*x.eq('hallucination').mean()))
primary['h'] = primary.hallucination_label.eq('hallucination').astype(int)
qs=[]; pairs=[]; labels=[]
for rq, group, condition in [('RQ1','prompt_type','model'),('RQ2','model','prompt_type')]:
    for name,d in primary.groupby(group):
        w=d.pivot(index='question_id',columns=condition,values='h')
        assert w.shape==(42,3)
        q=cochrans_q(w.to_numpy());qs.append(q.pvalue);labels.append((rq,name))
        if rq=='RQ2' or name=='direct':
            for x,y in combinations(w.columns,2):
                t=pd.crosstab(w[x],w[y]).reindex(index=[0,1],columns=[0,1],fill_value=0)
                pairs.append(mcnemar(t,exact=True).pvalue)
qadj=multipletests(qs,method='holm')[1]
padj=multipletests(pairs,method='holm')[1]
for label,p in zip(labels,qadj): print(label,p)
assert np.allclose(sorted(qadj),sorted(pd.read_csv(root/'statistical_results.csv').adjusted_p_value),rtol=1e-6,atol=1e-16)
assert np.allclose(sorted(padj),sorted(pd.read_csv(root/'pairwise_results.csv').adjusted_p_value),rtol=1e-6,atol=1e-16)
print('Saved analysis datasets and adjusted p-values verified.')
