"""Ejercicios originales TAE. Python 3, biblioteca estándar, sin archivos privados."""
from math import *
from pathlib import Path
import json,re
g=9.80665; R=287.05287
def isa(h):
 t=288.15-.0065*h;p=101325*(t/288.15)**(g/(R*.0065));return t,p,p/R/t,sqrt(1.4*R*t)
def ck(x,y):
 assert isclose(x,y,rel_tol=2e-8,abs_tol=1e-8),(x,y)
def fmt(x):
 if isinstance(x,str):return x
 a=format(x,".6g").split("e");return a[0].replace(".","{,}")+(r"\cdot10^{"+str(int(a[1]))+"}" if len(a)>1 else "")
def pack(d,title,q,sol):
 def sub(s):
  return re.sub(r'@(\w+)',lambda m:fmt(d[m[1]]),s)
 return title,sub(q),sub(sol)
def integrated(m=64200,H=7600,M=.71,Re=4100000,ht=650,v=18,mu=1.72e-5,e=.84,k=.031,lam=.62,a0=5.8,cd=.022,inc=1,loss=.16,M3=.58,fail=.75):
 tt,pt,rt,_=isa(ht);cr=Re*mu/rt/v;ar=1/(pi*e*k);cm=cr*(1+lam)/2;b=ar*cm;S=b*cm
 t,p,r,a=isa(H);W=m*g;V=M*a;q=.7*p*M*M;cl=W/q/S;D=q*S*(cd+k*cl**2);aw=a0/(1+k*a0)
 cl2=cl+aw*radians(inc);V2=sqrt(2*W/r/S/cl2);D2=W*(cd/cl2+k*cl2);M2=V2/a
 Q=.7*p*M3*M3*S;T3=(1-loss)*D2;rad=(T3-cd*Q)*Q/k
 assert rad>0
 W3=sqrt(rad);m3=W3/g;dm=m-m3;dW=W-W3;cl3=W3/Q;T4=(1-fail)*T3;E=.5/sqrt(k*cd);Dmin=W3/E;reach=H*E/1000
 ck(q,.5*r*V**2);ck(S,b*b/ar);ck(W,.5*r*V2**2*S*cl2);ck(T3,Q*(cd+k*cl3**2));ck(Dmin,2*W3*sqrt(k*cd))
 assert T4<Dmin and dm>0 and max(cl,cl2,cl3,sqrt(cd/k))<1.6
 pc=loss*100;pc4=fail*100;mm=mu*1e5;ReM=Re/1e6;pa=p/1000;force=D/1000;force2=D2/1000;f3=T3/1000;f4=T4/1000;fmin=Dmin/1000;dw=dW/1000
 return pack(locals(),'Del túnel al desvío de ruta',r'''Una maqueta reproduce a escala natural la cuerda de raíz de un ala trapezoidal. En aire ISA a $@ht$ m se mide $Re=@ReM\cdot10^6$ a $@v$ m/s, con $\mu=@mm\cdot10^{-5}$ Pa s. El avión pesa lo correspondiente a $@m$ kg y tiene $\lambda=c_t/c_r=@lam$. En este modelo, $C_D=@cd+@k C_L^2$ y toda la parte cuadrática es inducida, con $e_i=e_O=@e$. Los perfiles son simétricos, $a_0=@a0$ rad$^{-1}$. Suponga pendiente lineal, $C_{L,\max}=1{,}6$ y polar invariantes en el intervalo del ejercicio.
\begin{enumerate}[label=\alph*)]
\item Reconstruya $S$ sin conocer la envergadura. Halle el empuje total en crucero horizontal ISA a $@H$ m y $M=@M$.
\item El piloto aumenta la incidencia $@inc^\circ$. Conserve masa y altura. Determine el nuevo Mach y el empuje para otro equilibrio.
\item Queda disponible un $@pc\,\%$ menos de empuje que en b). Para volar a $M=@M3$ con ese empuje, ¿qué masa habría que retirar idealmente? Exprese también la variación de peso.
\item Con la masa de c), se pierde otro $@pc4\,\%$ del empuje de c). Compruebe si existe crucero a alguna velocidad. Si no existe, evalúe el planeo con motores parados a pistas situadas a 95, 160 y 220 km, a nivel del mar, sin viento ni reserva de altura.
\end{enumerate}''',r'''Reconstruir la geometría antes de entrar en crucero.|El Reynolds usa la densidad del ensayo. La cuerda del ensayo coincide aquí con la raíz por hipótesis. Con $T_t=@tt$ K y $\rho_t=@rt$ kg/m$^3$,
\[
 c_r=\frac{Re\,\mu}{\rho_t V_t}=\frac{@ReM\cdot10^6\cdot @mm\cdot10^{-5}}{@rt\cdot @v}=@cr\ \mathrm m,\qquad
 AR=\frac{1}{\pi e_i K}=@ar .
\]
La media geométrica es $c_g=c_r(1+\lambda)/2=@cm$ m. De $S=bc_g$ y $AR=b^2/S$ salen $b=AR\,c_g=@b$ m y $S=AR\,c_g^2=@S$ m$^2$. Sin la identificación de la cuerda o sin la hipótesis sobre $K$, la reconstrucción sería indeterminada.
#Cerrar las dos fuerzas del primer crucero.|A $@H$ m, $T=@t$ K, $p=@pa$ kPa y $a=@a$ m/s. Luego $V=Ma=@V$ m/s. Como $a^2=\gamma p/\rho$, resulta
\[
 q=0{,}7pM^2=@q\ \mathrm{Pa},\quad C_{L1}=\frac{@m\,g_0}{@q\cdot @S}=@cl.
\]
El equilibrio horizontal exige
\[
 F_1=qS(C_{D0}+KC_{L1}^2)=@force\ \mathrm{kN}.
\]
#Cambiar el ángulo sin violar el equilibrio.|La pendiente del ala es $a_w=a_0/(1+a_0K)=@aw$ rad$^{-1}$ bajo las hipótesis dadas. El incremento se introduce en radianes. A igual peso, aumentar $C_L$ reduce $q$.
\[
 C_{L2}=@cl+@aw\,\frac{@inc\pi}{180}=@cl2,\quad
 V_2=V_1\sqrt{C_{L1}/C_{L2}}=@V2\ \mathrm{m/s},\quad M_2=@M2 .
\]
Ahora $F_2=W(C_{D0}/C_{L2}+KC_{L2})=@force2$ kN. Conservar también el Mach habría producido $L>W$.
#Despejar el peso en la condición impuesta.|Con $Q=q_3S=0{,}7p M_3^2 S=@Q$ N y $F_3=(1-@loss)F_2=@f3$ kN, la ecuación de crucero es $F_3=C_{D0}Q+KW_3^2/Q$. Descuente primero la resistencia parásita. Si supera al empuje, ni siquiera descargar toda la masa resolvería el balance.
\[
 W_3=\sqrt{\frac{(F_3-C_{D0}Q)Q}{K}}=@W3\ \mathrm N,\quad
 m_3=W_3/g_0=@m3\ \mathrm{kg},\qquad C_{L3}=@cl3.
\]
Se retiran $@dm$ kg, equivalentes a $@dw$ kN. Los empujes se sustituyen en N. La reserva de combustible real queda fuera del modelo.
#Comprobar si existe alguna velocidad y evaluar el planeo.|Tras la segunda pérdida, $F_4=(1-@fail)F_3=@f4$ kN. Al minimizar $C_{D0}Q+KW_3^2/Q$ resulta $D_{\min}=2W_3\sqrt{KC_{D0}}=@fmin$ kN. Como $F_4<D_{\min}$, no hay velocidad de equilibrio horizontal. Con empuje nulo y $E_{\max}=1/(2\sqrt{KC_{D0}})=@E$, el alcance horizontal ideal es $@H\,E_{\max}/1000=@reach$ km. @verdict
#Verificación física.|Recomponga $Q(C_{D0}+KC_{L3}^2)$ y compare con $F_3$. El planeo se evalúa expresamente con motores parados. Con empuje residual el balance tangencial sería distinto.'''.replace('@verdict','Queda dentro del alcance ideal solo la pista de 95 km.' if 95<reach<160 else 'Compare cada distancia con este límite.'))


