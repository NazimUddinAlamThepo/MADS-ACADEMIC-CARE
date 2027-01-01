s=open('t5.py',encoding='utf-8').read()
R=[
# Q1 intermediate
(r""" r'$\frac{tanα-tanβ}{tanα+tanβ}=\frac{sinα\,cosβ-cosα\,sinβ}{sinα\,cosβ+cosα\,sinβ}=\frac{sin(α-β)}{sin(α+β)}$   (লব-হরকে $cosα\,cosβ$ দিয়ে গুণ করে)',""",
 r""" r'আবার,  $\frac{tanα-tanβ}{tanα+tanβ}=\frac{\frac{sinα}{cosα}-\frac{sinβ}{cosβ}}{\frac{sinα}{cosα}+\frac{sinβ}{cosβ}}=\frac{\frac{sinα\,cosβ-cosα\,sinβ}{cosα\,cosβ}}{\frac{sinα\,cosβ+cosα\,sinβ}{cosα\,cosβ}}$',
 r'$=\frac{sinα\,cosβ-cosα\,sinβ}{sinα\,cosβ+cosα\,sinβ}=\frac{sin(α-β)}{sin(α+β)}$',"""),
(r""" r'$\frac{tanθ-tanφ}{tanθ+tanφ}=\frac{sinθ\,cosφ-cosθ\,sinφ}{sinθ\,cosφ+cosθ\,sinφ}=\frac{sin(θ-φ)}{sin(θ+φ)}$   (লব-হরকে $cosθ\,cosφ$ দিয়ে গুণ করে)',""",
 r""" r'আবার,  $\frac{tanθ-tanφ}{tanθ+tanφ}=\frac{\frac{sinθ\,cosφ-cosθ\,sinφ}{cosθ\,cosφ}}{\frac{sinθ\,cosφ+cosθ\,sinφ}{cosθ\,cosφ}}=\frac{sinθ\,cosφ-cosθ\,sinφ}{sinθ\,cosφ+cosθ\,sinφ}=\frac{sin(θ-φ)}{sin(θ+φ)}$',
 r'যেহেতু $θ+φ=α$:',"""),
# Q29 full
(r""" r'$a(cosα-cosβ)=b(sinβ-sinα)$  ⇒  $2a\,sin\frac{α+β}{2}sin\frac{β-α}{2}=2b\,cos\frac{α+β}{2}sin\frac{β-α}{2}$',
 r'$2sin\frac{β-α}{2}$ কেটে:   $tan\frac{α+β}{2}=\frac{b}{a}$',""",
 r""" r'$a\,cosα-a\,cosβ=b\,sinβ-b\,sinα$  ⇒  $a(cosα-cosβ)=b(sinβ-sinα)$',
 r'$cosα-cosβ=2sin\frac{α+β}{2}sin\frac{β-α}{2}$;      $sinβ-sinα=2cos\frac{β+α}{2}sin\frac{β-α}{2}$',
 r'⇒  $2a\,sin\frac{α+β}{2}sin\frac{β-α}{2}=2b\,cos\frac{α+β}{2}sin\frac{β-α}{2}$',
 r'$α≠β$ ধরে উভয়পক্ষ থেকে $2sin\frac{β-α}{2}$ কেটে:   $a\,sin\frac{α+β}{2}=b\,cos\frac{α+β}{2}$  ⇒  $tan\frac{α+β}{2}=\frac{b}{a}$',
 r'অর্ধকোণের সূত্র:  $cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}$',"""),
(r""" r'$cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$'])""",
 r""" r'$=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=\frac{\frac{a^{2}-b^{2}}{a^{2}}}{\frac{a^{2}+b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$ = ডানপক্ষ'])"""),
(r""" r'$=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$ = ডানপক্ষ'])""",
 r""" r'$=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=\frac{\frac{a^{2}-b^{2}}{a^{2}}}{\frac{a^{2}+b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$ = ডানপক্ষ'])"""),
# MCQ16 full
(r""" r'যোজন-বিয়োজন:   $\frac{cos(A-B)+cos(A+B)}{cos(A-B)-cos(A+B)}=\frac{sin(C+D)+sin(C-D)}{sin(C+D)-sin(C-D)}$',
 r'⇒  $cotA\,cotB=tanC\,cotD$  ⇒  $tanD=[[tanA\,tanB\,tanC]]$     ⇒  উত্তর **(a)**'])""",
 r""" r'$\frac{cos(A+B)}{cos(A-B)}=\frac{sin(C-D)}{sin(C+D)}$;   যোজন-বিয়োজন:   $\frac{cos(A-B)+cos(A+B)}{cos(A-B)-cos(A+B)}=\frac{sin(C+D)+sin(C-D)}{sin(C+D)-sin(C-D)}$',
 r'$cos(A-B)+cos(A+B)=2cosA\,cosB$;   $cos(A-B)-cos(A+B)=2sinA\,sinB$;   $sin(C+D)+sin(C-D)=2sinC\,cosD$;   $sin(C+D)-sin(C-D)=2cosC\,sinD$',
 r'⇒  $\frac{cosA\,cosB}{sinA\,sinB}=\frac{sinC\,cosD}{cosC\,sinD}$  ⇒  $cotA\,cotB=\frac{tanC}{tanD}$  ⇒  $tanD=\frac{tanC}{cotA\,cotB}=[[tanA\,tanB\,tanC]]$     ⇒  উত্তর **(a)**'])"""),
# MCQ20 full
(r""" r'⇒  $tan\frac{A+B}{2}=1$  ⇒  $[[A+B=\frac{π}{2}]]$     ⇒  উত্তর **(c)**'])""",
 r""" r'$A≠B$ ⇒ $sin\frac{A-B}{2}≠0$;  উভয়পক্ষ থেকে কেটে:   $cos\frac{A+B}{2}=sin\frac{A+B}{2}$',
 r'⇒  $tan\frac{A+B}{2}=1=tan\frac{π}{4}$  ⇒  $\frac{A+B}{2}=\frac{π}{4}$  ⇒  $[[A+B=\frac{π}{2}]]$     ⇒  উত্তর **(c)**'])"""),
# MCQ19 expand
(r""" r'বর্গ করে যোগ:   $a^{2}+b^{2}=2+2(cosα\,cosβ+sinα\,sinβ)=2+2cos(α-β)$',""",
 r""" r'বর্গ করে যোগ:   $a^{2}+b^{2}=(sin^{2}α+cos^{2}α)+(sin^{2}β+cos^{2}β)+2(cosα\,cosβ+sinα\,sinβ)$',
 r'$=1+1+2cos(α-β)=2+2cos(α-β)$',"""),
# MCQ 2 split
(r""" r'$tan15°=tan(45°-30°)=\frac{1-\frac{1}{\sqrt{3}}}{1+\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}-1}{\sqrt{3}+1}=\frac{(\sqrt{3}-1)^{2}}{3-1}=\frac{4-2\sqrt{3}}{2}=[[2-\sqrt{3}]]$     ⇒  উত্তর **(a)**'])""",
 r""" r'$tan15°=tan(45°-30°)=\frac{tan45°-tan30°}{1+tan45°\,tan30°}=\frac{1-\frac{1}{\sqrt{3}}}{1+\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}-1}{\sqrt{3}+1}$   (লব-হরকে $\sqrt{3}$ দিয়ে গুণ করে)',
 r'$=\frac{(\sqrt{3}-1)(\sqrt{3}-1)}{(\sqrt{3}+1)(\sqrt{3}-1)}=\frac{3+1-2\sqrt{3}}{3-1}=\frac{4-2\sqrt{3}}{2}=[[2-\sqrt{3}]]$     ⇒  উত্তর **(a)**'])"""),
# MCQ8 expand
(r""" r'$cos^{2}A-sin^{2}B=cos(A+B)\,cos(A-B)$  ⇒""",
 r""" r'সূত্র: $cos^{2}A-sin^{2}B=(cosA\,cosB)^{2}-(sinA\,sinB)^{2}=(cosA\,cosB-sinA\,sinB)(cosA\,cosB+sinA\,sinB)=cos(A+B)\,cos(A-B)$',
 r'$A=x+y$, $B=x-y$ ⇒"""),
]
for a,b in R:
    if a not in s: print('MISSING',a[:60]); continue
    s=s.replace(a,b)
open('t5.py','w',encoding='utf-8').write(s)
