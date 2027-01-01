# -*- coding: utf-8 -*-
START = 14
TITLE = 'Lecture Sheet : ত্রিভুজ সংক্রান্ত অভেদ ও শর্তসাপেক্ষ প্রমাণ (টাইপ ১৪)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-14']
OUT = 't14'
D = []
SREF = {}


def X(n, q, tag, lines, fig=None, cm=0):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines, fig, cm) if fig else ('X', q, tag, lines))


def M(n, q, tag, lines):
    SREF[q] = 'MCQ %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ১৪ : ত্রিভুজ সংক্রান্ত অভেদ ও শর্তসাপেক্ষ প্রমাণ'),
('BOX', 0, [
 r'সাইন সূত্র:  $a=2RsinA$,  $b=2RsinB$,  $c=2RsinC$          কোসাইন সূত্র:  $cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}$',
 r'অভিক্ষেপ:  $a=b cosC+c cosB$          $Δ=\frac{1}{2}bc sinA=2R^{2}sinA sinB sinC$          $s=\frac{a+b+c}{2}$',
 r'$sin\frac{A}{2}=\sqrt{\frac{(s-b)(s-c)}{bc}}$      $cos\frac{A}{2}=\sqrt{\frac{s(s-a)}{bc}}$      $sin\frac{A}{2}=cos\frac{B+C}{2}$,   $cos\frac{A}{2}=sin\frac{B+C}{2}$']),
('C', '১৪.১  মৌলিক সূত্রগুলোর প্রমাণ'),
]

X(4, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{a}{sinA}$ = $\frac{b}{sinB}$ = $\frac{c}{sinC}$ = 2R, যেখানে R পরিব্যাসার্ধ (সাইন সূত্র)', 'রা. বো. ১২, ০৮, ০৬, ০৪; চ. বো. ১৪, ১২, ০৯, ০৫; কু. বো. ১৫, ১০, ০৬; দি. বো. ১৩, ১০; ব. বো. ১৪, ১০, ০৮, ০৪; ঢা. বো. ১৩, ০৯, ০৭, ০৫, ০৩, ০১; সি. বো. ১৫, ১৪, ০৮; য. বো. ১৩, ০৬; মা. বো. ১১, ০৯, ০৭, ০৫', [
 r'পরিকেন্দ্র $O$, ব্যাসার্ধ $R$।   $B$ দিয়ে ব্যাস $BP=2R$ আঁকি, $PC$ যোগ করি',
 r'একই চাপ $BC$ এর উপর বৃত্তস্থ কোণ:   $∠BPC=∠BAC=A$',
 r'অর্ধবৃত্তস্থ কোণ $∠BCP=90°$   ⇒   $sinA=\frac{BC}{BP}=\frac{a}{2R}$   ⇒   $\frac{a}{sinA}=2R$',
 r'একইভাবে $\frac{b}{sinB}=2R$,  $\frac{c}{sinC}=2R$   ⇒   $[[\frac{a}{sinA}=\frac{b}{sinB}=\frac{c}{sinC}=2R]]$',
 r'($A$ স্থূল হলে $∠BPC=180°-A$, কিন্তু $sin(180°-A)=sinA$)'], 'sinerule', 4.6)

X(3, r'ABC ত্রিভুজে প্রমাণ কর যে, cos A = $\frac{b^{2}+c^{2}-a^{2}}{2bc}$ (কোসাইন সূত্র)', 'য. বো. ১৪, ১১, ০৮, ০১; ব. বো. ১১, ০৭; চ. বো. ১৩, ১০, ০১; ঢা. বো. ০৪, ০২; কু. বো. ০২; রা. বো. ১৩, ০১; মা. বো. ১২, ১০, ০৬', [
 r'$C$ থেকে $AB$ এর উপর লম্ব $CD$:   $AD=b cosA$,   $CD=b sinA$   ⇒   $DB=c-b cosA$',
 r'$ΔCDB$ এ পিথাগোরাস:   $a^{2}=b^{2}sin^{2}A+(c-b cosA)^{2}$',
 r'$=b^{2}(sin^{2}A+cos^{2}A)+c^{2}-2bc cosA=b^{2}+c^{2}-2bc cosA$',
 r'⇒   $[[cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}]]$'])

M(3, r'একটি ত্রিভুজের বাহুগুলো যথাক্রমে $5, 12$ এবং $13$ cm হলে ত্রিভুজটি হবে—   (a) স্থূলকোণী   (b) সূক্ষ্মকোণী   (c) সমকোণী   (d) None   (e) $60°$ কোণী', "CUET'09-10; RUET'10-11", [
 r'বৃহত্তম কোণ $13$ এর বিপরীতে:   $cosC=\frac{25+144-169}{2·5·12}=0$   ⇒   $C=90°$   ⇒   $[[(c)]]$'])

M(2, r'$1, 2, 3, 4$ দৈর্ঘ্যবিশিষ্ট সরলরেখা দ্বারা কয়টি ত্রিভুজ গঠন করা যাবে?   (a) $1$   (b) $2$   (c) $3$   (d) $4$', "BUET'13-14", [
 r'শর্ত: ছোট দুই বাহুর যোগফল $>$ বৃহত্তম বাহু',
 r'$(1,2,3)$: $1+2=3$ ✗;   $(1,2,4)$: $3<4$ ✗;   $(1,3,4)$: $4=4$ ✗;   $(2,3,4)$: $5>4$ ✓   ⇒   $1$ টি   ⇒   $[[(a)]]$'])

X(2, r'ABC ত্রিভুজে প্রমাণ কর যে, a = b cos C + c cos B (প্রক্ষেপণ সূত্র)', 'ব. বো. ১৩; সি. বো. ০৫; ঢা. বো. ২৩; য. বো. ১০; চ. বো. ০৭', [
 r'$A$ থেকে $BC$ এর উপর লম্ব $AD$।   $ΔABD$ থেকে  $BD=c cosB$;    $ΔADC$ থেকে  $DC=b cosC$',
 r'$B, C$ সূক্ষ্মকোণ হলে $D$ বিন্দু $BC$ এর মধ্যে:   $a=BD+DC=[[b cosC+c cosB]]$',
 r'$C$ স্থূলকোণ হলে $D$ বিন্দু $BC$ এর বর্ধিতাংশে:   $CD=b cos(180°-C)=-b cosC$',
 r'$a=BD-CD=c cosB-(-b cosC)=b cosC+c cosB$   (দুই ক্ষেত্রেই একই সূত্র)'], 'cosrule', 4.6)

