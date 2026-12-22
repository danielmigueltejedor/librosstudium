from generate import *
def get():
    cases=[remanso(),loss(),poly(),euler_basic(),turbine(),branch(),action(),choke(),turb_phi(),comp(),multistage(),startup(),haller(),carter(),zweifel(),radialfree(),forced(),stress(),heat(),angle_radial(),centrifugal(),diffuser(),inversepower(),comp_temp(),stagefactor(),radial_limit()]
    exams=[
      ('G','Turbina axial integrada y perfil',[(turbine('G1',T0=1380,p0=810e3,U=358,psi=1.17,m=27,rm=.304),5),(zweifel('G2',rm=.31,h1=.049,h2=.063,x1=210,x2=201,y1=-35,y2=325),3),(remanso('G3',T0=345,p0=185e3,M=.68,alpha=33,m=16),2)]),
      ('H','Compresor axial e inversión de la difusión',[(comp_temp('H1',T0=302,p0=121e3,M1=.59,M3=.55,a1=28,a3=24,U=292,DT=28,rm=.26,m=20),5),(carter('H2',rm=.27,h1=.062,h2=.050,omega=1360,x=164,y1=109,y2=222),3),(startup('H3',Ndesign=11900,Nstart=7100,CxD=162,CxO=98),2)]),
      ('I','Predimensionado y reacción',[(haller('I1',T0=289,p0=103e3,pr=5.1,M=.46,m=21),4),(turb_phi('I2',U=322,phi=.74,psi=1.68,reaction=.41,m=25,rm=.29),4),(poly('I3',T01=299,pi_c=6.2,eta_p=.90,m=19),2)]),
      ('J','Distribución radial y resistencia',[(radialfree('J1',rm=.3,rh=.23,rt=.37,omega=1120,Cx=170,y1=58,y2=160),4),(angle_radial('J2',rm=.29,rh=.23,rt=.35,a=31,Cxm=182),3),(stress('J3',rh=.22,rt=.35,omega=1180,taper=.53),3)]),
      ('K','Compresores centrífugos',[(centrifugal('K1',p0=125e3,T0=298,m=7.1,r2=.229,N=19100,z=21,beta=-15),5),(diffuser('K2',T0=477,p0=535e3,M2=.96,M3=.42,a2=59,r2=.215,b=.014),3),(inversepower('K3',P=450e3,N=18400,z=22,beta=14),2)]),
      ('L','Repaso transversal',[(branch('L1',C2=595,U=340,psi=1.34,k=.94,a=13),3),(stagefactor('L2',T0=292,pi1=1.13,wideal=19.5e3,m=21),3),(choke('L3',p0=690e3,T0=1230,m=25,pback=325e3),2),(heat('L4',Taw=1490,Tc=685,hg=1450,hc=3100),2)])
    ]
    return cases,exams
