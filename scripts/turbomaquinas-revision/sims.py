from edit import *
s=sim
s=s.replace(r'\chapter{Simulacro B}',r'\chapter{Simulacro B: rodete radial, cascada y balance térmico (Bloques IV y V)}')
titulos=['Escalón compresor repetitivo','Turbina axial con descarga axial','Distribución radial y esfuerzo de tracción','Rodete centrífugo y factor de deslizamiento','Cascada compresora, solidez y difusión','Balance térmico integrado de pared refrigerada']
for j,ti in enumerate(titulos):
 k='AB'[j//3];id='C19-0'+str(j+1)+'-P';enc=''
 if j in (0,3):
  enc=r'\caja{Condiciones editoriales}{Tiempo sugerido de 120 minutos. Puntuación orientativa de '+('4, 4 y 2' if j==0 else '4, 3 y 3')+r' puntos para los tres ejercicios, respectivamente. Indique las hipótesis, las unidades y al menos una comprobación física independiente en cada problema.}'+'\n'
 s=s.replace(r'\section{'+id+'}',enc+r'\section{'+id+' · '+ti+' ('+k+str(j%3+1)+')}')
s=re.sub(r'El volumen reúne seis.*?\n',lambda _:r'La primera serie mantiene los seis simulacros A--F de la colección. La segunda añade seis entrenamientos G--L con otros diecinueve ejercicios. Para practicar sin pistas, la parte I contiene los doce exámenes y la parte II desarrolla sus soluciones en el mismo orden.'+'\n',s)
s=s.replace('Cada simulacro dispone de 120 minutos orientativos y 10 puntos orientativos.',r'Se proponen 120 minutos y 10 puntos por simulacro. Reserve unos diez minutos por punto y veinte para revisar. En los problemas que empleen pérdidas de presión total referidas a la salida, use $Y=(p_{0e}-p_{0s})/(p_{0s}-p_s)$ en el marco de la fila. Así, en un rotor las presiones totales son relativas y la estática es común.')
def ab(mt):
 i=mt[1];k=int(i[4:6])-1
 return r'\textit{'+'AB'[k//3]+str(k%3+1)+' · '+title(i)+' ('+str([4,4,2,4,3,3][k])+' puntos).} '+brief(i)
s=re.sub(r'^\\\((C19-0\d-P) .*$',ab,s,flags=re.M)
s=re.sub(r'(\\begin\{studiumworked\}\{[AB]\d · (C19-0\d-P) · [^\n]+\n).*?(\\end\{studiumworked\})',lambda mt:mt[1]+txt('Modelo físico')+record(mt[2]).split(txt('Modelo físico'))[1]+mt[3],s,flags=re.S)
s=s.replace('e indique si las toberas del estator están ahogadas.', 'e indique si las toberas del estator están ahogadas. Modele cada paso como una tobera convergente cuya sección mínima coincide con la estación 2.')
s=s.replace('Compare la carga específica y el rendimiento práctico de un escalón de reacción $50\\,\\%$ frente a un escalón de acción a igual velocidad periférica.',r'Compare ambos grados de reacción a igual $U$ si se exige descarga axial en los dos diseños. ¿Cumple el escalón calculado esa condición? Discuta qué datos adicionales permitirían comparar sus rendimientos.')
s=re.sub(r'^\\textbf\{c\) Contraste\.\}.*$',lambda _:r'\textbf{c) Contraste.} Con $C_{\theta3}=0$ se obtiene $\psi=2(1-\mathcal R)$. A igual $U$ la acción daría $2U^2$ y la reacción del 50\,\% daría $U^2$. En este ejercicio $C_{\theta3}<0$, por lo que su carga supera la unidad. La comparación anterior corresponde a dos diseños hipotéticos. Para ordenar los rendimientos hacen falta las pérdidas de ambas filas y una misma definición del estado de descarga.',s,flags=re.M)
s=s.replace('e interprete si el escalón presenta riesgo inmediato de desprendimiento en diseño.',r'y contraste los límites de predimensionado $W_2/W_1\geq0{,}72$ y $DF\leq0{,}45$. Justifique el alcance del diagnóstico.')
s=s.replace(r'$\pi_c=p_{02}/p_{01}$.',r'$\pi_c=p_{02}/p_{01}$. Suponga que el estator posterior conserva la presión total, de modo que $p_{03}=p_{02}$.')
s=s.replace('Un escalón de compresor axial gira','Un escalón repetitivo de compresor axial gira')
s=s.replace('Esta incidencia positiva elevada empuja al primer escalón hacia el desprendimiento rotativo y el bombeo (\\emph{surge}).','El aumento de incidencia favorece la separación local. Para diagnosticar bombeo se necesitan el mapa y la respuesta del sistema conectado.')
pre={
'C1':r'Empiece por la cinemática. En acción ideal con $C_x$ constante, la igualdad de módulos relativos exige $W_{\theta3}=-W_{\theta2}$ para que haya giro del flujo. Sustituya $W_\theta=C_\theta-U$ antes de imponer la salida axial.',
'C2':r'La reacción fija la suma $C_{\theta2}+C_{\theta3}=2U(1-\mathcal R)$. El ángulo dado fija el primer sumando. Conserve el signo del segundo al aplicar Euler. La potencia indicada supone transmisión mecánica ideal.',
'C3':r'El punto del mapa fija $\dot m\sqrt{\theta}/\delta$ y $N/\sqrt{\theta}$. Despeje las cantidades físicas antes de calcular. Una presión reducida hace que el caudal físico tienda a bajar aunque el punto corregido permanezca inmóvil.',
'D1':r'Use $\phi$ para la componente axial, $\psi$ para la diferencia tangencial y la reacción para la suma. En el rotor la difusión se mide con $W$. Los límites dados sirven para decidir si conviene revisar la geometría, sin garantizar la ausencia de separación.',
'D2':r'La relación de presiones es global. Integre la ley politrópica en todo el intervalo y reparta después el salto térmico. Redondear el número de etapas hacia abajo obligaría a superar el salto admisible si el cociente no fuese entero.',
'D3':r'Para aislar el efecto del arranque divida $W_{\theta1}$ por $C_x$. Queda $\tan\beta_1=\tan\alpha_1-U/C_x$. Aunque baja el régimen, el cociente $U/C_x$ aumenta. Mantenga el signo de cada ángulo y aplique los valores absolutos únicamente al calcular la variación solicitada.',
'E1':r'Calcule primero los dos remolinos medios. Transporte cada producto $rC_\theta$ por separado y recalcule $U$ a cada radio. Si se mantuviese $U$ fijo al cambiar de sección, el balance de trabajo dejaría de cerrar.',
'E2':r'El producto que se deriva es $rC_\theta=ar^2$. Por tanto la pendiente de $C_x^2$ vale $-4a^2r$. Trabajar con los límites de raíz y de observación evita perder la constante de integración.',
'E3':r'Separe los balances. La raíz soporta la suma de las fuerzas centrífugas de todas las secciones. En la pared, en cambio, un mismo flujo térmico atraviesa tres resistencias en serie. Compruebe al final que las dos temperaturas del metal están entre las de ambos fluidos.',
'F1':r'El ángulo de retroceso está referido al radio. Aquí el deslizamiento corrige solo el término periférico. Distinga la presión total final del compresor de la presión estática en el rodete, que se estima mediante la correlación suministrada.',
'F2':r'''La densidad depende de la misma velocidad que se busca. Con un valor de prueba $v$, obtenga $T(v)=T_{01}-v^2/(2c_p)$ y $p(v)=p_{01}[T(v)/T_{01}]^{3{,}5}$. Busque el cero subsónico de $F(v)=A_1v p(v)/[R_g T(v)]-\dot m$. Si $F<0$, falta caudal y el nuevo extremo inferior es el punto medio ensayado.
\begin{center}\small\begin{tabular}{r|rrrrrr}
$v$ (m/s)&150&180&165&172,5&168,75&166,875\\
$F$ (kg/s)&$-0{,}3175$&$0{,}2545$&$-0{,}0193$&$0{,}1207$&$0{,}0515$&$0{,}0163$
\end{tabular}\end{center}
El intervalo queda en $[165;\,166{,}875]$. Repita la bisección hasta una anchura menor que $0{,}001$ m/s. El caudal lo fija la velocidad axial, mientras que el Mach que ve el álabe usa la velocidad relativa.''',
'F3':r'El compresor procesa aire y la turbina procesa también combustible. Escriba primero $\eta_m\dot m_g w_t=\dot m w_c$. Solo después use el rendimiento isentrópico para convertir trabajo de turbina en salto de presión. La pérdida de cámara afecta a la presión disponible.'
}
s=re.sub(r'(\\begin\{studiumworked\}\{([C-F]\d) · [^\n]+\n)',lambda mt:mt[1]+txt('Planteamiento.')+pre[mt[2]]+'\n\n',s)
s=s.replace('exacto.', 'con el redondeo indicado.').replace('se converge a:', 'se obtiene el siguiente estado.').replace('generando empuje neto en banco estático','si se desprecian las pérdidas entre la turbina y la garganta')
qs=ans=''
for k,t,a in exams:
 if k=='H':t='Compresor axial y geometría del rotor'
 qs+='\n\\chapter{Simulacro '+k+' · '+t+'}\n'+r'\caja{Condiciones editoriales}{120 minutos y 10 puntos. Justifique los modelos elegidos, dibuje los triángulos cuando proceda y compruebe al menos un balance por ejercicio.}'+'\n'
 if k in 'GIK':ans+='\n\\chapter{Soluciones de los simulacros '+k+' y '+chr(ord(k)+1)+'}\n'
 ans+='\n\\section{Simulacro '+k+'}\n'
 assert sum(n for c,n in a)==10
 for c,n in a:
  qs+='\n\\section{'+c.id+' · '+c.title+' ('+str(n)+' puntos)}\n'+high(c,'q')
  marks=re.findall(r'([a-z])\) (\d+)',c.marks)
  assert sum(int(x) for l,x in marks)==10
  ans+='\n\\begin{studiumworked}{'+c.id+' · '+c.title+'}\n'+high(c,'ans')+txt('Puntuación por apartado.')+r' \quad '.join(l+') $'+num(int(x)*n/10)+'$ puntos' for l,x in marks)+'.\n\\end{studiumworked}\n'
s=s.replace(r'\part{Soluciones completas',qs+'\n'+r'\part{Soluciones completas').replace(r'\end{document}',ans+'\n'+r'\end{document}')
assert s.count(r'\begin{studiumworked}')==37 and s.count(r'\chapter{Simulacro ')==12
(P/'simulacros-originales.tex').write_text(normalizar(clean(s)))