X(5, r'ABC ত্রিভুজে প্রমাণ কর যে, ক্ষেত্রফল Δ = $\sqrt{s(s-a)(s-b)(s-c)}$, পরিব্যাসার্ধ R = $\frac{abc}{4Δ}$ এবং অন্তর্ব্যাসার্ধ r = $\frac{Δ}{s}$', 'ঢা. বো. ১২, ০৫; ব. বো. ১২, ১০', [
 r'$1+cosA=\frac{(b+c)^{2}-a^{2}}{2bc}=\frac{(b+c+a)(b+c-a)}{2bc}=\frac{2s(s-a)}{bc}$',
 r'$1-cosA=\frac{a^{2}-(b-c)^{2}}{2bc}=\frac{(a-b+c)(a+b-c)}{2bc}=\frac{2(s-b)(s-c)}{bc}$',
 r'$sin^{2}A=(1+cosA)(1-cosA)=\frac{4s(s-a)(s-b)(s-c)}{b^{2}c^{2}}$   ⇒   $Δ=\frac{1}{2}bc sinA=[[\sqrt{s(s-a)(s-b)(s-c)}]]$',
 r'সাইন সূত্রে $sinA=\frac{a}{2R}$:   $Δ=\frac{1}{2}bc·\frac{a}{2R}$   ⇒   $[[R=\frac{abc}{4Δ}]]$',
 r'অন্তঃকেন্দ্র $I$:   $Δ=ΔIBC+ΔICA+ΔIAB=\frac{1}{2}r(a+b+c)=rs$   ⇒   $[[r=\frac{Δ}{s}]]$'], 'incircle', 4.4)

M(6, r'$ΔABC$ তে $(1-\frac{r_{1}}{r_{2}})(1-\frac{r_{1}}{r_{3}})=2$ ($r_{1}, r_{2}, r_{3}$ যথাক্রমে $A, B, C$ এর বিপরীত বহির্বৃত্তের ব্যাসার্ধ) হলে ত্রিভুজটি—   (a) Right angled   (b) Isosceles   (c) Equilateral   (d) None of these', "IUT'20-21", [
 r'$BC$ কে স্পর্শকারী বহির্বৃত্তের কেন্দ্র $I_{1}$:   $Δ=ΔI_{1}CA+ΔI_{1}AB-ΔI_{1}BC=\frac{1}{2}r_{1}(b+c-a)=r_{1}(s-a)$  ⇒  $r_{1}=\frac{Δ}{s-a}$',
 r'$x=s-a$, $y=s-b$, $z=s-c$ ধরি  ⇒  $a=y+z$, $b=z+x$, $c=x+y$;    $\frac{r_{1}}{r_{2}}=\frac{y}{x}$,  $\frac{r_{1}}{r_{3}}=\frac{z}{x}$',
 r'$(1-\frac{y}{x})(1-\frac{z}{x})=2$  ⇒  $x^{2}-x(y+z)+yz=2x^{2}$  ⇒  $yz=x^{2}+x(y+z)$',
 r'$b^{2}+c^{2}-a^{2}=(x+z)^{2}+(x+y)^{2}-(y+z)^{2}=2x^{2}+2x(y+z)-2yz=0$   ⇒   $A=90°$   ⇒   $[[(a)]]$'])

X(6, r'ABC ত্রিভুজে প্রমাণ কর যে, sin $\frac{A}{2}$ = $\sqrt{\frac{(s-b)(s-c)}{bc}}$, cos $\frac{A}{2}$ = $\sqrt{\frac{s(s-a)}{bc}}$ এবং tan $\frac{A}{2}$ = $\sqrt{\frac{(s-b)(s-c)}{s(s-a)}}$', '', [
 r'$2sin^{2}\frac{A}{2}=1-cosA=\frac{2(s-b)(s-c)}{bc}$   (আগের উদাহরণ থেকে)',
 r'$0<\frac{A}{2}<90°$ বলে $sin\frac{A}{2}>0$   ⇒   $[[sin\frac{A}{2}=\sqrt{\frac{(s-b)(s-c)}{bc}}]]$',
 r'$2cos^{2}\frac{A}{2}=1+cosA=\frac{2s(s-a)}{bc}$   ⇒   $[[cos\frac{A}{2}=\sqrt{\frac{s(s-a)}{bc}}]]$',
 r'$tan\frac{A}{2}=\frac{sin\frac{A}{2}}{cos\frac{A}{2}}=\sqrt{\frac{(s-b)(s-c)}{bc}·\frac{bc}{s(s-a)}}=[[\sqrt{\frac{(s-b)(s-c)}{s(s-a)}}]]$'])

X(12, r'ABC ত্রিভুজে প্রমাণ কর যে, sin A + sin B + sin C = $\frac{s}{R}$', 'ব. বো. ০৫; মা. বো. ০০', [
 r'বামপক্ষ $=\frac{a}{2R}+\frac{b}{2R}+\frac{c}{2R}=\frac{a+b+c}{2R}=\frac{2s}{2R}=[[\frac{s}{R}]]=$ ডানপক্ষ'])

X(31, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{1}{a}$ sin A + $\frac{1}{b}$ sin B + $\frac{1}{c}$ sin C = $\frac{6Δ}{abc}$', "BUET'95-96", [
 r'$\frac{sinA}{a}=\frac{sinB}{b}=\frac{sinC}{c}=\frac{1}{2R}$   ⇒   বামপক্ষ $=\frac{3}{2R}$',
 r'$R=\frac{abc}{4Δ}$   ⇒   $\frac{3}{2R}=\frac{3·4Δ}{2abc}=[[\frac{6Δ}{abc}]]=$ ডানপক্ষ'])

D += [('C', '১৪.২  সাইন সূত্র বসিয়ে প্রমাণ ($a=2RsinA$)')]

X(10, r'ABC ত্রিভুজে প্রমাণ কর যে, (b − c) sin A + (c − a) sin B + (a − b) sin C = 0', '', [
 r'বামপক্ষ $=2R[(sinB-sinC)sinA+(sinC-sinA)sinB+(sinA-sinB)sinC]$',
 r'$=2R[sinA sinB-sinA sinC+sinB sinC-sinA sinB+sinA sinC-sinB sinC]=[[0]]$'])

X(18, r'ABC ত্রিভুজে প্রমাণ কর যে, a(sin B − sin C) + b(sin C − sin A) + c(sin A − sin B) = 0', '', [
 r'বামপক্ষ $=2R[sinA(sinB-sinC)+sinB(sinC-sinA)+sinC(sinA-sinB)]$',
 r'$=2R[sinA sinB-sinA sinC+sinB sinC-sinA sinB+sinA sinC-sinB sinC]=[[0]]$'])

