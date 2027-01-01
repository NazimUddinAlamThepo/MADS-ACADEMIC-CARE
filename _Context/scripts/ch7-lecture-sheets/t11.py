# -*- coding: utf-8 -*-
START = 11
TITLE = 'Lecture Sheet : A+B+C=π : tan ও cot সম্বলিত অভেদ (টাইপ ১১)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-11']
OUT = 't11'
D = []
SREF = {}


def X(n, q, tag, lines):
    SREF[q] = 'লিখিত %d' % n
    D.append(('X', q, tag, lines))


def M(n, q, tag, lines):
    SREF[q] = 'MCQ %d' % n
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ১১ : A+B+C=π : tan ও cot সম্বলিত অভেদ'),
('C', '১১.১  মূল কৌশল'),
('PRF', None, 0, [
 r'$A+B+C=π$  ⇒  $tan(A+B)=tan(π-C)=-tanC$,      $cot(A+B)=-cotC$',
 r'$A+B+C=\frac{π}{2}$  ⇒  $tan(A+B)=tan(\frac{π}{2}-C)=cotC=\frac{1}{tanC}$',
 r'তারপর $tan(A+B)=\frac{tanA+tanB}{1-tanA tanB}$ লিখে **আড়গুণন** করলেই অভেদ বের হয়']),
('BOX', 0, [
 r'$A+B+C=nπ$:     $[[tanA+tanB+tanC=tanA tanB tanC]]$',
 r'$A+B+C=π$:     $[[cotA cotB+cotB cotC+cotC cotA=1]]$',
 r'$A+B+C=\frac{π}{2}$ (বা $\frac{nπ}{2}$, $n$ বিজোড়):     $[[tanA tanB+tanB tanC+tanC tanA=1]]$']),
('C', '১১.২  tan এর যোগফল = গুণফল'),
]

X(6, 'A + B + C = π হলে প্রমাণ কর যে, tan A + tan B + tan C = tan A tan B tan C', 'কু. বো. ২৩', [
 r'$A+B=π-C$  ⇒  $tan(A+B)=-tanC$   ⇒   $\frac{tanA+tanB}{1-tanA tanB}=-tanC$',
 r'আড়গুণন:   $tanA+tanB=-tanC+tanA tanB tanC$',
 r'⇒   $[[tanA+tanB+tanC=tanA tanB tanC]]$'])

M(1, '$A+B+C=π$ হলে $tanA+tanB+tanC=$?   (a) $tanA tanB tanC$   (b) $0$   (c) $1$   (d) None', '', [
 r'উপরের উদাহরণ থেকে   $[[(a)]]$'])

X(8, 'A + B + C = nπ (n ∈ ℤ) হলে প্রমাণ কর যে, tan A + tan B + tan C = tan A tan B tan C', '', [
 r'$A+B=nπ-C$  ⇒  $tan(A+B)=tan(nπ-C)=-tanC$   (tan এর পর্যায় $π$)',
 r'বাকিটা উদাহরণ ১১.১ এর মতো   ⇒   $[[tanA+tanB+tanC=tanA tanB tanC]]$'])

X(7, 'A + B + C = π হলে প্রমাণ কর যে, tan 2A + tan 2B + tan 2C = tan 2A tan 2B tan 2C', '', [
 r'$2A+2B+2C=2π$, অর্থাৎ $n=2$ ধরে আগের উদাহরণ',
 r'⇒   $[[tan2A+tan2B+tan2C=tan2A tan2B tan2C]]$'])

D += [('C', '১১.৩  cot cot ও tan tan এর যোগফল = 1')]

X(13, 'A + B + C = π হলে প্রমাণ কর যে, cot A cot B + cot B cot C + cot C cot A = 1', "KUET'10-11; RUET'12-13, 05-06; BUET'05-06", [
 r'$cot(A+B)=cot(π-C)=-cotC$   ⇒   $\frac{cotA cotB-1}{cotA+cotB}=-cotC$',
 r'আড়গুণন:   $cotA cotB-1=-cotA cotC-cotB cotC$',
 r'⇒   $[[cotA cotB+cotB cotC+cotC cotA=1]]$'])