def profile(h=780,M=.19,c=1.35,deg=6):
 t,p,r,a=isa(h);V=M*a;re=r*V*c/1.76e-5;cl=5.7*radians(deg);q=.5*r*V**2;L=q*c*cl;D=q*c*.009;ck(q,.7*p*M*M)
 return pack(locals(),'Qué mide la balanza del túnel',r'''Una sección simétrica de cuerda $@c$ m trabaja a $@h$ m ISA, Mach $@M$ y $@deg^\circ$. El ajuste bidimensional da $a_0=5{,}7$ rad$^{-1}$ y $c_d=0{,}009$. Con $\mu=1{,}76\cdot10^{-5}$ Pa s, calcule Reynolds y ambas fuerzas por metro de envergadura. ¿Bastan para deducir la resistencia de un avión?''',r'''Reconstruir el estado local.|Con $T=@t$ K, $\rho=@r$ kg/m$^3$ y $a=@a$ m/s, $V=Ma=@V$ m/s. La inercia se compara con la viscosidad a escala de la cuerda, $Re=\rho Vc/\mu=@re$.
#Proyectar la carga.|La simetría fija $\alpha_0=0$ en el modelo lineal. Por tanto $c_l=5{,}7(@deg\pi/180)=@cl$. Con $q=0{,}7pM^2=@q$ Pa, $L'=qc c_l=@L$ N/m y $D'=qc c_d=@D$ N/m.
#Control.|El área de referencia por metro es $c$ y no la superficie del avión. Falta, entre otras contribuciones, la resistencia inducida del ala finita.''')
def cone(H=1800,dt=3.6,T=277):
 a=sqrt(1.4*R*T);u=dt*a/H;assert u<1;M=1/sqrt(1-u*u);V=M*a;ang=degrees(asin(1/M));ck(V*dt*tan(radians(ang)),H)
 return pack(locals(),'Retraso del estampido y cono de Mach',r'''Un observador mide $@dt$ s desde que el avión pasa por su vertical hasta que le alcanza la onda. Se supone vuelo recto horizontal uniforme a $@H$ m sobre el observador, aire inmóvil a $@T$ K y un cono de Mach ideal. Determine la velocidad, el Mach y el semiángulo. ¿Admite cualquier retraso este modelo?''',r'''Localizar el vértice.|Al oír el estampido el avión ya ha avanzado $V\Delta t$. El cono que toca al observador cumple $\tan\mu=H/(V\Delta t)$. El sonido no ha recorrido simplemente la vertical desde el instante del paso.
#Eliminar el ángulo.|Como $\sin\mu=1/M$, $\tan\mu=1/\sqrt{M^2-1}$. Sustituya $V=Ma$ y eleve al cuadrado. Con $a=\sqrt{\gamma RT}=@a$ m/s,
\[a\Delta t/H=@u,\qquad M=[1-(a\Delta t/H)^2]^{-1/2}=@M.\]
#Volver a la geometría.|$V=@V$ m/s y $\mu=\arcsin(1/M)=@ang^\circ$. La altura reconstruida es $V\Delta t\tan\mu=@H$ m. Si $a\Delta t/H\geq1$ no hay Mach finito compatible.''')
def balloon(H=7300,m=215):
 t,p,r,a=isa(H);rh=p/(2077.1*t);vol=m/(r-rh);mg=rh*vol;ck(vol*r,mg+m)
 return pack(locals(),'Volumen de un aerostato flexible',r'''Una radiosonda, su carga y la envolvente suman $@m$ kg sin helio. Se desea flotación neutra a $@H$ m ISA. El helio, con $R_{He}=2077{,}1$ J/(kg K), está a la presión y temperatura exteriores. Calcule volumen y masa del gas. ¿Qué cambia en una envolvente de volumen limitado?''',r'''Dibujar las fuerzas.|El empuje de Arquímedes compensa el peso del equipo y del helio. Dividir por $g$ deja $\rho_a V=m+\rho_{He}V$.
#Usar el mismo ambiente para los dos gases.|A $T=@t$ K y $p=@p$ Pa se obtiene $\rho_a=@r$ y $\rho_{He}=p/(R_{He}T)=@rh$ kg/m$^3$. Cada metro cúbico soporta la diferencia de densidades en kg.
#Despejar y comprobar.|$V=@m/(@r-@rh)=@vol$ m$^3$ y $m_{He}=\rho_{He}V=@mg$ kg. Si la envolvente no admite ese volumen, no hay equilibrio con esos datos. Una sobrepresión cambiaría además la densidad del gas.''')
def pressure(V=42,cp=-.58):
 rho=1.19;p=98200;q=.5*rho*V**2;ps=p+cp*q;v=V*sqrt(1-cp);pt=p+q;ck(ps+rho*v*v/2,pt)
 return pack(locals(),'Toma de pared y sonda de remanso',r'''En un túnel de baja velocidad la corriente uniforme tiene $V_\infty=@V$ m/s, $p_\infty=98200$ Pa y $\rho=1{,}19$ kg/m$^3$. Una toma del extradós indica $C_p=@cp$. Estime la presión local, la velocidad exterior a la capa límite y la lectura de un Pitot ideal en la corriente libre. Justifique la diferencia entre pared y exterior.''',r'''Fijar la referencia.|$q_\infty=\rho V_\infty^2/2=@q$ Pa. De la definición de $C_p$ se obtiene $p_s=98200+(@cp)@q=@ps$ Pa. El signo negativo indica succión relativa.
#Aplicar Bernoulli por fuera de la capa límite.|Sin pérdidas apreciables ni desnivel, $p_s+\rho V_e^2/2=p_\infty+q_\infty$. Así $V_e=V_\infty\sqrt{1-C_p}=@v$ m/s.
#Control.|$p_t=98200+@q=@pt$ Pa coincide con $p_s+\rho V_e^2/2$. En la pared fija el aire viscoso cumple adherencia. La presión casi uniforme a través de una capa delgada permite inferir la velocidad de su borde.''')
def polar(W=43500,S=27,r1=1.11,r2=.79,V1=66,V2=103):
 Q1=.5*r1*V1**2*S;Q2=.5*r2*V2**2*S;x1=W/Q1;x2=W/Q2
 f1=round(Q1*(.025+.053*x1*x1));f2=round(Q2*(.025+.053*x2*x2));y1=f1/Q1;y2=f2/Q2;k=(y2-y1)/(x2*x2-x1*x1);cd=y1-k*x1*x1;opt=sqrt(cd/k);em=1/(2*sqrt(cd*k));ck(Q2*(cd+k*x2*x2),f2)
 return pack(locals(),'Reconstrucción de la polar con dos vuelos',r'''En dos tramos nivelados, un avión con $W=@W$ N y $S=@S$ m$^2$ registra las ternas $(\rho,V,F)$ en SI $(@r1,\,@V1,\,@f1)$ y $(@r2,\,@V2,\,@f2)$. No cambia la configuración. Ajuste $C_D=C_{D0}+KC_L^2$ y calcule la máxima fineza. Explique cuándo fallaría el ajuste.''',r'''Eliminar el efecto de la escala.|Forme $Q=\rho V^2S/2$. Los valores son $@Q1$ y $@Q2$ N. Como $L=W$ y $D=F$, los pares $(C_L,C_D)$ son $(@x1,\,@y1)$ y $(@x2,\,@y2)$.
#Ajustar una recta en el plano correcto.|La abscisa es $C_L^2$. Restando ecuaciones desaparece la ordenada.
\[ K=\frac{@y2-@y1}{@x2^2-@x1^2}=@k,\qquad C_{D0}=C_{D1}-K C_{L1}^2=@cd.\]
#Buscar el óptimo.|Minimice $D/L=C_{D0}/C_L+KC_L$. Se igualan los dos términos para $C_L=@opt$, con $E_{\max}=1/(2\sqrt{KC_{D0}})=@em$. Si $Q_1=Q_2$, las dos filas del sistema coinciden. Dos alturas distintas no garantizan dos puntos independientes.''')
def residual(w=51000,S=26,r=.91,T=5900,limit=1.42):
 A=.5*r*S*.025;B=.049*w*w/(.5*r*S);delta=T*T-4*A*B
 lo=sqrt(2*B/(T+sqrt(delta)));hi=sqrt((T+sqrt(delta))/(2*A));stall=sqrt(2*w/r/S/limit);mn=2*sqrt(A*B)
 for v in [lo,hi]:ck(T,A*v*v+B/v**2)
 assert lo<stall<hi
 return pack(locals(),'Dos velocidades matemáticas, una admisible',r'''Para $W=@w$ N, $S=@S$ m$^2$, $\rho=@r$ kg/m$^3$, $C_D=0{,}025+0{,}049C_L^2$ y $C_{L,\max}=@limit$, el empuje disponible a mando fijo vale $@T$ N. Determine los equilibrios horizontales y compruebe la pérdida. Repita el diagnóstico para la mitad de empuje.''',r'''Reducir el problema a una cuadrática.|Sustituya $C_L=W/(qS)$ en $D=qSC_D$. Así $D=AV^2+B/V^2$, con $A=\rho SC_{D0}/2=@A$ y $B=2KW^2/(\rho S)=@B$ en SI. Para $x=V^2$ resuelva $Ax^2-Fx+B=0$.
#Interpretar el discriminante.|$D_{\min}=2\sqrt{AB}=@mn$ N. Para el empuje inicial se obtienen $V_-=@lo$ y $V_+=@hi$ m/s. Ambas raíces satisfacen el balance de empuje.
#Imponer sustentación máxima.|$V_s=\sqrt{2W/(\rho SC_{L,\max})}=@stall$ m/s. Descarte la lenta. Con medio empuje ni siquiera se alcanza $D_{\min}$, por lo que la cuadrática no tiene raíces reales.''')
def turn(V=72,bank=48,Vs=52):
 ph=radians(bank);n=1/cos(ph);rad=V*V/(g*tan(ph));v=Vs*sqrt(n);lim=degrees(acos((Vs/V)**2));ck(V*V/rad,g*tan(ph))
 return pack(locals(),'Viraje horizontal y margen de velocidad',r'''Un avión con velocidad de pérdida en vuelo horizontal de $@Vs$ m/s gira a $@V$ m/s con $@bank^\circ$ de alabeo. Suponga giro coordinado, nivelado y a densidad constante. Calcule radio, factor de carga y velocidad de pérdida en viraje. ¿Qué alabeo agota el margen aerodinámico?''',r'''Separar las proyecciones.|$L\cos\phi=W$ y $L\sin\phi=mV^2/r$. Al dividir, $n=1/\cos\phi=@n$ y $r=V^2/(g_0\tan\phi)=@rad$ m.
#Relacionar carga y pérdida.|Si $C_{L,\max}$ no varía, exigir $n$ veces la fuerza multiplica la velocidad mínima por $\sqrt n$. Sale $V_{s,\phi}=@v$ m/s.
#Invertir el límite.|Al imponer $V_{s,\phi}=V$, $\phi_{\max}=\arccos[(V_s/V)^2]=@lim^\circ$. Es un límite del modelo de sustentación. Habría que comprobar empuje y resistencia estructural por separado.''')