X(9, r'ABC ত্রিভুজে প্রমাণ কর যে, a sin(B − C) + b sin(C − A) + c sin(A − B) = 0', 'মা. বো. ০৫', [
 r'$a sin(B-C)=2RsinA sin(B-C)=2Rsin(B+C)sin(B-C)$   [$sinA=sin(π-A)=sin(B+C)$]',
 r'$sin(B+C)sin(B-C)=sin^{2}B-sin^{2}C$   ⇒   $a sin(B-C)=2R(sin^{2}B-sin^{2}C)$',
 r'বামপক্ষ $=2R[(sin^{2}B-sin^{2}C)+(sin^{2}C-sin^{2}A)+(sin^{2}A-sin^{2}B)]=[[0]]$'])

X(27, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{a^{2}sin(B-C)}{sinA}$ + $\frac{b^{2}sin(C-A)}{sinB}$ + $\frac{c^{2}sin(A-B)}{sinC}$ = 0', '', [
 r'$\frac{a^{2}sin(B-C)}{sinA}=\frac{4R^{2}sin^{2}A sin(B-C)}{sinA}=4R^{2}sin(B+C)sin(B-C)=4R^{2}(sin^{2}B-sin^{2}C)$',
 r'বামপক্ষ $=4R^{2}[(sin^{2}B-sin^{2}C)+(sin^{2}C-sin^{2}A)+(sin^{2}A-sin^{2}B)]=[[0]]$'])

X(30, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{a^{2}sin(B-C)}{sinB+sinC}$ + $\frac{b^{2}sin(C-A)}{sinC+sinA}$ + $\frac{c^{2}sin(A-B)}{sinA+sinB}$ = 0', '', [
 r'$a^{2}sin(B-C)=4R^{2}sinA·sin(B+C)sin(B-C)=4R^{2}sinA(sinB+sinC)(sinB-sinC)$',
 r'⇒   $\frac{a^{2}sin(B-C)}{sinB+sinC}=4R^{2}sinA(sinB-sinC)$',
 r'বামপক্ষ $=4R^{2}[sinA(sinB-sinC)+sinB(sinC-sinA)+sinC(sinA-sinB)]=[[0]]$'])

X(14, r'ABC ত্রিভুজে প্রমাণ কর যে, (b² − c²) sin²A + (c² − a²) sin²B + (a² − b²) sin²C = 0', '', [
 r'$x=sin^{2}A$, $y=sin^{2}B$, $z=sin^{2}C$ ধরি;    $b^{2}-c^{2}=4R^{2}(y-z)$ ইত্যাদি',
 r'বামপক্ষ $=4R^{2}[(y-z)x+(z-x)y+(x-y)z]=4R^{2}[xy-xz+yz-xy+xz-yz]=[[0]]$'])

X(28, r'ABC ত্রিভুজে প্রমাণ কর যে, a²(sin²B − sin²C) + b²(sin²C − sin²A) + c²(sin²A − sin²B) = 0', "RUET'06-07; চ. বো. ০৪, ০০; য. বো. ০৪", [
 r'$x=sin^{2}A$, $y=sin^{2}B$, $z=sin^{2}C$;    $a^{2}=4R^{2}x$ ইত্যাদি',
 r'বামপক্ষ $=4R^{2}[x(y-z)+y(z-x)+z(x-y)]=4R^{2}[xy-xz+yz-xy+xz-yz]=[[0]]$'])

X(22, r'ABC ত্রিভুজে প্রমাণ কর যে, a²(cos²B − cos²C) + b²(cos²C − cos²A) + c²(cos²A − cos²B) = 0', 'রা. বো. ০৭, ০২; য. বো. ১২, ০৭', [
 r'$cos^{2}B-cos^{2}C=(1-sin^{2}B)-(1-sin^{2}C)=-(sin^{2}B-sin^{2}C)$ ইত্যাদি',
 r'বামপক্ষ $=-[a^{2}(sin^{2}B-sin^{2}C)+b^{2}(sin^{2}C-sin^{2}A)+c^{2}(sin^{2}A-sin^{2}B)]=-0=[[0]]$   (আগের উদাহরণ)'])

X(19, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{a^{2}-b^{2}}{2}$·$\frac{sinA sinB}{sin(A-B)}$ = Δ', '', [
 r'$a^{2}-b^{2}=4R^{2}(sin^{2}A-sin^{2}B)=4R^{2}sin(A+B)sin(A-B)=4R^{2}sinC sin(A-B)$',
 r'বামপক্ষ $=\frac{4R^{2}sinC sin(A-B)}{2}·\frac{sinA sinB}{sin(A-B)}=2R^{2}sinA sinB sinC$',
 r'$Δ=\frac{1}{2}ab sinC=\frac{1}{2}(2RsinA)(2RsinB)sinC=2R^{2}sinA sinB sinC$   ⇒   বামপক্ষ $=[[Δ]]$'])

X(7, r'ABC ত্রিভুজে প্রমাণ কর যে, b² sin 2C + c² sin 2B = 4Δ', '', [
 r'বামপক্ষ $=4R^{2}sin^{2}B·2sinC cosC+4R^{2}sin^{2}C·2sinB cosB$',
 r'$=8R^{2}sinB sinC(sinB cosC+cosB sinC)=8R^{2}sinB sinC sin(B+C)=8R^{2}sinA sinB sinC$',
 r'$Δ=2R^{2}sinA sinB sinC$   ⇒   বামপক্ষ $=[[4Δ]]$'])

D += [('C', '১৪.৩  অভিক্ষেপ সূত্র দিয়ে প্রমাণ')]

X(11, r'ABC ত্রিভুজে প্রমাণ কর যে, (b + c) cos A + (c + a) cos B + (a + b) cos C = a + b + c', 'রা. বো. ১৪; সি. বো. ০৭, ০৩; ব. বো. ০৫', [
 r'বামপক্ষ $=(b cosC+c cosB)+(c cosA+a cosC)+(a cosB+b cosA)$   (একই বাহুর পদগুলো জোড়া করে)',
 r'অভিক্ষেপ সূত্রে প্রতিটি বন্ধনী $=a$, $b$, $c$   ⇒   বামপক্ষ $=[[a+b+c]]$'])

