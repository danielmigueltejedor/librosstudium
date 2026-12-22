from solve import *
bank=json.loads(Path('books/turbomaquinas/reports/problem-bank-public.json').read_text())['problems']
ok=[]
for row in bank:
 v={q[0]:q[1] for q in row['given']}
 for t in row['computed']:
  x=calc(ast.parse(t['symbolic'],mode='eval').body,v)
  v[t['symbol']]=x
  assert math.isclose(x,t['value'],rel_tol=1e-8,abs_tol=1e-9),(row['key'],t['symbol'],x,t['value'])
  ok.append(dict(id=row['key'],ecuacion=t['equation'],calculado=x,referencia=t['value']))
 assert math.isclose(x,results[row['key']]['nuevo'],rel_tol=1e-8)
Path('pasos-verificados.json').write_text(json.dumps(ok,indent=2))
print(len(ok),'evaluaciones del banco reproducidas')