def disk(V=66,D=2.3,P=264,r=1.03):
 A=pi*D**2/4;lo=0;hi=100
 def f(x):return 2*r*A*x*(V+x)**2/1000
 for _ in range(70):
  vi=(lo+hi)/2
  if f(vi)<P:lo=vi
  else:hi=vi
 T=P*1000/(V+vi);md=r*A*(V+vi);eta=V/(V+vi);wake=V+2*vi;p5=f(5);p10=f(10);ck(T,2*vi*md);assert p5<P<p10
 return pack(locals(),'Hélice con potencia conocida',r'''Una hélice de diámetro $@D$ m recibe $@P$ kW en vuelo axial a $@V$ m/s. La densidad es $@r$ kg/m$^3$. Con disco ideal uniforme, calcule velocidad inducida, gasto másico, empuje, velocidad de estela y rendimiento. Indique cómo resolvería la ecuación sin una tecla de raíces cúbicas.''',r'''Elegir la velocidad correcta.|$A=\pi D^2/4=@A$ m$^2$. Cruza el disco $\dot m=\rho A(V+v_i)$ y el salto hasta la estela es $2v_i$. Con $F=2\dot m v_i$, la potencia entregada al aire es $P=F(V+v_i)$.
#Encerrar la raíz.|Evalúe $2\rho A v_i(V+v_i)^2/1000$ en kW. A 5 m/s da $@p5$ y a 10 m/s da $@p10$. Es creciente para $v_i>0$. Pruebe el punto medio y sustituya el extremo cuya potencia esté del mismo lado que el ensayo. Repita hasta obtener $v_i=@vi$ m/s.
#Comprobar el balance.|$\dot m=@md$ kg/s, $F=1000\cdot @P/(@V+@vi)=@T$ N y $V_w=@wake$ m/s. Se recupera el mismo empuje con $\dot m(V_w-V)$. La fracción útil es $\eta_p=V/(V+v_i)=@eta$.''')
def tip(D=2.15,V=47,vi=4,beta=17,alpha=3):
 phi=beta-alpha;u=(V+vi)/tan(radians(phi));rpm=60*u/(pi*D);rel=hypot(u,V+vi);M=rel/340;ck(degrees(atan2(V+vi,u)),phi)
 return pack(locals(),'Paso de pala y régimen de giro',r'''La sección de punta de una hélice de $@D$ m forma $@beta^\circ$ con el plano de giro. A $@V$ m/s la velocidad inducida axial es $@vi$ m/s. Busque las rpm para una incidencia de $@alpha^\circ$ sin remolino. Evalúe el Mach relativo de punta si $a=340$ m/s.''',r'''Fijar el ángulo.|El flujo relativo forma $\phi=\beta-\alpha=@phi^\circ$ con el plano de giro. Su cateto axial es $V+v_i$ y el tangencial $\Omega D/2$.
#Despejar el régimen.|$U=(@V+@vi)/\tan(@phi^\circ)=@u$ m/s. Cada vuelta recorre $\pi D$, de modo que $N=60U/(\pi D)=@rpm$ rpm.
#Control.|$W=\sqrt{U^2+(V+v_i)^2}=@rel$ m/s y $M_{rel}=@M$. Usar solo la velocidad de vuelo ocultaría el efecto de la rotación.''')
def size(m=820,E=12,V=58,r=1.08,md=190):
 F=m*g/E;vi=F/(2*md);A=md/r/(V+vi);D=sqrt(4*A/pi);P=F*(V+vi)/1000;eng=P/.94;eff=F*V/1000/eng;ck(r*pi*D**2/4*(V+vi),md)
 return pack(locals(),'Dimensionado inverso de una hélice',r'''Un avión de $@m$ kg vuela nivelado a $@V$ m/s con fineza $@E$. El disco acelera $@md$ kg/s de aire de densidad $@r$ kg/m$^3$. Si la transmisión rinde el 94\,\%, calcule diámetro ideal, potencia exigida al motor y fracción de ella que compensa la resistencia.''',r'''Empezar por el avión.|$F=D_{aero}=mg_0/E=@F$ N. Como el salto de velocidad de la estela es $F/\dot m$, en el disco se induce la mitad, $v_i=@vi$ m/s.
#Pasar del gasto al diámetro.|$A=\dot m/[\rho(V+v_i)]=@A$ m$^2$ y $d=\sqrt{4A/\pi}=@D$ m.
#Recorrer la cadena de potencia hacia el motor.|El disco exige $F(V+v_i)=@P$ kW. El motor entrega $@P/0{,}94=@eng$ kW. La eficiencia conjunta es $FV/P_m=@eff$, inferior a la de la transmisión.''')
def hover(m=4300,n=2,D=8,r=1.18,f=.76,et=.93):
 F=m*g/n;A=pi*D*D/4;vi=sqrt(F/(2*r*A));md=r*A*vi;wake=2*vi;P=n*F*vi/1000;Pm=P/(f*et);ck(n*md*wake,m*g)
 return pack(locals(),'Potencia de sustentación con discos separados',r'''Una aeronave de $@m$ kg se mantiene inmóvil mediante $@n$ rotores iguales, de diámetro $@D$ m, sin solape ni interferencia. Con $\rho=@r$ kg/m$^3$, figura de mérito $@f$ y rendimiento de transmisión $@et$, halle gasto y velocidad de estela de cada rotor y potencia total de motor.''',r'''Repartir el peso.|Cada disco soporta $F=mg_0/@n=@F$ N y tiene $A=\pi D^2/4=@A$ m$^2$. En estacionario no hay avance, pero sí caudal.
#Cerrar cantidad de movimiento.|$F=2\rho A v_i^2$ da $v_i=@vi$ m/s. Pasan $\rho A v_i=@md$ kg/s por disco y la estela lejana lleva $2v_i=@wake$ m/s respecto al rotor.
#Deshacer las pérdidas.|La potencia ideal conjunta es $@n Fv_i=@P$ kW. La figura de mérito relaciona potencia ideal con la real en los discos. El motor debe entregar $P_m=@P/(@f\cdot @et)=@Pm$ kW. Compruebe $@n\dot m(2v_i)=mg_0$.''')
def climb(m=1820,D=10,V=4,r=1.21):
 W=m*g;A=pi*D*D/4;v0=sqrt(W/(2*r*A));vi=hypot(V/2,v0)-V/2;P=W*vi/1000;asc=W*V/1000;total=P+asc;ck(2*r*A*(V+vi)*vi,W)
 return pack(locals(),'Ascenso axial y potencia inducida',r'''Un rotor ideal de $@D$ m sostiene $@m$ kg en aire de densidad $@r$ kg/m$^3$. Pasa de estacionario a ascenso vertical uniforme a $@V$ m/s. Calcule las velocidades inducidas y separe potencia de ascenso e inducida. Desprecie resistencia del fuselaje.''',r'''Construir la referencia.|$F=mg_0=@W$ N. En estacionario $v_h=\sqrt{F/(2\rho A)}=@v0$ m/s.
#Resolver la rama de ascenso.|En el rotor el aire entra a $V_c+v_i$. De $v_i(V_c+v_i)=v_h^2$ se deduce $v_i=\sqrt{v_h^2+V_c^2/4}-V_c/2=@vi$ m/s. La otra raíz contradice el flujo supuesto.
#Interpretar.|$P_i=Fv_i=@P$ kW y $P_c=FV_c=@asc$ kW. La suma vale $@total$ kW. Disminuye la velocidad inducida porque atraviesa el disco más masa de aire, pero ahora hay que ganar energía potencial. Para $V_c=0$ se recupera $v_h$.''')
def piston(d=92,s=98,n=6,N=2450,r=9.2,bar=11):
 unit=pi*d*d*s/4000;tot=n*unit;vc=unit/(r-1);P=bar*1e5*tot*1e-6*N/120/1000;C=P*1000*60/2/pi/N;cv=P/.73549875;ck(C,bar*1e5*tot*1e-6/(4*pi))
 return pack(locals(),'Cilindrada, cámara, par y potencia al freno',r'''Un motor de cuatro tiempos tiene $@n$ cilindros de diámetro $@d$ mm, carrera $@s$ mm y compresión volumétrica $@r$. El banco registra $@bar$ bar de presión media efectiva al freno a $@N$ rpm. Calcule cilindrada, volumen de cámara por cilindro, potencia en kW y CV y par de eje. Un CV equivale a $735{,}49875$ W.''',r'''Separar volúmenes.|El barrido de un cilindro es $V_u=\pi d^2s/4=@unit$ cm$^3$. El total es $@tot$ cm$^3$. De $r_c=(V_u+V_c)/V_c$ sale $V_c=V_u/(r_c-1)=@vc$ cm$^3$ por cilindro.
#Contar ciclos.|En cuatro tiempos hay $N/120$ ciclos por segundo. El banco da presión efectiva, por lo que las pérdidas mecánicas ya están descontadas.
\[P_b=(@bar\cdot10^5)(@tot\cdot10^{-6})@N/120=@P\cdot10^3\ \mathrm W=@cv\ \mathrm{CV}.\]
#Contrastar el par.|$C=P_b/(2\pi N/60)=@C$ N m. También se obtiene al repartir $p_{me}V_d$ entre $4\pi$ radianes por ciclo.''')
def inverse(n=6,P=174,N=2600,k=1.16,pii=13.8):
 vol=P*1000*120/(N*pii*1e5);d=(4*vol/(n*pi*k))**(1/3)*1e3;s=d*k;cc=vol*1e6;ck(n*pi*(d/1000)**2*s/4000,vol)
 return pack(locals(),'Dimensionado de cilindros desde la potencia indicada',r'''Un cuatro tiempos de $@n$ cilindros debe desarrollar $@P$ kW indicados a $@N$ rpm. La presión media indicada es $@pii$ bar y la carrera vale $@k$ diámetros. Halle diámetro y carrera. ¿Puede usar directamente esa potencia como potencia de hélice?''',r'''Invertir el trabajo de ciclo.|$V_d=120P_i/(Np_{mi})=120(@P\cdot10^3)/(@N\cdot @pii\cdot10^5)=@vol$ m$^3$, equivalentes a $@cc$ cm$^3$.
#Imponer la geometría.|Al sustituir $s=@k\,d$ en $V_d=@n\pi d^2s/4$ aparece una cúbica. Su raíz positiva da $d=[4V_d/(@n\pi\cdot @k)]^{1/3}=@d$ mm y $s=@s$ mm.
#Control.|Se puede recomponer la cilindrada multiplicando el volumen barrido unitario por $@n$. Para llegar a la hélice faltan el rendimiento mecánico y el de transmisión.''')
def shaft(m=1760,V=68,E=11.4,n=2,vol=4.2,bar=10.6):
 F=m*g/E;Pu=F*V/1000;Pb=Pu/n/.81/.96;N=Pb*1e3*120/(vol*.001*bar*1e5);C=Pb*1e3*60/(2*pi*N);ck(Pb*n*.81*.96,Pu)
 return pack(locals(),'Del crucero al régimen de cada cigüeñal',r'''Un bimotor de $@m$ kg mantiene $@V$ m/s con $L/D=@E$. Cada cuatro tiempos tiene $@vol$ L de cilindrada y $@bar$ bar de presión media efectiva al freno. Cada reductora rinde 0,96 y cada hélice 0,81. Determine potencia útil total, potencia al freno, régimen y par por motor a reparto simétrico.''',r'''Partir de la misión.|$D=mg_0/E=@F$ N, por lo que el conjunto cede $DV=@Pu$ kW al avión.
#Remontar la transmisión.|Cada motor entrega $P_b=@Pu/(2\cdot0{,}81\cdot0{,}96)=@Pb$ kW. El resultado debe superar la mitad de la potencia útil.
#Obtener régimen y par.|$N=120P_b/(p_{me}V_d)=120(@Pb\cdot10^3)/(@bar\cdot10^5\cdot @vol\cdot10^{-3})=@N$ rpm. El par es $C=60P_b/(2\pi N)=@C$ N m con $P_b$ en vatios. No vuelva a multiplicar la cilindrada total por el número de cilindros.''')