X(15, r'ABC ত্রিভুজে প্রমাণ কর যে, a(cos B + cos C) = 2(b + c) sin²$\frac{A}{2}$', 'ঢা. বো. ০৮, ২৩; কু. বো. ২২; ব. বো. ১৩; চ. বো. ১৩, ০৯; ব. বো. ০৪; সি. বো. ১৪, ০৮', [
 r'$c=a cosB+b cosA$  ⇒  $a cosB=c-b cosA$;      $b=a cosC+c cosA$  ⇒  $a cosC=b-c cosA$',
 r'বামপক্ষ $=(c-b cosA)+(b-c cosA)=(b+c)(1-cosA)=(b+c)·2sin^{2}\frac{A}{2}=[[2(b+c)sin^{2}\frac{A}{2}]]$'])

X(16, r'ABC ত্রিভুজে প্রমাণ কর যে, a(cos C − cos B) = 2(b − c) cos²$\frac{A}{2}$', 'ব. বো. ১৫; ঢা. বো. ১১; সি. বো. ১২, ১০; দি. বো. ১০; রা. বো. ০৯; য. বো. ০৪', [
 r'আগের মতো $a cosC=b-c cosA$,   $a cosB=c-b cosA$',
 r'বামপক্ষ $=(b-c cosA)-(c-b cosA)=(b-c)(1+cosA)=(b-c)·2cos^{2}\frac{A}{2}=[[2(b-c)cos^{2}\frac{A}{2}]]$'])

X(17, r'ABC ত্রিভুজে প্রমাণ কর যে, c² = (a − b)²cos²$\frac{C}{2}$ + (a + b)²sin²$\frac{C}{2}$', 'কু. বো. ০৯', [
 r'ডানপক্ষ $=(a^{2}+b^{2})(cos^{2}\frac{C}{2}+sin^{2}\frac{C}{2})-2ab(cos^{2}\frac{C}{2}-sin^{2}\frac{C}{2})$',
 r'$=a^{2}+b^{2}-2ab cosC=[[c^{2}]]=$ বামপক্ষ   (কোসাইন সূত্র)'])

X(13, r'ABC ত্রিভুজে প্রমাণ কর যে, a³ cos(B − C) + b³ cos(C − A) + c³ cos(A − B) = 3abc', 'য. বো. ২৩', [
 r'$a cos(B-C)=2Rsin(B+C)cos(B-C)=R(sin2B+sin2C)=2RsinB cosB+2RsinC cosC=b cosB+c cosC$',
 r'⇒   $a^{3}cos(B-C)=a^{2}b cosB+a^{2}c cosC$;   একইভাবে $b^{3}cos(C-A)=b^{2}c cosC+b^{2}a cosA$,  $c^{3}cos(A-B)=c^{2}a cosA+c^{2}b cosB$',
 r'বামপক্ষ $=ab(a cosB+b cosA)+bc(b cosC+c cosB)+ca(c cosA+a cosC)$',
 r'$=ab·c+bc·a+ca·b=[[3abc]]$   (অভিক্ষেপ সূত্র)'])

X(32, r'ABC ত্রিভুজে প্রমাণ কর যে, (i) a sin($\frac{A}{2}$ + B) = (b + c) sin $\frac{A}{2}$  (ii) a sin($\frac{A}{2}$ + C) = (b + c) sin $\frac{A}{2}$', "RUET'07-08; চ. বো. ১১; সি. বো. ২২; ঢা. বো. ১০, ১১; য. বো. ১০", [
 r'$b+c=2R(sinB+sinC)=4Rsin\frac{B+C}{2}cos\frac{B-C}{2}=4Rcos\frac{A}{2}cos\frac{B-C}{2}$',
 r'ডানপক্ষ $=4Rsin\frac{A}{2}cos\frac{A}{2}cos\frac{B-C}{2}=2RsinA cos\frac{B-C}{2}=a cos\frac{B-C}{2}$',
 r'(i)  $\frac{A}{2}+B=\frac{π-B-C}{2}+B=\frac{π}{2}+\frac{B-C}{2}$   ⇒   $sin(\frac{A}{2}+B)=cos\frac{B-C}{2}$   ⇒   বামপক্ষ $=[[a cos\frac{B-C}{2}]]$',
 r'(ii)  $\frac{A}{2}+C=\frac{π}{2}+\frac{C-B}{2}$   ⇒   $sin(\frac{A}{2}+C)=cos\frac{C-B}{2}=cos\frac{B-C}{2}$   ⇒   একই ফল'])

D += [('C', '১৪.৪  অর্ধকোণের যোগ-বিয়োগ সূত্র ($sin\\frac{A}{2}=cos\\frac{B+C}{2}$)')]

X(20, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{b-c}{a}$ cos $\frac{A}{2}$ = sin $\frac{B-C}{2}$', 'ব. বো. ২২; চ. বো. ১৯; ঢা. বো. ০৬; কু. বো. ১৩, ০৭; দি. বো. ০৯', [
 r'$\frac{b-c}{a}=\frac{sinB-sinC}{sinA}=\frac{2cos\frac{B+C}{2}sin\frac{B-C}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}=\frac{sin\frac{A}{2}sin\frac{B-C}{2}}{sin\frac{A}{2}cos\frac{A}{2}}=\frac{sin\frac{B-C}{2}}{cos\frac{A}{2}}$',
 r'⇒   বামপক্ষ $=\frac{sin\frac{B-C}{2}}{cos\frac{A}{2}}·cos\frac{A}{2}=[[sin\frac{B-C}{2}]]$'])

X(21, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{b+c}{a}$ sin $\frac{A}{2}$ = cos $\frac{B-C}{2}$', 'চ. বো. ১৩; য. বো. ১৩, ১০; ঢা. বো. ১২, ০২; ব. বো. ০৩; মা. বো. ১১', [
 r'$\frac{b+c}{a}=\frac{sinB+sinC}{sinA}=\frac{2sin\frac{B+C}{2}cos\frac{B-C}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}=\frac{cos\frac{A}{2}cos\frac{B-C}{2}}{sin\frac{A}{2}cos\frac{A}{2}}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$',
 r'⇒   বামপক্ষ $=[[cos\frac{B-C}{2}]]$'])

X(23, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{b-c}{b+c}$ = tan $\frac{B-C}{2}$ tan $\frac{A}{2}$', 'কু. বো. ০৮, ০৩, ২৩; ঢা. বো. ২২, ০৩; রা. বো. ১০; ব. বো. ০১; সি. বো. ০৮; চ. বো. ০৫', [
 r'$\frac{b-c}{b+c}=\frac{sinB-sinC}{sinB+sinC}=\frac{2cos\frac{B+C}{2}sin\frac{B-C}{2}}{2sin\frac{B+C}{2}cos\frac{B-C}{2}}=cot\frac{B+C}{2}tan\frac{B-C}{2}$',
 r'$cot\frac{B+C}{2}=cot(90°-\frac{A}{2})=tan\frac{A}{2}$   ⇒   বামপক্ষ $=[[tan\frac{B-C}{2}tan\frac{A}{2}]]$'])

