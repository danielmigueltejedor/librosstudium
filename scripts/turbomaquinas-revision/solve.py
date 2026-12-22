from scan import *
import math,ast,operator,json
P=Path('books/turbomaquinas/publication')
letters='abcdefghijklmnopqrst'
outs='uvwxyzABCD'
specs=Path('cases').read_text().strip().splitlines()
def index(i):return (int(i[1:3])-1)*4+int(i[4:6])-1
def parse(x):
 x=x.split(r'\,')[0].replace('{,}','.').strip()
 return float(re.sub(r'\\times\s*10\^\{([-+0-9]+)\}',r'e\1',x))
def num(x,d=10):
 s=f'{x:.{d}g}'
 if 'e' in s:
  a,e=s.split('e');s=a+r'\times 10^{'+str(int(e))+'}'
 return s.replace('.','{,}')
def unit(x):
 if x=='%':return r'\,\%'
 return r'\,\mathrm{'+x.replace(' ',r'\,')+'}' if x else ''
def val(x,t):
 v=num(x)+unit(t)
 if t=='rad':v+=r'\;('+num(math.degrees(x),6)+r'^\circ)'
 if t=='Pa' and abs(x)>1e6:v+=r'\;('+num(x/1e6,6)+r'\,\mathrm{MPa})'
 if t=='J/kg' and abs(x)>=1000:v+=r'\;('+num(x/1000,6)+r'\,\mathrm{kJ/kg})'
 if t=='m' and abs(x)<.1:v+=r'\;('+num(x*1000,6)+r'\,\mathrm{mm})'
 if t=='W' and abs(x)>1000:v+=r'\;('+num(x/1000,6)+r'\,\mathrm{kW})'
 return v
def render(n,ss,vs,isnum=False,prec=0):
 def sub(child,k=0):return render(child,ss,vs,isnum,k)
 if isinstance(n,ast.Name):
  if n.id=='pi':return r'\pi'
  if not isnum:return ss[n.id]
  f=vs[n.id];return '('+num(f)+')' if f<0 or 'e' in f'{f:.7g}' else num(f)
 if isinstance(n,ast.Constant):return num(n.value)
 if isinstance(n,ast.Call):
  f=n.func.id;arg=sub(n.args[0])
  if f=='sqrt':return r'\sqrt{'+arg+'}'
  return '\\'+{'atan':'arctan','log':'ln'}.get(f,f)+r'\left('+arg+r'\right)'
 if isinstance(n,ast.UnaryOp):return '-'+sub(n.operand,3)
 if isinstance(n.op,ast.Div):return r'\frac{'+sub(n.left)+'}{'+sub(n.right)+'}'
 if isinstance(n.op,ast.Pow):return '{'+sub(n.left,4)+'}^{'+sub(n.right)+'}'
 k=2 if isinstance(n.op,ast.Mult) else 1
 op={ast.Add:'+',ast.Sub:'-',ast.Mult:r'\cdot '}[type(n.op)]
 s=sub(n.left,k)+op+sub(n.right,k+int(isinstance(n.op,ast.Sub)))
 return r'\left('+s+r'\right)' if k<prec else s
def calc(n,vs):
 if isinstance(n,ast.Name):return math.pi if n.id=='pi' else vs[n.id]
 if isinstance(n,ast.Constant):return n.value
 if isinstance(n,ast.UnaryOp):return -calc(n.operand,vs)
 if isinstance(n,ast.Call):return getattr(math,n.func.id)(calc(n.args[0],vs))
 return {ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Pow:operator.pow}[type(n.op)](calc(n.left,vs),calc(n.right,vs))
def eq(tex):return '\n'+r'\[\fitmath{'+tex+r'}\]'+'\n'
def txt(k):return '\n\n'+r'\noindent\textbf{'+k+r'}\enspace '
def dd(i):
 ds=items(blocks[i]);ss={};vs={};data=[]
 for key,(thing,meaning) in zip(letters,ds):
  sym,x=thing.split(' = ');ss[key]=sym;vs[key]=parse(x)
  if r'\mathrm{rad}' in x:x=num(math.degrees(vs[key]),7)+r'^\circ\;('+num(vs[key],8)+r'\,\mathrm{rad})'
  data.append(r'\item $'+sym+'='+x+'$ --- '+meaning+'.')
 return ss,vs,data
def evaluate(i):
 start,why,ops,verify=specs[index(i)].split('|')
 ss,vs,data=dd(i)
 parts=[]
 for k,line in zip(outs,ops.split(';')):
  l,expr,un,desc=line.split('~')
  n=ast.parse(expr,mode='eval').body
  f=calc(n,vs)
  assert math.isfinite(f)
  parts.append((l,desc,render(n,ss,vs),render(n,ss,vs,True),f,un))
  vs[k]=f;ss[k]=l
 return start,why,parts,verify,data
bank_by_id={q['key']:q['computed'][-1]['value'] for q in json.loads(Path('books/turbomaquinas/reports/problem-bank-public.json').read_text())['problems']}
def reference(i):
 return bank_by_id[i]
results={}
for i in blocks:
 start,why,parts,verify,data=evaluate(i)
 actual=parts[-1][4]; expected=reference(i)
 results[i]={'nuevo':actual,'anterior':expected,'coincide':math.isclose(actual,expected,rel_tol=0.000002,abs_tol=1e-8)}
 if not results[i]['coincide']: print('REVISAR',i,actual,expected)
if __name__=='__main__':print('Total',len(results),'correctos',sum(q['coincide'] for q in results.values()))
