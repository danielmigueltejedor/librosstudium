from solve import *
import sys
sys.path.insert(0,'engine')
import extra
cases,exams=extra.get()
assert len(cases)==26
for c in cases:
 if c.id=='F04':
  c.steps[-1]=(c.steps[-1][0],c.steps[-1][1]+extra.diagrams([dict(x=.56*92/.68,y=y,U=92/.68) for y in [0,92]]))
chapter=dict(zip([c.id for c in cases],[1,3,3,2,5,5,4,6,5,8,9,10,9,12,18,11,11,13,14,11,15,16,17,7,9,11]))
def normalizar(s):
 return '\n'.join(line.rstrip(' \t') for line in s.split('\n')).rstrip(' \t\r\n')+'\n'

def clean(s):
 s=s.replace(chr(7)+'lpha',r'\alpha').replace(chr(9)+'heta',r'\theta')
 s=s.replace('etapas reales:', 'etapas reales.').replace('M1):','capítulo 1).').replace('q_s=','q_s=')
 s=s.replace(r'\eta_{t_n}',r'\eta_{tt}').replace(r'\mathrm{Ma}',r'M')
 s=s.replace('En total,','En total,').replace('Para ello:','Para ello,')
 return s
def title(i):return blocks[i].split(r'\cdot\) ')[1].split('. ')[0]
def cap(i):return int(i[1:3])
def tag(i):return i[1:3]+'.'+i[4:6]
def pair(i):return cap(i)<19 and i.endswith('P')
def brief(i,short=False):
 start,why,parts,verify,data=evaluate(i)
 s=start
 if pair(i):
  j=i[:-1]+'R'
  sym=dd(j)[0]['a']
  s+=r' En el ensayo de referencia '+j+' se utilizó $'+items(blocks[j])[0][0]+r'$. Anticipe cómo cambiará $'+parts[-1][0]+r'$ al variar únicamente $'+sym+r'$ y justifique la tendencia.'
 if short:
  s+='\n\n'+r'\noindent\textit{Datos del caso.} '+', '.join('$'+z[0]+'$' for z in items(blocks[i]))+'.'
 return s
def comparison(i):
 if not pair(i):return ''
 j=i[:-1]+'R';a=results[j]['nuevo'];b=results[i]['nuevo']
 outcome='se mantiene' if math.isclose(a,b) else ('aumenta' if b>a else 'disminuye')
 t=evaluate(i)[2][-1]
 return txt('Contraste con '+j+'.')+'El valor de $'+t[0]+'$ '+outcome+'.'+eq(num(a,7)+unit(t[-1])+r'\quad\longrightarrow\quad '+num(b,7)+unit(t[-1]))
def record(i):
 start,why,parts,verify,data=evaluate(i)
 text=txt('Enunciado')+r'\textit{'+i+' · '+title(i)+'.} '+brief(i)
 text+=txt('Datos')+r'\begin{itemize}[nosep,leftmargin=*]'+'\n'+'\n'.join(data)+r'\end{itemize}'
 text+=txt('Incógnitas')+', '.join('$'+a[0]+'$' for a in parts)+'.'
 text+=txt('Modelo físico')+why
 hyp=blocks[i].split(r'\textbf{Hipótesis}')[-1].split(r'\end{itemize}')[0]
 if r'\begin{itemize}' in hyp:
  h=' '.join(t.strip() for t in hyp.split(r'\item ')[1:]);text+=txt('Hipótesis')+h
 text+=txt('Desarrollo paso a paso')+r'\begin{enumerate}[leftmargin=*,itemsep=2pt]'+'\n'
 for k,(l,d,f,n,x,t) in enumerate(parts):
  text+=r'\item \textit{'+d+'.} '+eq(l+'='+f+r'\quad\Longrightarrow\quad '+n+r'\simeq '+val(x,t))
 text+=r'\end{enumerate}'
 l,d,f,n,x,t=parts[-1]
 text+=txt('Resultado')+r'$'+l+r'\simeq '+val(x,t)+'$.'
 if i=='C17-04-P':text+=r' \textbf{Ensayo incompatible.} La temperatura medida queda por debajo de la mínima isentrópica para la presión exigida. El cociente superior a la unidad es un diagnóstico de los datos.'
 if i=='C17-04-R':text+=r' El punto cumple $0<\eta_c<1$.'
 text+=comparison(i)+txt('Interpretación y comprobación')+verify
 err=blocks[i].split(r'\textbf{Errores frecuentes}')[-1].split(r'\end{itemize}')[0]
 if r'\begin{itemize}' in err:
  text+=txt('Errores frecuentes')+' '.join(q.strip() for q in err.split(r'\item ')[1:])
 text+=txt('Para repasar')+'Manual, capítulo '+str(cap(i))+r', apartado \emph{Desarrollos del modelo}, ficha '+tag(i)+'.'
 return clean(text)+'\n'