X(24, r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $\frac{a-b}{a+b}=tan(\frac{A-B}{2}) tan(\frac{C}{2})$।', '', [
 r'$\frac{a-b}{a+b}=\frac{sinA-sinB}{sinA+sinB}=\frac{2cos\frac{A+B}{2}sin\frac{A-B}{2}}{2sin\frac{A+B}{2}cos\frac{A-B}{2}}=cot\frac{A+B}{2}tan\frac{A-B}{2}$',
 r'$cot\frac{A+B}{2}=cot(90°-\frac{C}{2})=tan\frac{C}{2}$   ⇒   বামপক্ষ $=[[tan\frac{A-B}{2}tan\frac{C}{2}]]$'])

X(25, r'ABC ত্রিভুজে প্রমাণ কর যে, (b − c) cot $\frac{A}{2}$ + (c − a) cot $\frac{B}{2}$ + (a − b) cot $\frac{C}{2}$ = 0', 'মা. বো. ০১', [
 r'$b-c=2R(sinB-sinC)=4Rcos\frac{B+C}{2}sin\frac{B-C}{2}=4Rsin\frac{A}{2}sin\frac{B-C}{2}$',
 r'$(b-c)cot\frac{A}{2}=4Rcos\frac{A}{2}sin\frac{B-C}{2}=4Rsin\frac{B+C}{2}sin\frac{B-C}{2}=2R(cosC-cosB)$',
 r'বামপক্ষ $=2R[(cosC-cosB)+(cosA-cosC)+(cosB-cosA)]=[[0]]$'])

X(33, r'ABC ত্রিভুজে প্রমাণ কর যে, a sin $\frac{A}{2}$ sin $\frac{B-C}{2}$ + b sin $\frac{B}{2}$ sin $\frac{C-A}{2}$ + c sin $\frac{C}{2}$ sin $\frac{A-B}{2}$ = 0', 'রা. বো. ০৫', [
 r'$sin\frac{A}{2}sin\frac{B-C}{2}=cos\frac{B+C}{2}sin\frac{B-C}{2}=\frac{1}{2}(sinB-sinC)$   [$2cosX sinY=sin(X+Y)-sin(X-Y)$]',
 r'⇒   প্রথম পদ $=\frac{1}{2}a(sinB-sinC)=RsinA(sinB-sinC)$',
 r'বামপক্ষ $=R[sinA(sinB-sinC)+sinB(sinC-sinA)+sinC(sinA-sinB)]=[[0]]$'])

D += [('C', '১৪.৫  অর্ধপরিসীমা s ও কোসাইন সূত্র দিয়ে প্রমাণ')]

X(29, r'ABC ত্রিভুজে প্রমাণ কর যে, bc cos²$\frac{A}{2}$ + ca cos²$\frac{B}{2}$ + ab cos²$\frac{C}{2}$ = s²', "BUET'00-01; RUET'03-04", [
 r'$cos^{2}\frac{A}{2}=\frac{s(s-a)}{bc}$   ⇒   $bc cos^{2}\frac{A}{2}=s(s-a)$;   একইভাবে $s(s-b)$, $s(s-c)$',
 r'বামপক্ষ $=s[3s-(a+b+c)]=s(3s-2s)=[[s^{2}]]$'])

X(35, r'যেকোনো ত্রিভুজ $ABC$ এর জন্য প্রমাণ কর যে, $(\frac{1}{a})cos^{2}(\frac{A}{2})+(\frac{1}{b})cos^{2}(\frac{B}{2})+(\frac{1}{c})cos^{2}(\frac{C}{2})=\frac{s^{2}}{abc}$।', "BUET'00-01; RUET'03-04", [
 r'$\frac{1}{a}cos^{2}\frac{A}{2}=\frac{s(s-a)}{abc}$;   একইভাবে $\frac{s(s-b)}{abc}$, $\frac{s(s-c)}{abc}$',
 r'বামপক্ষ $=\frac{s(3s-2s)}{abc}=[[\frac{s^{2}}{abc}]]$'])

X(34, r'$ΔABC$ এ দেখাও যে, $(a+b+c)(tan(\frac{A}{2})+tan(\frac{B}{2}))=2c cot(\frac{C}{2})$।', '', [
 r'$tan\frac{A}{2}+tan\frac{B}{2}=\sqrt{\frac{(s-b)(s-c)}{s(s-a)}}+\sqrt{\frac{(s-a)(s-c)}{s(s-b)}}=\sqrt{\frac{s-c}{s}}·\frac{(s-b)+(s-a)}{\sqrt{(s-a)(s-b)}}$',
 r'$(s-a)+(s-b)=2s-a-b=c$   ⇒   $=\frac{c}{s}\sqrt{\frac{s(s-c)}{(s-a)(s-b)}}=\frac{c}{s}cot\frac{C}{2}$',
 r'বামপক্ষ $=2s·\frac{c}{s}cot\frac{C}{2}=[[2c cot\frac{C}{2}]]$'])

X(8, r'ABC ত্রিভুজে প্রমাণ কর যে, 4Δ(cot A + cot B + cot C) = a² + b² + c²', '', [
 r'$cotA=\frac{cosA}{sinA}=\frac{b^{2}+c^{2}-a^{2}}{2bc}·\frac{bc}{2Δ}=\frac{b^{2}+c^{2}-a^{2}}{4Δ}$   [$sinA=\frac{2Δ}{bc}$]',
 r'$cotA+cotB+cotC=\frac{(b^{2}+c^{2}-a^{2})+(c^{2}+a^{2}-b^{2})+(a^{2}+b^{2}-c^{2})}{4Δ}=\frac{a^{2}+b^{2}+c^{2}}{4Δ}$',
 r'⇒   $4Δ(cotA+cotB+cotC)=[[a^{2}+b^{2}+c^{2}]]$'])

