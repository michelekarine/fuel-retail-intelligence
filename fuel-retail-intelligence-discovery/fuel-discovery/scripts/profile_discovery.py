"""Reproducible discovery of the nine supplied files; not a production pipeline."""
import argparse, json, zipfile, posixpath, hashlib
from pathlib import Path
import xml.etree.ElementTree as ET
import pandas as pd
from openpyxl import load_workbook

MONTHS='Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov Dez'.split()
def read(p):
    for enc in ('utf-8-sig','latin1'):
        try: return pd.read_csv(p,sep=';',encoding=enc,dtype=str)
        except UnicodeDecodeError: pass

def caches(path):
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not (name.startswith('xl/pivotCache/pivotCacheDefinition') and name.endswith('.xml')): continue
            root=ET.fromstring(z.read(name)); fields=list(root.find('{*}cacheFields'))
            rid=next(v for k,v in root.attrib.items() if k.endswith('}id'))
            rel=ET.fromstring(z.read(posixpath.join(posixpath.dirname(name),'_rels',posixpath.basename(name)+'.rels')))
            target=next(x.get('Target') for x in rel if x.get('Id')==rid and x.get('Type').endswith('/pivotCacheRecords'))
            records=ET.fromstring(z.read(posixpath.normpath(posixpath.join(posixpath.dirname(name),target))))
            shared=[list(f.find('{*}sharedItems')) if f.find('{*}sharedItems') is not None else [] for f in fields]
            def decode(x,i):
                if x.tag.endswith('}x'): x=shared[i][int(x.get('v'))]
                return x.get('v')
            rows=[[decode(x,i) for i,x in enumerate(r)] for r in records]
            assert all(len(r)==len(fields) for r in rows)
            assert len(rows)==int(root.get('recordCount'))
            yield name,pd.DataFrame(rows,columns=[f.get('name') for f in fields])