def high(c,mode='both'):
 s=''
 if mode!='ans':s+=txt('Enunciado')+c.enunciado()
 if mode!='q':
  for k,(t,b) in enumerate(c.steps,1):
   s+=txt('Paso '+str(k)+'. '+t+'.')+b
  s+=txt('Resultado')+c.result+txt('Error frecuente')+c.warning
 return clean(s)+'\n'
def extra_box(c):return '\n'+r'\begin{studiumworked}{'+c.id+' · '+c.title+'}\n'+high(c)+r'\end{studiumworked}'+'\n'
def extras(ch):return ''.join(extra_box(c) for c in cases if chapter[c.id]==ch)
def expand(s):
 pat=r'\\noindent\\textbf\{Enunciado\}\s*\\\((C\d\d-\d\d-[RP]) .*?(?=% studium:end-record )'
 s,n=re.subn(pat,lambda q:record(q[1]),s,flags=re.S)
 assert n==150,n
 return s
def workbook():
 s=expand(p)
 groups=s.split(r'\chapter{')
 assert len(groups)==20
 for j in range(1,20):
  if j==19:continue
  groups[j]+=extras(j)
 return r'\chapter{'.join(groups)
notes=Path('engine/manual.tex').read_text().splitlines()
def lesson(ch):
 spans={1:[(2,13)],2:[(40,68)],3:[(14,29),(69,75)],4:[(80,94)],5:[(95,119)],6:[(30,35)],7:[(124,135),(149,155)],8:[(136,146)],9:[(147,148)],10:[(156,156)],11:[(161,180)],12:[(181,184)],13:[(189,190)],14:[(191,196)],15:[(201,208)],16:[(209,215)],17:[(216,216)],18:[],19:[(221,228)]}
 s='\n\n'.join('\n'.join(notes[a-1:b]) for a,b in spans[ch])
 s=s.replace(r'\subsection{',r'\subsection*{').replace(r'\begin{resultbox}',r'\begin{tcolorbox}[studiumtip,title={Control de coherencia}]').replace(r'\end{resultbox}',r'\end{tcolorbox}').replace(r'\begin{alertbox}',r'\begin{tcolorbox}[studiumtip,title={Cambio de marco}]').replace(r'\end{alertbox}',r'\end{tcolorbox}').replace('(M1)','(capítulo 1)')
 s=s.replace(r'1{,}875^2',r'(1{,}875)^2')
 return '\n'+s+'\n'
def theory(ch):
 ids=[i for i in blocks if cap(i)==ch and (i.endswith('R') or ch==19)]
 s=lesson(ch)+json.loads(Path('teoria.json').read_text())[str(ch)]+'\n'
 s+=r'\begin{tcolorbox}[title={Desarrollos del modelo},studiumdef,breakable]'+'\n'
 for i in ids:
  start,why,parts,verify,data=evaluate(i)
  s+=txt(tag(i)+' · '+title(i)+'.')+r'\phantomsection\label{metodo:'+tag(i)+'}'+why+'\n'
  eqs=[l+'='+f for l,d,f,n,x,t in parts]
  for j in range(0,len(eqs),2):
   e=r',\qquad '.join(eqs[j:j+2])
   if j==0 and i==ids[0] and ch<19:s+=r'\begin{equation}\fitmath{'+e+r'}\label{eq:EC-C'+f'{ch:02d}'+r'}\end{equation}'+'\n'
   else:s+=eq(e)
  s+=r'\emph{Control.} '+verify+'\n'
 s+=r'\end{tcolorbox}'+'\n'
 return s