X(26, r'ABC ত্রিভুজে প্রমাণ কর যে, $\frac{b^{2}-c^{2}}{a^{2}}$ sin 2A + $\frac{c^{2}-a^{2}}{b^{2}}$ sin 2B + $\frac{a^{2}-b^{2}}{c^{2}}$ sin 2C = 0', '', [
 r'$sin2A=2sinA cosA=2·\frac{a}{2R}·\frac{b^{2}+c^{2}-a^{2}}{2bc}$   ⇒   প্রথম পদ $=\frac{(b^{2}-c^{2})(b^{2}+c^{2}-a^{2})}{2Rabc}$',
 r'লবের যোগফল $=Σ(b^{2}-c^{2})(b^{2}+c^{2})-Σa^{2}(b^{2}-c^{2})=Σ(b^{4}-c^{4})-Σa^{2}(b^{2}-c^{2})$',
 r'$Σ(b^{4}-c^{4})=(b^{4}-c^{4})+(c^{4}-a^{4})+(a^{4}-b^{4})=0$;   $Σa^{2}(b^{2}-c^{2})=a^{2}b^{2}-a^{2}c^{2}+b^{2}c^{2}-b^{2}a^{2}+c^{2}a^{2}-c^{2}b^{2}=0$',
 r'⇒   বামপক্ষ $=[[0]]$'])

D += [('C', '১৪.৬  শর্তসাপেক্ষ প্রমাণ')]

X(36, r'ABC ত্রিভুজে a⁴ + b⁴ + c⁴ = 2c²(a² + b²) হলে দেখাও যে, C = 45° অথবা 135°', 'দি. বো. ১২; ঢা. বো. ১৪, ১১, ০৬; য. বো. ১১, ০৬, ০১; রা. বো. ১৪, ১০, ০৪; কু. বো. ২৩, ০৮, ০৬, ০৫; ব. বো. ২৩, ০৮; চ. বো. ১৫, ১৪, ০৩; সি. বো. ০২; মা. বো. ১২, ১১', [
 r'$(a^{2}+b^{2}-c^{2})^{2}=a^{4}+b^{4}+c^{4}+2a^{2}b^{2}-2c^{2}(a^{2}+b^{2})=2c^{2}(a^{2}+b^{2})+2a^{2}b^{2}-2c^{2}(a^{2}+b^{2})=2a^{2}b^{2}$',
 r'$a^{2}+b^{2}-c^{2}=±\sqrt{2}ab$   ⇒   $cosC=\frac{a^{2}+b^{2}-c^{2}}{2ab}=±\frac{1}{\sqrt{2}}$   ⇒   $[[C=45°]]$ অথবা $[[135°]]$'])

X(38, r'ABC ত্রিভুজে A = 15° হলে প্রমাণ কর যে, b⁴ + c⁴ + a⁴ − $\sqrt{3}$b²c² = 2a²(b² + c²)', 'সি. বো. ২৫', [
 r'$b^{2}+c^{2}-a^{2}=2bc cos15°$   ⇒   $(b^{2}+c^{2}-a^{2})^{2}=4b^{2}c^{2}cos^{2}15°=2b^{2}c^{2}(1+cos30°)=2b^{2}c^{2}+\sqrt{3}b^{2}c^{2}$',
 r'বামে বিস্তার:  $a^{4}+b^{4}+c^{4}+2b^{2}c^{2}-2a^{2}b^{2}-2a^{2}c^{2}=2b^{2}c^{2}+\sqrt{3}b^{2}c^{2}$',
 r'⇒   $[[b^{4}+c^{4}+a^{4}-\sqrt{3}b^{2}c^{2}=2a^{2}(b^{2}+c^{2})]]$'])

X(37, r'ABC ত্রিভুজে A = 60° হলে দেখাও যে, b + c = 2a cos $\frac{B-C}{2}$', 'দি. বো. ২৫; ম. বো. ২৩, ২২; য. বো. ২৫; কু. বো. ১১; ঢা. বো. ১০; সি. বো. ১০, ০১; রা. বো. ০৯; ব. বো. ১৪, ০৯', [
 r'$b+c=2R(sinB+sinC)=4Rsin\frac{B+C}{2}cos\frac{B-C}{2}=4Rcos\frac{A}{2}cos\frac{B-C}{2}=4R·\frac{\sqrt{3}}{2}cos\frac{B-C}{2}$',
 r'$2a cos\frac{B-C}{2}=4RsinA cos\frac{B-C}{2}=4R·\frac{\sqrt{3}}{2}cos\frac{B-C}{2}$   ⇒   $[[b+c=2a cos\frac{B-C}{2}]]$'])

X(39, r'ΔABC এর C = 60° হলে দেখাও যে, $\frac{1}{a+c}$ + $\frac{1}{b+c}$ = $\frac{3}{a+b+c}$', '', [
 r'$C=60°$  ⇒  $c^{2}=a^{2}+b^{2}-2ab cos60°=a^{2}+b^{2}-ab$',
 r'দেখাতে হবে:  $(a+b+2c)(a+b+c)=3(a+c)(b+c)$',
 r'বাম $=(a+b)^{2}+3c(a+b)+2c^{2}$;     ডান $=3ab+3c(a+b)+3c^{2}$',
 r'বাম $-$ ডান $=a^{2}+b^{2}-ab-c^{2}=0$   ⇒   $[[\frac{1}{a+c}+\frac{1}{b+c}=\frac{3}{a+b+c}]]$'])

X(40, r'ABC ত্রিভুজে $\frac{1}{a+c}$ + $\frac{1}{b+c}$ = $\frac{3}{a+b+c}$ হলে দেখাও যে, C = 60°', 'ঢা. বো. ১২, ০৫; সি. বো. ১২, ০৮, ০৪; চ. বো. ১৬, ১৩, ১১; ব. বো. ১১; কু. বো. ১৪, ০৭; রা. বো. ১৬, ০৬; মা. বো. ১২, ১০', [
 r'$\frac{a+b+2c}{(a+c)(b+c)}=\frac{3}{a+b+c}$   ⇒   $(a+b)^{2}+3c(a+b)+2c^{2}=3ab+3c(a+b)+3c^{2}$',
 r'⇒   $a^{2}+b^{2}-c^{2}=ab$   ⇒   $cosC=\frac{ab}{2ab}=\frac{1}{2}$   ⇒   $[[C=60°]]$'])

X(41, r'$ΔABC$ তে $cosA=sinB-cosC$ হলে দেখাও যে, ত্রিভুজটি সমকোণী।', "BUET'05-06, 04-05", [
 r'$cosA+cosC=sinB$   ⇒   $2cos\frac{A+C}{2}cos\frac{A-C}{2}=2sin\frac{B}{2}cos\frac{B}{2}$',
 r'$cos\frac{A+C}{2}=sin\frac{B}{2}≠0$   ⇒   $cos\frac{A-C}{2}=cos\frac{B}{2}$   ⇒   $\frac{A-C}{2}=±\frac{B}{2}$',
 r'$A=B+C$  ⇒  $A=90°$;    অথবা  $C=A+B$  ⇒  $C=90°$   ⇒   **ত্রিভুজটি সমকোণী**'])

