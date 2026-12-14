from load import load, create_engine, text, Path
from statistics import median
from time import perf_counter
import subprocess, datetime

def table(result, limit=5):
    headers=list(result.keys())
    rows=result.fetchall()
    return '\n'.join([' | '.join(headers),' | '.join(['---']*len(headers))] +
        [' | '.join('—' if v is None else str(v) for v in r) for r in rows[:limit]] +
        ['',f'Cəmi {len(rows)} sətir.'])

def demo():
    # Isolated, disposable toy table, fixed input only.
    with create_engine('duckdb://').begin() as db:
        db.execute(text("CREATE TEMP TABLE toy AS SELECT * FROM (VALUES ('Yasamal'),('Nəsimi')) t(branch)"))
        def unsafe(value):
            return db.scalar(text("SELECT count(*) FROM toy WHERE branch='"+value+"'"))
        def safe(value):
            return db.scalar(text("SELECT count(*) FROM toy WHERE branch=:v"),dict(v=value))
        sample="X' OR '1'='1"
        assert safe('Yasamal')==1
        return f"Eyni `{sample}` girişi ilə birləşdirmə {unsafe(sample)}, parametrli sorğu {safe(sample)} sətir qaytardı. Parametr bütün girişi filial adı kimi müqayisə edir."

out=['''# Kinoteatr · M2026201237

Tamaşaçı bir əməliyyatda eyni filmə bir və ya bir neçə bilet alır. Satış filialı hadisədə qeyd olunur. Gəlir bilet sayı ilə filmin vahid qiymətinin hasilidir. Tamaşaçının üzvlük filialı və planı zamanla dəyişə bilər.

**Dənəvərlik** — fact_ticket cədvəlində bir sətir bir event_id üzrə satış əməliyyatıdır.

## Cədvəllərin ölçüsü
''']
with create_engine('duckdb://').begin() as c:
    load(c)
    for t in ['people','items','events','changes','dim_date','dim_person','dim_item','dim_branch','fact_ticket']:
        out.append(f"- {t} — {c.scalar(text('SELECT count(*) FROM '+t))}")
    times={}
    for name,title in zip(['history','a','b','c','d','e'],[
        'Ən çox dəyişiklik qeydi olan tamaşaçıların versiyaları','Satış filialı üzrə aylıq əməliyyatlar və gəlir',
        'Aylıq gəlir üzrə ilk üç yer','Satış filialında aylıq gəlir artımı (%)',
        'Satılmamış filmlər','Üzvlük filialına görə gəlir fərqi (SCD 1 − SCD 2)']):
        path=Path('queries',name+'.sql')
        sql=path.read_text(encoding='utf8')
        out.append(f'\n## [{title}]({path.as_posix()})\n')
        out.append(table(c.execute(text(sql)),100 if name=='history' else 5))
        if name=='history': continue
        samples=[]
        for _ in range(9):
            start=perf_counter()
            c.execute(text(sql)).fetchall()
            samples.append((perf_counter()-start)*1000)
        times[name]=median(samples)
    slow=max(times,key=times.get)
    col=dict(a='event_date',b='item_id',c='event_date',d='item_id',e='person_sk')[slow]
    sql=Path('queries',slow+'.sql').read_text(encoding='utf8')
    index=f'CREATE INDEX ix_fact ON fact_ticket({col});'
    explain='EXPLAIN ANALYZE '+sql
    Path('queries/f.sql').write_text(explain+'\n'+index+'\n'+explain,encoding='utf8')
    out.extend(['\nİlk ayın müqayisə bazası yoxdur. Bütün filmlər satılıb. Üzvlük filialı dəyişəndə SCD 1 əvvəlki satışları da yeni filiala keçirir. SCD 2 həmin dövrün portfelini, SCD 1 isə bugünkü müştəri qruplarını göstərir. Ümumi gəlir dəyişmir.',
        '## [İndeks sınağı](queries/f.sql)',
        '9 icranın medianı (ms) — '+', '.join(f'{k} = {v:.3f}' for k,v in times.items()),
        f'Ən yavaş sorğu **{slow}** oldu. Bütün satışlar oxunduğundan {col} indeksi seçici filtr kimi istifadə edilmir. Tək ölçmədə vaxt fərqi sürətlənməni sübut etmir.'])
    for stage in ['Əvvəl','Sonra']:
        if stage=='Sonra': c.execute(text(index))
        out.append('### '+stage+'\n\n~~~text\n'+c.execute(text(explain)).one()[1]+'\n~~~')
out.extend(['## Lokal təhlükəsizlik sınağı',demo(),'## Alətlər','range ilə satış olmayan günləri də təqvimə daxil etdim. QUALIFY sıralama nəticəsini əlavə alt sorğu olmadan süzməyə imkan verdi.'])
Path('REPORT.md').write_text('\n\n'.join(out),encoding='utf8')
print(subprocess.check_output(['whoami']).decode().strip(),datetime.date.today(),'M2026201237')
print(*out[1:10],times,demo(),sep='\n')