def jet(m=33,V=192,w=528,f=.022,A=.34,p=48,pe=52):
 gas=m*(1+f);Fj=gas*w-m*V;Fp=1000*(pe-p)*A;F=Fj+Fp;ts=m*f*3600*1000/F;fs=F/m;ck(F,m*(w-V)+m*f*w+Fp)
 return pack(locals(),'Empuje neto en un modelo de una corriente',r'''En un ensayo ideal sin resistencia de instalación entran $@m$ kg/s de aire a $@V$ m/s y se añaden $@f$ kg de combustible por kg de aire. El chorro sale a $@w$ m/s por $@A$ m$^2$ a $@pe$ kPa frente a $@p$ kPa exteriores. Calcule empuje neto, empuje específico por kg/s de aire y consumo específico en kg/(kN h).''',r'''Cerrar masa antes de cerrar momento.|Salen $\dot m_g=@m(1+@f)=@gas$ kg/s. El combustible entra sin velocidad axial relativa apreciable al motor. El cambio de flujo de momento aporta $@gas\cdot @w-@m\cdot @V=@Fj$ N.
#Añadir la presión.|La sección de salida aporta $(@pe-@p)10^3\cdot @A=@Fp$ N. El empuje total es $@F$ N. Si se adaptase la presión sin cambiar los demás datos, desaparecería este término.
#Distinguir los dos cocientes.|$F/\dot m_a=@fs$ m/s y $c_T=3600\cdot1000\,@m\cdot @f/@F=@ts$ kg/(kN h). Se divide por aire en el primer caso y por empuje en el segundo.''')
def fuel(m=56000,E=15,ts=62,h=1.6,rho=805):
 F=m*g/E/1000;rate=ts*F;mass=rate*h;vol=mass/rho;factor=ts*g*h/(1000*E);burn=m*(1-exp(-factor));ck(log(m/(m-burn)),factor)
 return pack(locals(),'Consumo con empuje fijo y con peso variable',r'''Un reactor de masa inicial $@m$ kg mantiene $E=@E$ durante $@h$ h con $c_T=@ts$ kg/(kN h). Estime la masa y volumen de combustible si se congela el empuje inicial. Repita para crucero cuasiestacionario con peso variable y fineza constante. Tome $\rho_f=@rho$ kg/m$^3$.''',r'''Usar unidades coherentes.|$F_0=m_0g_0/(1000E)=@F$ kN. El consumo inicial es $@ts\cdot @F=@rate$ kg/h. Congelarlo conduce a $@mass$ kg y $@vol$ m$^3$.
#Permitir que cambie el peso.|Con tiempo en horas, $dm/dt=-c_Tmg_0/(1000E)$. Al separar variables, $\ln(m_0/m_f)=c_T g_0t/(1000E)=@factor$. Se consumen $m_0(1-e^{-@factor})=@burn$ kg.
#Interpretar.|El primer cálculo sobreestima la masa porque el empuje requerido va bajando. La aproximación $1-e^{-x}\simeq x$ recupera precisamente la estimación inicial.''')
def fan(m=282,B=5,V=229,u=316,w=537,f=.021):
 core=m/(1+B);cold=m-core;fc=core*((1+f)*w-V);fb=cold*(u-V);F=fc+fb;sp=F/m;share=100*fb/F;ck(F,core*(1+f)*w+cold*u-m*V)
 return pack(locals(),'Turbofán de corrientes separadas',r'''Un turbofán capta $@m$ kg/s de aire con relación de derivación $@B$. Vuela a $@V$ m/s, con salidas adaptadas a $@u$ m/s en el flujo frío y $@w$ m/s en el caliente. El dosado del núcleo es $@f$. Determine gastos, aportación de cada chorro y empuje específico referido al aire total.''',r'''Resolver el reparto.|$B=\dot m_b/\dot m_c$ y $\dot m_a=\dot m_b+\dot m_c$ implican $\dot m_c=@m/(1+@B)=@core$ kg/s y $\dot m_b=@cold$ kg/s.
#Contar el combustible una sola vez.|El flujo frío proporciona $@cold(@u-@V)=@fb$ N y el núcleo $@core[(1+@f)@w-@V]=@fc$ N. No hay término de presión.
#Control.|Se obtiene $F=@F$ N, un $@share\,\%$ del flujo frío y $F/\dot m_a=@sp$ m/s. Compruebe restando una sola vez $\dot m_a V$ al momento de las dos salidas.''')
def jetinv(F=24200,m=185,B=3.5,V=204,k=1.65):
 c=m/(1+B);b=m-c;u=(F+m*V)/(b+k*c);w=k*u;ck(c*(w-V)+b*(u-V),F)
 return pack(locals(),'Velocidades de salida a partir del empuje',r'''En crucero a $@V$ m/s un turbofán adaptado entrega $@F$ N. Absorbe $@m$ kg/s de aire, la derivación es $@B$ y el chorro caliente es $@k$ veces más rápido que el frío. Desprecie masa de combustible. Determine las dos velocidades y explique si bastaría el valor del empuje por sí solo.''',r'''Contar incógnitas.|Sin la razón de velocidades habría una ecuación de momento y dos velocidades. El reparto de aire da $\dot m_c=@c$ y $\dot m_b=@b$ kg/s.
#Sustituir antes de dividir.|Llamando $u$ a la velocidad fría, $F=(\dot m_b+@k\dot m_c)u-\dot m_a V$. Por tanto $u=(@F+@m\cdot @V)/(@b+@k\cdot @c)=@u$ m/s.
#Comprobar el chorro caliente.|$V_c=@k\,u=@w$ m/s. La suma $\dot m_c(V_c-V)+\dot m_b(u-V)$ debe recuperar $@F$ N, con ambas velocidades medidas respecto al motor.''')
def turbo(V=165,w=535,eta=.84):
 opt=V/eta;energy=(w**2-opt**2)/2;P=eta*energy;F=P/V+opt-V;F0=w-V;ck(F-F0,eta*(w-opt)**2/(2*V))
 return pack(locals(),'Reparto óptimo entre hélice y chorro',r'''Un chorro adaptado saldría a $@w$ m/s a velocidad de vuelo $@V$ m/s. Una turbina libre puede reducir su velocidad hasta $u$, entre $V$ y $@w$ m/s. La fracción de la energía extraída que acaba como potencia útil de hélice es $@eta$. Desprecie el combustible en el balance de masa. Maximice el empuje específico total y compárelo con el reactor sin extracción.''',r'''Poner ambas contribuciones en las mismas unidades.|Por cada kg/s de aire se pueden extraer $(V_j^2-u^2)/2$ J/kg. Multiplicar por $\eta$ y dividir por la velocidad de vuelo convierte potencia útil específica en empuje específico.
\[f_s(u)=u-V+\eta(V_j^2-u^2)/(2V).\]
#Derivar y comprobar el intervalo.|$f_s'=1-\eta u/V=0$ da $u=V/\eta=@opt$ m/s. Está entre los límites y $f_s''=-\eta/V<0$. En otro caso se comparan los extremos.
#Evaluar.|Se extraen $@energy$ J/kg y llegan $@P$ J/kg a potencia útil de hélice. El total es $@F$ m/s frente a $@F0$ m/s sin extracción. Conservar todo el salto en el chorro favorece velocidad de salida, no necesariamente empuje combinado.''')
def nozzle(pc=2.1,T=2850,A=14,pe=47,pa=31):
 ga=1.25;Rg=355;ratio=pe/(pc*1000);crit=(2/(ga+1))**(ga/(ga-1));te=T*ratio**((ga-1)/ga);ve=sqrt(2*ga*Rg/(ga-1)*(T-te));md=A*1e-4*pc*1e6*sqrt(ga/(Rg*T))*(2/(ga+1))**((ga+1)/(2*(ga-1)));ae=md*Rg*te/(pe*1000*ve);F=md*ve+(pe-pa)*1000*ae;I=F/md/g;M=ve/sqrt(ga*Rg*te);assert ratio<crit and ae>A*1e-4 and M>1;ck(md,pe*1000/(Rg*te)*ve*ae)
 return pack(locals(),'Tobera ideal y empuje no adaptado',r'''En un ejercicio de gas perfecto se dan $p_0=@pc$ MPa, $T_0=@T$ K, $A_*=@A$ cm$^2$, $p_e=@pe$ kPa y $p_a=@pa$ kPa. Con $\gamma=1{,}25$, $R=355$ J/(kg K) y expansión isentrópica supersónica sin separación, determine gasto, velocidad, área de salida, empuje e impulso específico.''',r'''Usar el estado sónico en la garganta.|El cociente de salida $p_e/p_0=@ratio$ es menor que el crítico $@crit$ y es compatible con la rama dada. Convierta $A_*=@A\cdot10^{-4}$ m$^2$.
\[\dot m=A_*p_0\sqrt{\frac{\gamma}{RT_0}}\left(\frac{2}{\gamma+1}\right)^{(\gamma+1)/(2(\gamma-1))}=@md\ \mathrm{kg/s}.\]
#Cerrar energía y continuidad.|$T_e=T_0(p_e/p_0)^{(\gamma-1)/\gamma}=@te$ K. Con $c_p=\gamma R/(\gamma-1)$, $V_e=\sqrt{2c_p(T_0-T_e)}=@ve$ m/s, $M_e=@M$. Al sustituir $\rho_e=p_e/(RT_e)$ sale $A_e=\dot m RT_e/(p_eV_e)=@ae$ m$^2$.
#Recuperar empuje e impulso.|$F=\dot mV_e+(@pe-@pa)1000A_e=@F$ N. El impulso específico es $F/(\dot m g_0)=@I$ s. La sobrepresión suma empuje y $A_e>A_*$.''')
def expansion(T=3200,pc=3.2,Me=2.7,A=85):
 ga=1.24;Rg=350;te=T/(1+(ga-1)*Me**2/2);pe=pc*1000*(te/T)**(ga/(ga-1));ve=Me*sqrt(ga*Rg*te);md=pe*1000*A*.0001*ve/(Rg*te);Fa=md*ve;Fv=Fa+pe*1000*A*.0001;ratio=Fv/Fa;ck(ratio,1+1/(ga*Me**2))
 return pack(locals(),'Adaptación y ganancia de empuje en vacío',r'''Una tobera ideal de área de salida $@A$ cm$^2$ opera con $M_e=@Me$, $p_0=@pc$ MPa, $T_0=@T$ K, $\gamma=1{,}24$ y $R=350$ J/(kg K). Calcule la presión ambiente de adaptación, el gasto y los empujes adaptado y en vacío con el mismo estado de salida.''',r'''Reconstruir el estado estático.|$T_e=T_0/[1+(\gamma-1)M_e^2/2]=@te$ K y $p_e=p_0(T_e/T_0)^{\gamma/(\gamma-1)}=@pe$ kPa. Adaptación significa $p_a=p_e$.
#Obtener el momento.|$V_e=M_e\sqrt{\gamma RT_e}=@ve$ m/s y $\dot m=p_e A_eV_e/(RT_e)=@md$ kg/s. Así $F_{ad}=\dot m V_e=@Fa$ N y $F_v=F_{ad}+p_eA_e=@Fv$ N.
#Verificación independiente.|Como $\rho_e V_e^2=\gamma p_e M_e^2$, debe cumplirse $F_v/F_{ad}=1+1/(\gamma M_e^2)=@ratio$.''')
def stage(m=5400,prop=3050,dry=690,p2=1170,I=272,J=319):
 b=m-prop;c=b-dry;d=c-p2;v1=g*I*log(m/b);v2=g*J*log(c/d);tot=v1+v2;alt=v1+g*J*log(b/(b-p2));assert d>0 and alt<tot
 return pack(locals(),'Dos etapas y separación de masa seca',r'''Un vehículo ideal tiene $@m$ kg al inicio. En la primera etapa consume $@prop$ kg con $I_{sp}=@I$ s y separa una estructura de $@dry$ kg. En la segunda consume $@p2$ kg con $I_{sp}=@J$ s. Calcule el incremento ideal de velocidad y compare con retener la estructura. Ignore fuerzas exteriores e impulso de separación.''',r'''Separar los instantes.|La primera combustión termina con $@b$ kg. La segunda comienza con $@c$ kg y acaba con $@d$ kg. El salto de masa por separación no genera velocidad en este modelo.
#Aplicar un logaritmo por combustión.|$\Delta v_1=g_0\,@I\ln(@m/@b)=@v1$ m/s y $\Delta v_2=g_0\,@J\ln(@c/@d)=@v2$ m/s. Se suman para dar $@tot$ m/s.
#Contrastar.|Sin separación habría que usar $@b/(@b-@p2)$ en el segundo logaritmo. El total baja a $@alt$ m/s porque se acelera estructura inerte.''')
def tank(F=72,I=308,t=64,ratio=2.5,rho=816,d=1.1):
 md=F*1000/(g*I);mass=md*t;fuel=mass/(1+ratio);vol=fuel/rho;length=vol/(pi*d*d/4);ck(fuel*(1+ratio)*g*I,F*1000*t)
 return pack(locals(),'Del impulso total al volumen de combustible',r'''Un equipo de ensayo caracteriza un sistema ideal de $@F$ kN durante $@t$ s, con impulso específico de $@I$ s. La relación másica oxidante/combustible vale $@ratio$. Determine el volumen de combustible de densidad $@rho$ kg/m$^3$ y la altura equivalente en un cilindro de diámetro $@d$ m sin volumen libre.''',r'''Pasar de empuje a masa total.|$\dot m=F/(g_0 I_{sp})=@md$ kg/s, de manera que la masa conjunta es $@mass$ kg.
#Distinguir los dos depósitos.|Si $m_o=@ratio\,m_f$, entonces $m_f=@mass/(1+@ratio)=@fuel$ kg. A la densidad indicada le corresponden $@vol$ m$^3$.
#Cerrar geometría.|$\ell=4V/(\pi d^2)=@length$ m. El producto del área por la longitud reconstruye el volumen de combustible. Dividir por la densidad la masa conjunta habría incluido el oxidante.''')
def burns(m=980,dv=18,n=7,I=228,F=165):
 mf=m*exp(-n*dv/(I*g));mass=m-mf;first=m*(1-exp(-dv/(I*g)));t=mass*I*g/F;ck((1-first/m)**n,mf/m)
 return pack(locals(),'Presupuesto de maniobras repetidas',r'''Un satélite de $@m$ kg debe efectuar $@n$ correcciones de $@dv$ m/s cada una con $I_{sp}=@I$ s y empuje de $@F$ N. Halle el propelente total y el tiempo acumulado de encendido. Compare con multiplicar por $@n$ el consumo del primer encendido.''',r'''Usar razones de masa.|Cada maniobra multiplica la masa por $\exp[-\Delta v/(g_0 I_{sp})]$. Después de $@n$ maniobras se obtiene $m_f=@m\exp[-@n\cdot @dv/(g_0\cdot @I)]=@mf$ kg.
#Restar antes de calcular el tiempo.|Se consumen $@mass$ kg. Como $\dot m=F/(g_0 I_{sp})$, el tiempo es $@mass\cdot g_0\cdot @I/@F=@t$ s.
#Control.|La primera maniobra consume $@first$ kg. Multiplicarla por $@n$ sobreestima el total porque la masa de partida disminuye en cada encendido.''')


