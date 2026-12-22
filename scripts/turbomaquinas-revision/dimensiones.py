"""Control dimensional SI sobre las expresiones del banco y los nuevos pasos."""
from solve import *
from fractions import Fraction
zero=(0,0,0,0)
units=dict(Hz=(0,0,-1,0),kg=(1,0,0,0),m=(0,1,0,0),s=(0,0,1,0),K=(0,0,0,1),rad=zero,dimensionless=zero,Pa=(1,-1,-2,0),N=(1,1,-2,0),J=(1,2,-2,0),W=(1,2,-3,0))
def dim(n,d):
 if isinstance(n,ast.Constant):return zero
 if isinstance(n,ast.Name):return zero if n.id=='pi' else d[n.id]
 if isinstance(n,ast.UnaryOp):return dim(n.operand,d)
 if isinstance(n,ast.Call):
  a=dim(n.args[0],d)
  if n.func.id=='sqrt':return tuple(Fraction(t,2) for t in a)
  assert a==zero,(n.func.id,a)
  return zero
 a,b=dim(n.left,d),dim(n.right,d)
 if isinstance(n.op,ast.Pow):
  assert b==zero
  if a==zero:return a
  return tuple(t*Fraction(calc(n.right,{})) for t in a)
 if isinstance(n.op,(ast.Add,ast.Sub)):
  assert a==b,(a,b,ast.dump(n))
  return a
 if isinstance(n.op,ast.Mult):return tuple(q+w for q,w in zip(a,b))
 if isinstance(n.op,ast.Div):return tuple(q-w for q,w in zip(a,b))
 raise ValueError(n)
def ev(s,d):return dim(ast.parse(s,mode='eval').body,d)
def unitdim(s):return ev(s.replace('^','**'),units)
rows=json.loads(Path('books/turbomaquinas/reports/problem-bank-public.json').read_text())['problems']
stats=[]
for row in rows:
 i=row['key']
 d={q[0]:unitdim(q[2]) for q in row['given']}
 for step in row['computed']:
  v=ev(step['symbolic'],d)
  assert v==unitdim(step['unit']),(i,step['symbol'],v,step['unit'])
  d[step['symbol']]=v
  stats.append(dict(caso=i,origen='banco',variable=step['symbol'],dim=list(map(str,v))))
 z={k:unitdim(q[2]) for k,q in zip(letters,row['given'])}
 for k,op in zip(outs,specs[index(i)].split('|')[2].split(';')):
  l,expr,un,desc=op.split('~')
  v=ev(expr,z)
  name=un.replace(r'\,','*').replace(' ','*').replace('{','(').replace('}',')')
  assert v==unitdim(name if name not in ('','%') else 'dimensionless'),(i,l,v,un)
  z[k]=v
  stats.append(dict(caso=i,origen='revision',variable=l,dim=list(map(str,v))))
Path('dimensiones.json').write_text(json.dumps(stats,indent=2))
print('Dimensiones compatibles',len(stats))

