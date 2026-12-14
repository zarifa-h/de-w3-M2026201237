# Classroom generator logic, numeric part of M2026201237
import csv, random, sys
sid = int(sys.argv[1])
rnd = random.Random(sid)
domains = [("kitabxana","oxucu","kitab","götürmə"),("kinoteatr","tamaşaçı","film","bilet"),("fitnes","üzv","məşq","ziyarət"),("onlayn_kurs","tələbə","kurs","qeydiyyat")]
dom,person,item,event = domains[sid % 4]
branches = rnd.sample(["Nərimanov","Yasamal","Xətai","Binəqədi","Nəsimi","Səbail"],3)
def write(name,header,rows):
    with open(f"{dom}_{name}_{sid}.csv","w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)
plan=lambda: rnd.choice(["standart","premium"])
branch=lambda: rnd.choice(branches)
write("people","person_id name branch plan",[(i,f"{person}_{i}",branch(),plan()) for i in range(1,801)])
write("items","item_id title category price",[(i,f"{item}_{i}",rnd.choice("ABCD"),round(rnd.uniform(2,40),2)) for i in range(1,301)])
write("events","event_id person_id item_id branch event_date quantity",[(e,rnd.randint(1,800),rnd.randint(1,300),branch(),f"2026-{rnd.randint(1,11):02d}-{rnd.randint(1,28):02d}",rnd.randint(1,4)) for e in range(1,25001)])
write("changes","person_id new_branch new_plan changed_at",[(rnd.randint(1,800),branch(),plan(),f"2026-{rnd.randint(6,11):02d}-01") for _ in range(40+sid%30)])
print(dom,branches)