M(4, 'A + B + C = π হলে, cot A cot B + cot B cot C + cot C cot A = ?   (a) cot(A + B + C)   (b) cot A cot B cot C   (c) 1   (d) 0', '', [
 r'উপরের উদাহরণ থেকে   $[[(c)]]$'])

X(1, '$ABC$ একটি স্থূলকোণী ত্রিভুজ। প্রমাণ কর যে, $cotA cotB+cotB cotC+cotC cotA=1$।', "BUET'05-06; RUET'12-13", [
 r'যেকোনো ত্রিভুজে $A+B+C=π$ (স্থূলকোণী হলেও);   তাই উদাহরণ ১১.৫ এর প্রমাণই খাটে   ⇒   $[[1]]$'])

X(14, 'A + B + C = π হলে প্রমাণ কর যে, $\\frac{cot B+cot C}{tan B+tan C}$ + $\\frac{cot C+cot A}{tan C+tan A}$ + $\\frac{cot A+cot B}{tan A+tan B}$ = 1', '', [
 r'$cotB+cotC=\frac{1}{tanB}+\frac{1}{tanC}=\frac{tanB+tanC}{tanB tanC}$   ⇒   $\frac{cotB+cotC}{tanB+tanC}=\frac{1}{tanB tanC}=cotB cotC$',
 r'বামপক্ষ $=cotB cotC+cotC cotA+cotA cotB=[[1]]$   (উদাহরণ ১১.৫)'])

X(9, 'A + B + C = $\\frac{π}{2}$ হলে প্রমাণ কর যে, tan B tan C + tan C tan A + tan A tan B = 1', '', [
 r'$tan(A+B)=tan(\frac{π}{2}-C)=cotC$   ⇒   $\frac{tanA+tanB}{1-tanA tanB}=\frac{1}{tanC}$',
 r'আড়গুণন:   $tanA tanC+tanB tanC=1-tanA tanB$   ⇒   $[[tanB tanC+tanC tanA+tanA tanB=1]]$'])

X(10, 'A + B + C = $\\frac{nπ}{2}$ এবং n বিজোড় সংখ্যা হলে প্রমাণ কর যে, tan A tan B + tan B tan C + tan C tan A = 1', "CUET'15-16", [
 r'$n$ বিজোড় ⇒ $n=2k+1$:   $A+B=kπ+\frac{π}{2}-C$   ⇒   $tan(A+B)=tan(\frac{π}{2}-C)=cotC$',
 r'বাকিটা আগের উদাহরণের মতো   ⇒   $[[tanA tanB+tanB tanC+tanC tanA=1]]$'])

M(3, '$A+B+C=\\frac{(2n+1)π}{2} (n∈Z)$ হলে $tanA tanB+tanB tanC+tanC tanA$ এর মান—   (a) $\\frac{\\sqrt{3}}{2}$   (b) $1$   (c) $\\frac{1}{\\sqrt{3}}$   (d) $\\sqrt{3}$', "IUT'19-20; CUET'15-16", [
 r'$2n+1$ বিজোড়, উপরের উদাহরণ   ⇒   $[[(b)]]$'])

X(11, 'A + B + C = π হলে প্রমাণ কর যে, tan $\\frac{B}{2}$ tan $\\frac{C}{2}$ + tan $\\frac{C}{2}$ tan $\\frac{A}{2}$ + tan $\\frac{A}{2}$ tan $\\frac{B}{2}$ = 1', '', [
 r'$\frac{A}{2}+\frac{B}{2}+\frac{C}{2}=\frac{π}{2}$;   উদাহরণ ১১.৯ এ $A, B, C$ এর জায়গায় $\frac{A}{2}, \frac{B}{2}, \frac{C}{2}$',
 r'⇒   $[[tan\frac{B}{2}tan\frac{C}{2}+tan\frac{C}{2}tan\frac{A}{2}+tan\frac{A}{2}tan\frac{B}{2}=1]]$'])

D += [('C', '১১.৪  বীজগাণিতিক শর্ত: x = tanA ধরে নাও')]