bank=[profile,cone,balloon,pressure,polar,integrated,residual,turn,disk,tip,size,hover,climb,piston,inverse,shaft,jet,fuel,fan,jetinv,turbo,nozzle,expansion,stage,tank,burns]
chapters={38:'Ensayos de perfil, aire y medida',42:'De la polar a la misión de vuelo',46:'Hélices y rotores',51:'Motor alternativo y transmisión',54:'Aerorreactores y potencia útil',59:'Toberas, etapas y masa de misión'}
exams=[
('Del ensayo a la pérdida de empuje',[integrated(66800,8100,.69,3900000,550,16.8,1.73e-5,.87,.029,.64,5.6,.023,.8,.15,.57,.67)],r'¿Qué dato adicional sería necesario si la cuerda ensayada perteneciera a una estación intermedia del ala? ¿Qué ocurriría si la contribución cuadrática del perfil fuera desconocida?',r'La ley de cuerda es $c(y)=c_r[1-(1-\lambda)2|y|/b]$. Con la posición adimensional se despeja $c_r$. Si $K=1/(\pi e_i AR)+k_p$ y solo se conoce $e_i$, también hay que conocer $k_p$ o medir $AR$. Con un Oswald global conocido sí se puede invertir $K$, pero la pendiente sigue requiriendo un modelo de inducción.'),
('Medidas, flotación y propagación',[pressure(54,-.74),balloon(8600,275),cone(2300,4.2,271)],r'Una fotografía de humo continuo muestra una curva detrás de un inyector fijo. ¿Es la trayectoria de una partícula? ¿Qué simplifica el caso estacionario?',r'Es una línea de traza, formada por las partículas que pasaron por el inyector. Una trayectoria sigue una sola partícula. En flujo estacionario coinciden geométricamente trayectoria, traza y línea de corriente que pasan por el mismo punto.'),
('Ensayo en vuelo y envolvente',[polar(50100,29,1.07,.75,72,117),turn(80,51,54),residual(49000,28,.95,5600,1.45)],r'Explique por qué el vuelo de máxima fineza y el de mínima potencia no coinciden para una polar parabólica.',r'En vuelo horizontal $D=AV^2+B/V^2$. La derivada de $D$ se anula si $AV^4=B$. Al minimizar $DV$ se exige $3AV^4=B$. La segunda velocidad es menor por el factor $3^{-1/4}$, si ambas son admisibles.'),
('Propulsión por hélice y sustentación vertical',[disk(62,2.4,265,1.1),hover(5100,2,9,1.15,.74,.91),climb(2150,11,5,1.16)],r'En estacionario se mide potencia de eje distinta de cero aunque $FV=0$. ¿Qué rendimiento permite juzgar el rotor?',r'La estela recibe energía cinética incluso con el vehículo inmóvil. El cociente de potencia de avance a potencia de eje es cero. La figura de mérito compara potencia ideal inducida y real del rotor a igual empuje y área.'),
('Banco de motores y vuelo propulsado',[piston(86,92,4,2700,8.7,10.3),fan(305,6,218,302,556,.024),turbo(179,552,.82)],r'Un motor de cuatro tiempos gana un 10\,\% de rpm a presión media efectiva constante. Razone el cambio de par y potencia.',r'El trabajo por ciclo vale $p_{me}V_d$. Se reparte entre $4\pi$ rad, así que el par medio no cambia. El número de ciclos por segundo crece un 10\,\% y la potencia también.'),
('Expansión y presupuesto orbital',[nozzle(2.4,2980,17,52,29),stage(6100,3210,750,1280,287,323),burns(1150,16,8,232,189)],r'Al ascender disminuye la presión ambiente. ¿Cómo cambia el empuje si el estado de salida y el gasto se mantienen fijos? ¿Qué parte del modelo hay que revisar si el flujo se separa?',r'La derivada a salida fija es $-A_e$. Una caída de presión ambiente aumenta el empuje. Si cambia la sección efectiva ocupada por el chorro dejan de ser válidas las magnitudes de salida uniformes impuestas.')]
def steps(sol):
 arr=[]
 for i,st in enumerate(sol.split('#'),1):
  a,b=st.split('|')
  arr.append(r'\par\smallskip\noindent\textbf{Paso '+str(i)+'. '+a+r'}\enspace '+b)
 return '\n'.join(arr)