def manual():
 s=expand(m)
 s=s.replace(r'\chapter{Soluciones de los ejercicios}',Path('mapa.tex').read_text()+'\n\n'+r'\chapter{Soluciones de los ejercicios}')
 s=re.sub(r'ficha (\d\d\.\d\d)\.',lambda mt:'ficha '+mt[1]+r' (pág.~\pageref{metodo:'+mt[1]+'}).',s)
 s=s.replace('Las soluciones se encuentran en el cuaderno separado para permitir un intento sin respuestas.', 'Las soluciones se encuentran en el apéndice y en el cuaderno de problemas.')
 s=s.replace('resolver ambos simulacros sin consultar respuestas.', 'resolver A y B y después practicar con C a L en el volumen de simulacros.')
 s=s.replace('Esta edición conserva un expediente reproducible separado con el inventario de fuentes, las llamadas reales a Studium, los controles de problemas y la auditoría integrada.', 'En la edición unificada de partida se documentaron el inventario de fuentes y la auditoría de Studium. En esta revisión se han evaluado las 367 expresiones del banco público original y se han comparado los 150 resultados finales con los obtenidos mediante los nuevos desarrollos. El archivo de fuentes incluye ambos registros y 273 controles de la ampliación.')
 s=s.replace('El código del framework no se ha modificado.', 'La información que sigue corresponde al proceso de producción de la edición base de Studium.')
 s=s.replace('Los cambios editoriales de esta publicación se aplican mediante un programa externo sobre el LaTeX generado y se documentan en el informe editorial.', 'En la presente revisión se conservan la plantilla compartida y la configuración editorial. Las comprobaciones de la edición base no se extienden automáticamente a los ejercicios añadidos.')
 s=s.replace('Se han añadido evaluaciones con unidades, comprobaciones de dominio, identidades simbólicas y residuos seleccionados de conservación.', 'La edición de partida documenta verificaciones de unidades, dominio, identidades simbólicas y residuos seleccionados de conservación.')
 s=s.replace('La auditoría del framework conserva advertencias de fundamentación formal y exige revisión.', 'Las ecuaciones y correlaciones requieren todavía revisión académica.')
 s=s.replace('Los identificadores locales de los problemas', 'Los casos adicionales se identifican con una letra y dos cifras. La tabla del capítulo 19 permite localizarlos por método y relacionarlos con los simulacros. Los identificadores locales de los problemas')
 s,n=re.subn(r'^\\\((C\d\d-\d\d-P) .*$',lambda q:r'\textit{'+q[1]+' · '+title(q[1])+'.} '+brief(q[1],True),s,flags=re.M)
 assert n==78,n
 chunks=s.split(r'\chapter{')
 for j in range(1,20):
  if j<19:
   chunks[j],n=re.subn(r'\\begin\{tcolorbox\}\[title=\{Desarrollos del modelo\}.*?\\end\{tcolorbox\}',lambda _:theory(j),chunks[j],count=1,flags=re.S)
   assert n==1
  marker=r'\begin{tcolorbox}[title={Ejercicios propuestos}'
  assert marker in chunks[j]
  chunks[j]=chunks[j].replace(marker,(extras(j) if j<19 else theory(j))+marker)
 s=r'\chapter{'.join(chunks)
 s=s.replace('Hay 72 casos resueltos','El banco original contiene 72 casos resueltos').replace('incluye las 150 soluciones','incluye las 150 soluciones originales revisadas y 26 casos adicionales integrados por tema').replace('Los apuntes y los dos documentos de Wuolah','Los apuntes y los documentos de Wuolah')
 s=s.replace('Los pasos numéricos han sido reproducidos por Studium.', 'Para esta revisión se han recalculado los 150 resultados del banco original y contrastado con su registro numérico. Los casos adicionales incluyen controles de identidades y dominio.')
 s=s.replace('Se han reproducido los pasos de los 150 problemas.', 'Las comprobaciones de la edición de partida se describen a continuación. La revisión ha contrastado de nuevo el valor final de cada uno de los 150 problemas originales.')
 s=s.replace('seis simulacros completos','simulacros completos')
 return s
if __name__=='__main__':
 assert all(t['coincide'] for t in results.values())
 bank=json.loads(Path('books/turbomaquinas/reports/problem-bank-public.json').read_text())['problems']
 assert len(bank)==len(results)==150
 for row in bank:
  i=row['key']; ss,vs,_=dd(i)
  assert len(vs)==len(row['given']) and all(math.isclose(float(t[1]),a,rel_tol=1e-8) for t,a in zip(row['given'],vs.values())),i
  final=row['computed'][-1]['value'];assert math.isclose(results[i]['nuevo'],final,rel_tol=1e-8),i
  results[i]['banco_v5']=final
 Path('contraste.json').write_text(json.dumps(results,indent=2))
 Path('controles-ampliacion.json').write_text(json.dumps(extra.checks,ensure_ascii=False,indent=2))
 (P/'problemas-resueltos.tex').write_text(normalizar(workbook()))
 (P/'turbomaquinas-ule-2026.tex').write_text(normalizar(manual()))
 print('Comprobados',len(results),'problemas y',len(extra.checks),'controles adicionales')