X(15, '$x+y+z=xyz$ হলে প্রমাণ কর যে, $\\frac{2x}{1-x^{2}}+\\frac{2y}{1-y^{2}}+\\frac{2z}{1-z^{2}}=(\\frac{2x}{1-x^{2}})·(\\frac{2y}{1-y^{2}})·(\\frac{2z}{1-z^{2}})$।', '', [
 r'ধরি $x=tanA$, $y=tanB$, $z=tanC$।   $tan(A+B+C)=\frac{tanA+tanB+tanC-tanA tanB tanC}{1-(tanA tanB+tanB tanC+tanC tanA)}$',
 r'শর্ত $x+y+z=xyz$ ⇒ লব $=0$ ⇒ $tan(A+B+C)=0$ ⇒ $A+B+C=nπ$',
 r'$\frac{2x}{1-x^{2}}=tan2A$ ইত্যাদি;   $2A+2B+2C=2nπ$  ⇒  $tan2A+tan2B+tan2C=tan2A tan2B tan2C$   (উদাহরণ ১১.৩)',
 r'⇒   বামপক্ষ $=$ ডানপক্ষ'])

X(16, '$x+y+z=xyz$ হলে প্রমাণ কর যে, $\\frac{3x-x^{3}}{1-3x^{2}}+\\frac{3y-y^{3}}{1-3y^{2}}+\\frac{3z-z^{3}}{1-3z^{2}}=(\\frac{3x-x^{3}}{1-3x^{2}})·(\\frac{3y-y^{3}}{1-3y^{2}})·(\\frac{3z-z^{3}}{1-3z^{2}})$।', '', [
 r'আগের মতো $x=tanA$ ইত্যাদি, $A+B+C=nπ$;    $\frac{3x-x^{3}}{1-3x^{2}}=tan3A$',
 r'$3A+3B+3C=3nπ$  ⇒  $tan3A+tan3B+tan3C=tan3A tan3B tan3C$   ⇒   বামপক্ষ $=$ ডানপক্ষ'])

X(12, 'xy + yz + zx = 1 হলে প্রমাণ কর যে, $\\frac{(x^{2}-1)(y^{2}-1)}{xy}$ + $\\frac{(y^{2}-1)(z^{2}-1)}{yz}$ + $\\frac{(z^{2}-1)(x^{2}-1)}{zx}$ = 4', '', [
 r'ধরি $x=tanA$, $y=tanB$, $z=tanC$:   $tan(A+B)=\frac{x+y}{1-xy}=\frac{x+y}{z(x+y)}=\frac{1}{z}=cotC$   ⇒   $A+B+C=\frac{π}{2}$',
 r'$\frac{x^{2}-1}{x}=-\frac{1-tan^{2}A}{tanA}=-\frac{2}{tan2A}=-2cot2A$',
 r'প্রথম পদ $=\frac{x^{2}-1}{x}·\frac{y^{2}-1}{y}=4cot2A cot2B$;   বামপক্ষ $=4(cot2A cot2B+cot2B cot2C+cot2C cot2A)$',
 r'$2A+2B+2C=π$  ⇒  বন্ধনী $=1$   (উদাহরণ ১১.৫)   ⇒   বামপক্ষ $=[[4]]$'])

D += [('C', '১১.৫  শর্তসাপেক্ষ সমস্যা')]

X(3, 'A + B + C = π এবং cos A = cos B cos C হলে প্রমাণ কর যে, tan A = tan B + tan C', 'রা. বো. ১৪; চ. বো. ০০; ব. বো. ০৫; দি. বো. ১৩; কু. বো. ১৭, ১৩; ব. বো. ১৩', [
 r'$cosA=-cos(B+C)=-cosB cosC+sinB sinC$;   শর্ত বসিয়ে:  $cosB cosC=-cosB cosC+sinB sinC$',
 r'⇒  $2cosB cosC=sinB sinC$   ⇒   $tanB tanC=2$',
 r'$tanA=-tan(B+C)=-\frac{tanB+tanC}{1-tanB tanC}=-\frac{tanB+tanC}{1-2}=[[tanB+tanC]]$'])

X(4, 'A + B + C = π এবং cos A = cos B cos C হলে প্রমাণ কর যে, cot B cot C = $\\frac{1}{2}$ অথবা tan B tan C = 2', 'য. বো. ০৯, ০৩', [
 r'আগের উদাহরণ থেকে  $2cosB cosC=sinB sinC$   ⇒   $[[tanB tanC=2]]$',
 r'উল্টে নিলে   $[[cotB cotC=\frac{1}{2}]]$'])