def box(title,sol):
 return r'\begin{studiumworked}{'+title+'}\n'+steps(sol)+'\n'+r'\end{studiumworked}'+'\n'
def generate():
 dest=Path(__file__).resolve().parents[1]/'content'
 dest.mkdir(exist_ok=True)
 wb=stat=ans=''
 for i,func in enumerate(bank,38):
  title,q,sol=func();key='P'+str(i)+' · '+title
  if i in chapters:wb+='\\chapter{'+chapters[i]+'}\n'
  wb+='\\section{'+key+'}\n'+q+'\n'+box('Resolución de P'+str(i),sol)
 for i,(name,items,reason,resp) in enumerate(exams,7):
  heading='Simulacro '+str(i)+' · '+name
  stat+='\\chapter{'+heading+'}\n'+r'\caja{Condiciones de práctica}{110 minutos. Diez puntos. Use los datos ISA de la introducción y conserve al menos cinco cifras en los cálculos intermedios. Cada caso es independiente.}'+'\n'
  ans+='\\chapter{'+heading+'}\n'
  marks=[8] if i==7 else [3,3,2]
  assert sum(marks)==8
  for j,((title,q,sol),mark) in enumerate(zip(items,marks),1):
   key=f'S{i}.{j} · {title}'
   stat+='\\section{'+key+f' ({mark} puntos)'+'}\n'+q+'\n'
   ans+=box(key,sol)
   rubric='Dos puntos por apartado. En a) reserve uno a la geometría y otro al crucero. En b) valore el cambio de velocidad. En c) exija el control del radicando y en d) la comparación con la resistencia mínima.' if i==7 else ('Un punto por el modelo, uno por el desarrollo y uno por el resultado contrastado.' if mark==3 else 'Medio punto por el modelo, uno por la resolución y medio por el control final.')
   ans+=r'\textbf{Autocorrección.} '+rubric+'\n'
  stat+=r'\section{Razonamiento físico (2 puntos)}'+'\n'+reason+'\n'
  ans+=r'\caja{Razonamiento físico}{'+resp+'}\n'+r'\textbf{Criterio.} Un punto por identificar la relación física y otro por justificar la conclusión.'+'\n'
 for n,s in [('casos-tae',wb),('pruebas-tae',stat),('correcciones-tae',ans)]:
  assert '@' not in s and s.count('$')%2==0
  (dest/(n+'.tex')).write_text(s.strip()+'\n')
 print('26 casos nuevos y 6 pruebas de 10 puntos comprobados')
if __name__=='__main__':generate()