def main(folder):
    paths=sorted(folder.glob('*.csv')); inv={}; tables={}
    for p in paths:
        d=read(p);tables[p.name]=d;inv[p.name]={'rows':len(d),'columns':list(d),'duplicates':int(d.duplicated().sum()),'nulls':d.isna().sum().to_dict()}
    a=json.loads((folder/'postos_sp.json').read_text()); api=pd.DataFrame(a['data']); prod=pd.DataFrame([dict(x,cnpj=r['cnpj']) for r in a['data'] for x in r['produtos']]); reg=next(d for n,d in tables.items() if n.startswith('dados-cadastrais')); prices=pd.concat([d for n,d in tables.items() if n.startswith(('01-','02-'))],ignore_index=True); prices['cnpj']=prices['CNPJ da Revenda'].str.replace(r'\D','',regex=True); prices['date']=pd.to_datetime(prices['Data da Coleta'],dayfirst=True); prices['brand']=prices.Bandeira.replace({'BRANCA':'BANDEIRA BRANCA'}); sp=reg[(reg.UF=='SP')&(reg.MUNICIPIO=='SAO PAULO')]; j=api.merge(sp,left_on='cnpj',right_on='CNPJ',validate='one_to_one'); m=prices.merge(reg,left_on='cnpj',right_on='CNPJ',how='left',validate='many_to_one'); matched=m[m.CNPJ.notna()]; xlsx=next(folder.glob('Vendas*.xlsx')); wb=load_workbook(xlsx); w=wb.active
    result={'inventory':inv,'api':{'pagination':a['searchPageFilter'],'rows':len(api),'columns':list(api),'unique':{c:api[c].nunique() for c in ['cnpj','codigoSIMP','autorizacao']},'empty':{c:int(api[c].astype(str).eq('').sum()) for c in api},'brands':api.distribuidora.value_counts().to_dict(),'products':prod.produto.value_counts().to_dict(),'product_rows':len(prod),'duplicate_products':int(prod.duplicated(['cnpj','produto']).sum()),'zero_tank':int(prod.tancagem.eq(0).sum()),'zero_nozzles':int(prod.qtdeBicos.eq(0).sum()),'cep_lengths':api.cep.str.len().value_counts().to_dict(),'geo_status':api.validacao.value_counts().to_dict()},'registry':{'unique':{c:reg[c].nunique() for c in ['CNPJ','CODIGOISIMP','AUTORIZACAO']},'duplicate_authorization_excess':int(reg.AUTORIZACAO.dropna().duplicated().sum())},'api_registry':{'matched':len(j),'api_only':len(api)-len(j),'csv_only':len(sp)-len(j),'different':{a:int(j[a].ne(j[b]).sum()) for a,b in [('codigoSIMP','CODIGOISIMP'),('distribuidora','BANDEIRA'),('dataVinculacao','DATAVINCULACAO'),('autorizacao','AUTORIZACAO'),('cep','CEP')]}},'prices':{'rows':len(prices),'cnpjs':prices.cnpj.nunique(),'candidate_key_duplicates':int(prices.duplicated(['cnpj','Produto','date']).sum()),'multiple_brands':int(prices.groupby('cnpj').brand.nunique().gt(1).sum()),'same_day_brand_conflicts':int(prices.groupby(['cnpj','date']).brand.nunique().gt(1).sum()),'matched_rows':len(matched),'matched_cnpjs':matched.cnpj.nunique(),'different_brand':int(matched.brand.ne(matched.BANDEIRA).sum()),'link_after_price':int(pd.to_datetime(matched.DATAVINCULACAO,dayfirst=True,errors='coerce').gt(matched.date).sum()),'products':prices.Produto.value_counts().to_dict()},'workbook':{'sheets':wb.sheetnames,'rows':w.max_row,'cols':w.max_column,'formulas':sum(c.data_type=='f' for row in w for c in row),'merged':len(w.merged_cells.ranges),'hidden_rows':sum(bool(x.hidden) for x in w.row_dimensions.values()),'pivots':len(w._pivots),'charts':len(w._charts)},'caches':[]}
    sales=next(d for n,d in tables.items() if n.startswith('vendas-')); result['sales']={'years':[sales.ANO.min(),sales.ANO.max()],'products':sales.PRODUTO.unique().tolist(),'duplicate_key':int(sales.duplicated(['ANO','MÊS','UNIDADE DA FEDERAÇÃO','PRODUTO']).sum()),'2026':int(sales.ANO.eq('2026').sum())}
    for name,d in caches(xlsx):
        result['caches'].append({'name':name,'rows':len(d),'fields':list(d),'years':[d.ANO.min(),d.ANO.max()],'products':d['COMBUSTÍVEL'].unique().tolist(),'missing_month_values':int(d[MONTHS].isna().sum().sum()),'duplicate_dimensions':int(d.duplicated(list(d.columns[:5])).sum())})
        if name.endswith('Definition7.xml'):
            long=d.melt(id_vars=list(d.columns[:5]),value_vars=MONTHS,var_name='MÊS',value_name='volume').dropna(subset=['volume']);long['MÊS']=long['MÊS'].str.upper();long['PRODUTO']=long['COMBUSTÍVEL'].str.replace(r' \(m3\)$','',regex=True);long['UNIDADE DA FEDERAÇÃO']=long.ESTADO; compare=long.merge(sales,on=['ANO','MÊS','UNIDADE DA FEDERAÇÃO','PRODUTO'],how='left',validate='one_to_one'); diff=(pd.to_numeric(compare.volume)-pd.to_numeric(compare.VENDAS.str.replace(',','.'))).abs();result['reconciliation']={'rows':len(compare),'matched':int(diff.notna().sum()),'above_0_001':int(diff.gt(.001).sum()),'max_difference':float(diff.max())}
    result['sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [*paths,xlsx,folder/'postos_sp.json']}
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data_dir',type=Path);args=p.parse_args(); print(json.dumps(main(args.data_dir),ensure_ascii=False,indent=2,default=int))