X(2, 'A + B + C = π এবং sec B = sec C sec A হলে প্রমাণ কর যে, tan A = 2 cot C', 'চ. বো. ১৭', [
 r'$secB=secC secA$  ⇒  $cosB=cosA cosC$',
 r'$cosB=-cos(A+C)=-cosA cosC+sinA sinC$   ⇒   $2cosA cosC=sinA sinC$   ⇒   $tanA tanC=2$',
 r'⇒   $tanA=\frac{2}{tanC}=[[2cotC]]$'])

X(5, 'A + B + C = π এবং cot A + cot B + cot C = $\\sqrt{3}$ হলে দেখাও যে, A = B = C', "চ. বো. ২৫; সি. বো. ২৩; ব. বো. ০৭; BUTEX'04-05", [
 r'ধরি $a=cotA$, $b=cotB$, $c=cotC$:   $a+b+c=\sqrt{3}$,   $ab+bc+ca=1$   (উদাহরণ ১১.৫)',
 r'$a^{2}+b^{2}+c^{2}=(a+b+c)^{2}-2(ab+bc+ca)=3-2=1$   ⇒   $a^{2}+b^{2}+c^{2}-ab-bc-ca=0$',
 r'⇒  $\frac{1}{2}\{(a-b)^{2}+(b-c)^{2}+(c-a)^{2}\}=0$   ⇒   $cotA=cotB=cotC$   ⇒   $[[A=B=C]]$'])

M(6, '$A+B+C=\\frac{π}{2}$ এবং $sinB·sinC=-sinA$ হলে $cotA+cotB+cotC$ এর মান কোনটি?   (a) $1$   (b) $-1$   (c) $0$   (d) $2$   (e) $-2$', "IUT'21-22; KUET'11-12", [
 r'$sinA=cos(B+C)=cosB cosC-sinB sinC=cosB cosC+sinA$   ⇒   $cosB cosC=0$',
 r'$A+B+C=\frac{π}{2}$ এ $Σtan tan=1$, $ΠtanA$ দিয়ে ভাগ ⇒ $ΣcotA=cotA cotB cotC=\frac{cosA cosB cosC}{sinA sinB sinC}=0$   ⇒   $[[(c)]]$'])

M(2, '$A+B+C=π$ হলে $sin2A+sin2B+sin2C$ এর মান কত?   (a) $2sinA sinB sinC$   (b) $4 sinA sinB sinC$   (c) $sinA sinB sinC$   (d) $8 sinA sinB sinC$   (e) $0$', "KUET'24-25", [
 r'$2sinC cos(A-B)+2sinC cosC=2sinC\{cos(A-B)-cos(A+B)\}=4sinA sinB sinC$   ⇒   $[[(b)]]$'])

M(5, 'স্থূলকোণী ত্রিভুজের তিনটি বাহুর দৈর্ঘ্য 1, 2, $\\sqrt{7}$ একক হলে স্থূলকোণটি কত?   (a) 135°   (b) 120°   (c) 105°   (d) 100°', "BUET'23-24", [
 r'বৃহত্তম বাহু $\sqrt{7}$ এর বিপরীত কোণ স্থূল;   কোসাইন সূত্র (টাইপ ১২):  $cosθ=\frac{1+4-7}{2·1·2}=-\frac{1}{2}$   ⇒   $θ=120°$   ⇒   $[[(b)]]$'])

D += [
('C', 'সারসংক্ষেপ : কোন অঙ্কে কোন সূত্র'),
('REC', [
 ['শর্ত', 'ফল'],
 ['$A+B+C=nπ$', '$ΣtanA=ΠtanA$'],
 ['$A+B+C=π$', '$ΣcotA cotB=1$'],
 ['$A+B+C=\\frac{π}{2}$', '$ΣtanA tanB=1$,   $ΣcotA=ΠcotA$'],
 ['$x+y+z=xyz$', '$x=tanA$ ধরে $A+B+C=nπ$'],
 ['$xy+yz+zx=1$', '$x=tanA$ ধরে $A+B+C=\\frac{π}{2}$'],
 ['$cosA=cosB cosC$', '$tanB tanC=2$']]),
]