M(4, r'$ΔABC$ এ $cosB=sinC-cosA$ হলে কোন সম্পর্ক সঠিক?   (a) $A+B=-C$   (b) $A+B=\frac{π}{2}$   (c) $B+C=\frac{π}{2}$   (d) $C+A=\frac{π}{2}$', "SUST'25-26", [
 r'$cosA+cosB=sinC$   ⇒   ঠিক উপরের মতো  $cos\frac{A-B}{2}=cos\frac{C}{2}$   ⇒   $A=B+C$ অথবা $B=C+A$',
 r'$A=90°$  ⇒  $B+C=\frac{π}{2}$;    $B=90°$  ⇒  $C+A=\frac{π}{2}$   ⇒   $[[(c)]]$ ও $[[(d)]]$'])

M(5, r'$A+B+C=π$ এবং $cosA+cosB=sinC$ হলে $B$ কোণের মান হলো—   (a) $\frac{π}{3}$   (b) $\frac{π}{6}$   (c) $\frac{π}{4}$   (d) $\frac{π}{2}$   (e) $\frac{2π}{3}$', "KUET'13-14", [
 r'আগের MCQ এর মতো  $A=\frac{π}{2}$ অথবা $B=\frac{π}{2}$;   বিকল্পে আছে $B=\frac{π}{2}$   ⇒   $[[(d)]]$'])

X(42, r'ABC ত্রিভুজে a², b², c² সমান্তর প্রগমনভুক্ত হলে প্রমাণ কর যে, cot A, cot B, cot C সমান্তর প্রগমনভুক্ত।', '', [
 r'শর্ত: $2b^{2}=a^{2}+c^{2}$;    $cotA=\frac{b^{2}+c^{2}-a^{2}}{4Δ}$ ইত্যাদি (১৪.৫ অংশের প্রমাণ)',
 r'$cotA+cotC=\frac{(b^{2}+c^{2}-a^{2})+(a^{2}+b^{2}-c^{2})}{4Δ}=\frac{2b^{2}}{4Δ}$',
 r'$2cotB=\frac{2(c^{2}+a^{2}-b^{2})}{4Δ}=\frac{2(2b^{2}-b^{2})}{4Δ}=\frac{2b^{2}}{4Δ}$   ⇒   $2cotB=cotA+cotC$   ⇒   **সমান্তর প্রগমনভুক্ত**'])

X(43, r'কোনো ত্রিভুজের বাহুগুলি সমান্তর প্রগমন ভুক্ত হলে দেখাও যে, $cot(\frac{A}{2}), cot(\frac{B}{2})$ ও $cot(\frac{C}{2})$ সমান্তর প্রগমন ভুক্ত।', '', [
 r'শর্ত: $2b=a+c$;    $cot\frac{A}{2}=\sqrt{\frac{s(s-a)}{(s-b)(s-c)}}=\frac{s(s-a)}{\sqrt{s(s-a)(s-b)(s-c)}}=\frac{s(s-a)}{Δ}$',
 r'$cot\frac{A}{2}+cot\frac{C}{2}=\frac{s(2s-a-c)}{Δ}=\frac{sb}{Δ}$;      $2cot\frac{B}{2}=\frac{2s(s-b)}{Δ}=\frac{s(a+c-b)}{Δ}=\frac{s(2b-b)}{Δ}=\frac{sb}{Δ}$',
 r'⇒   $2cot\frac{B}{2}=cot\frac{A}{2}+cot\frac{C}{2}$   ⇒   **সমান্তর প্রগমনভুক্ত**'])

X(44, r'কোনো ত্রিভুজের যেকোনো দুইটি কোণের কোসাইন তাদের বিপরীত বাহুর সাথে ব্যস্তভেদে অন্বিত হলে দেখাও যে, ত্রিভুজটি সমদ্বিবাহু অথবা সমকোণী।', "BUET'15-16", [
 r'$cosA∝\frac{1}{a}$, $cosB∝\frac{1}{b}$   ⇒   $a cosA=b cosB$   ⇒   $2RsinA cosA=2RsinB cosB$   ⇒   $sin2A=sin2B$',
 r'$2A=2B$  ⇒  $A=B$  (সমদ্বিবাহু);     অথবা  $2A=π-2B$  ⇒  $A+B=\frac{π}{2}$, $C=90°$  (সমকোণী)'])

X(1, r'যদি কোনো ত্রিভুজের যেকোনো দুইটি কোণের কোসাইন তাদের বিপরীত বাহুর সাথে ব্যস্তানুপাতিক হয় এবং বৃহত্তম কোণ ক্ষুদ্রতম কোণের দ্বিগুণ হয়, তবে ত্রিভুজের বৃহত্তম কোণটি নির্ণয় কর।', "BUET'15-16", [
 r'আগের উদাহরণ থেকে ত্রিভুজটি সমদ্বিবাহু অথবা সমকোণী।   ক্ষুদ্রতম কোণ $θ$, বৃহত্তম $2θ$',
 r'সমকোণী:  $2θ=90°$ ⇒ $θ=45°$, কোণগুলো $45°, 45°, 90°$   ⇒   বৃহত্তম $90°$',
 r'সমদ্বিবাহু, সমান দুটি কোণ ক্ষুদ্রতম:  $θ+θ+2θ=180°$ ⇒ $θ=45°$ ⇒ বৃহত্তম $90°$',
 r'সমদ্বিবাহু, সমান দুটি কোণ বৃহত্তম:  $θ+2θ+2θ=180°$ ⇒ $θ=36°$ ⇒ বৃহত্তম $72°$',
 r'⇒   বৃহত্তম কোণ $[[90°]]$ অথবা $[[72°]]$'])

X(46, r'∆ABC তে $\frac{b+c}{11}$ = $\frac{c+a}{12}$ = $\frac{a+b}{13}$ হলে প্রমাণ কর যে, $\frac{cosA}{7}$ = $\frac{cosB}{19}$ = $\frac{cosC}{25}$', '', [
 r'প্রতিটি $=t$ ধরি:  $b+c=11t$, $c+a=12t$, $a+b=13t$   ⇒   $2(a+b+c)=36t$  ⇒  $a+b+c=18t$',
 r'$a=18t-11t=7t$,   $b=6t$,   $c=5t$',
 r'$cosA=\frac{36+25-49}{2·6·5}=\frac{12}{60}=\frac{1}{5}$;    $cosB=\frac{49+25-36}{2·7·5}=\frac{38}{70}=\frac{19}{35}$;    $cosC=\frac{49+36-25}{2·7·6}=\frac{60}{84}=\frac{5}{7}$',
 r'$\frac{cosA}{7}=\frac{1}{35}$,   $\frac{cosB}{19}=\frac{1}{35}$,   $\frac{cosC}{25}=\frac{5}{175}=\frac{1}{35}$   ⇒   $[[\frac{cosA}{7}=\frac{cosB}{19}=\frac{cosC}{25}]]$'])

X(45, r'$\frac{cosA}{7}=\frac{cosB}{19}=\frac{cosC}{25}$ হলে প্রমাণ কর যে, $\frac{b+c}{11}=\frac{c+a}{12}=\frac{a+b}{13}$।', '', [
 r'$A+B+C=π$ হলে:  $cos^{2}A+cos^{2}B=1+\frac{1}{2}(cos2A+cos2B)=1+cos(A+B)cos(A-B)=1-cosC cos(A-B)$',
 r'$cos^{2}A+cos^{2}B+cos^{2}C=1-cosC[cos(A-B)+cos(A+B)]=1-2cosA cosB cosC$',
 r'$cosA=7k$, $cosB=19k$, $cosC=25k$ বসিয়ে:  $1035k^{2}+6650k^{3}=1$',
 r'$k=\frac{1}{35}$:  $\frac{1035}{1225}+\frac{190}{1225}=1$ ✓।   $k>0$ এ বামপক্ষ ক্রমবর্ধমান, তাই একমাত্র ধনাত্মক মূল; $k<0$ হলে তিন কোণই স্থূল, অসম্ভব',
 r'$cosA=\frac{1}{5}$, $cosB=\frac{19}{35}$, $cosC=\frac{5}{7}$   ⇒   $sinA=\frac{2\sqrt{6}}{5}$, $sinB=\frac{12\sqrt{6}}{35}$, $sinC=\frac{2\sqrt{6}}{7}$',
 r'$a:b:c=sinA:sinB:sinC=\frac{14}{35}:\frac{12}{35}:\frac{10}{35}=7:6:5$   ⇒   $a=7t$, $b=6t$, $c=5t$',
 r'$b+c=11t$, $c+a=12t$, $a+b=13t$   ⇒   $[[\frac{b+c}{11}=\frac{c+a}{12}=\frac{a+b}{13}]]$'])

D += [('C', '১৪.৭  বিবিধ MCQ')]

M(9, r'$ΔABC$ তে $sinA cosB=\frac{\sqrt{2}-1}{\sqrt{2}}$ এবং $sinB cosA=\frac{1}{\sqrt{2}}$ হলে ত্রিভুজটি—   (a) Isosceles   (b) Right angled   (c) Equilateral   (d) Right angled isosceles', "IUT'22-23", [
 r'যোগ:  $sin(A+B)=\frac{\sqrt{2}-1+1}{\sqrt{2}}=1$   ⇒   $A+B=90°$, $C=90°$',
 r'বিয়োগ:  $sin(A-B)=\frac{\sqrt{2}-2}{\sqrt{2}}=1-\sqrt{2}≠0$   ⇒   $A≠B$, সমদ্বিবাহু নয়   ⇒   $[[(b)]]$'])

M(7, r'যদি $cotA cotB+cotB cotC+cotC cotA=1$ হয়, তবে $A+B+C$ এর মান কত?   (a) $\frac{π}{2}$   (b) $π$   (c) $\frac{3π}{2}$   (d) $2π$   (e) $\frac{7π}{2}$', "BUTEX'04-05; KUET'10-11", [
 r'$tanA tanB tanC$ দিয়ে গুণ:   $tanC+tanA+tanB=tanA tanB tanC$',
 r'$tan(A+B+C)=\frac{ΣtanA-tanA tanB tanC}{1-ΣtanA tanB}=0$   ⇒   $A+B+C=nπ$;   ত্রিভুজের প্রসঙ্গে $π$   ⇒   $[[(b)]]$'])

M(1, r'$m(tanx·tany)=n(tanx+tany)$ এবং $tan(x+y)=p$ হলে $tanx tany=$?   (a) $\frac{mp}{n+mp}$   (b) $\frac{np}{m+np}$   (c) $mpn$   (d) None', "BUET'24-25", [
 r'$tanx tany=P$ ধরি  ⇒  $tanx+tany=\frac{mP}{n}$;    $p=\frac{tanx+tany}{1-P}=\frac{mP}{n(1-P)}$',
 r'$np-npP=mP$   ⇒   $P=\frac{np}{m+np}$   ⇒   $[[(b)]]$'])

M(8, r'$cos a+cos b=x$ এবং $sin a+sin b=y$ হলে $tan^{2}(\frac{a-b}{2})=$?   (a) $\frac{2}{x^{2}+y^{2}}$   (b) $\frac{1}{x^{2}-y^{2}}$   (c) $0$   (d) $\frac{4}{x^{2}+y^{2}}-1$', "BUET'22-23; MIST'22-23", [
 r'$x^{2}+y^{2}=2+2(cos a cos b+sin a sin b)=2+2cos(a-b)=4cos^{2}\frac{a-b}{2}$',
 r'$tan^{2}\frac{a-b}{2}=sec^{2}\frac{a-b}{2}-1=\frac{4}{x^{2}+y^{2}}-1$   ⇒   $[[(d)]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন কৌশল'),
('REC', [
 ['অঙ্কের চেহারা', 'কৌশল'],
 ['বাহু ও sin একসাথে, চক্রাকার যোগফল $0$', '$a=2RsinA$ বসিয়ে সব sin এ নিয়ে যাও'],
 ['$a cosB$, $b cosC$ ধরনের পদ', 'অভিক্ষেপ সূত্রে জোড়া মেলাও'],
 ['$\\frac{b-c}{a}$, $\\frac{b+c}{a}$, $\\frac{b-c}{b+c}$', 'sin যোগ-বিয়োগ সূত্র ও $cos\\frac{B+C}{2}=sin\\frac{A}{2}$'],
 ['$cos^{2}\\frac{A}{2}$, $tan\\frac{A}{2}$, $s$', 'অর্ধকোণ সূত্র $\\sqrt{\\frac{s(s-a)}{bc}}$ ইত্যাদি'],
 ['$cotA$ ও $Δ$', '$cotA=\\frac{b^{2}+c^{2}-a^{2}}{4Δ}$'],
 ['বাহুর ঘাতের শর্ত, কোণ বের করা', 'কোসাইন সূত্রে $cosC$ বের করো']]),
]
