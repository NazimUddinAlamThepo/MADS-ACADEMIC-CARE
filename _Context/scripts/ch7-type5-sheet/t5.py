# -*- coding: utf-8 -*-
START = 5
TITLE = 'Lecture Sheet : যৌগিক কোণ — শর্তসাপেক্ষ প্রমাণ (টাইপ ৫)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ৭ : সংযুক্ত ও যৌগিক কোণ', 'T-05']
OUT = 't5'
D = []
SREF = {}


def X(ref, q, tag, lines):
    SREF[q] = ref
    D.append(('X', q, tag, lines))


D += [
('H', 'টাইপ ৫ : যৌগিক কোণ — শর্তসাপেক্ষ প্রমাণ'),
('C', '৫.১  যে সূত্রগুলো লাগবে'),
('DEF', [
 ('tan যোগ-বিয়োগ', r'$tan(A±B)=\frac{tanA±tanB}{1∓tanA\,tanB}$;      $cot(A±B)=\frac{cotA\,cotB∓1}{cotB±cotA}$'),
 ('অনুপাত', r'$\frac{sin(A+B)}{sin(A-B)}=\frac{tanA+tanB}{tanA-tanB}$;      $\frac{cos(A+B)}{cos(A-B)}=\frac{1-tanA\,tanB}{1+tanA\,tanB}$'),
 ('যোজন-বিয়োজন', r'$\frac{p}{q}=\frac{r}{s}$  হলে  $\frac{p+q}{p-q}=\frac{r+s}{r-s}$'),
 ('যোগফল → গুণফল (sin)', r'$sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$;      $sinC-sinD=2cos\frac{C+D}{2}sin\frac{C-D}{2}$'),
 ('যোগফল → গুণফল (cos)', r'$cosC+cosD=2cos\frac{C+D}{2}cos\frac{C-D}{2}$;      $cosC-cosD=2sin\frac{C+D}{2}sin\frac{D-C}{2}$'),
 ('বর্গ করে যোগ', r'$(sinα+sinβ)^{2}+(cosα+cosβ)^{2}=2+2cos(α-β)$'),
 ('অর্ধকোণ', r'$cosθ=\frac{1-tan^{2}\frac{θ}{2}}{1+tan^{2}\frac{θ}{2}}$;      $cosθ=1-2sin^{2}\frac{θ}{2}$')]),
('PRF', None, 0, [
 r'**অনুপাতের সূত্রের প্রমাণ:**   $\frac{sin(A+B)}{sin(A-B)}=\frac{sinA\,cosB+cosA\,sinB}{sinA\,cosB-cosA\,sinB}$',
 r'লব ও হরকে $cosA\,cosB$ দিয়ে ভাগ করে:   $=\frac{\frac{sinA}{cosA}+\frac{sinB}{cosB}}{\frac{sinA}{cosA}-\frac{sinB}{cosB}}=\frac{tanA+tanB}{tanA-tanB}$']),

('C', 'কোন শর্তে কোন কৌশল (পুরো sheet এর মানচিত্র)'), ('REC', [
 ('কৌশল', 'কী করতে হবে'),
 ('কৌশল ১ : $tan(A±B)$', r'শর্ত থেকে $tanA\,tanB$ বা $tanA+tanB$ বের করে সূত্রে বসাও'),
 ('কৌশল ২ : বিস্তার', 'যৌগিক কোণ ভেঙে $sin$ যুক্ত পদ এক পাশে, $cos$ যুক্ত পদ অন্য পাশে আনো, তারপর ভাগ কর'),
 ('কৌশল ৩ : যোজন-বিয়োজন', '$\\frac{p}{q}=\\frac{r}{s}$ ⇒ $\\frac{p±q}{p∓q}=\\frac{r±s}{r∓s}$;  তারপর যোগফল → গুণফল'),
 ('কৌশল ৪ : সাধারণ উৎপাদক', 'সমান রাশির পদ এক পাশে নিয়ে গুণফলে লেখো; শূন্য নয় এমন উৎপাদক কাটো'),
 ('কৌশল ৫ : বর্গ করে যোগ', '$sin$ ও $cos$ এর দুটি শর্ত থাকলে বর্গ করে যোগ ⇒ $cos(α-β)$ পাওয়া যায়')]),

# ------------------------------------------------------------ কৌশল ১
('C', r'৫.২  কৌশল ১ : শর্ত থেকে সরাসরি $tan(A±B)$ সূত্র'),
]

X('লিখিত 5', r'$A+B=\frac{π}{4}$ হলে দেখাও যে, $(1+tanA)(1+tanB)=2$', "RUET'10-11", [
 r'$A+B=\frac{π}{4}$  ⇒  $tan(A+B)=tan\frac{π}{4}=1$',
 r'⇒  $\frac{tanA+tanB}{1-tanA\,tanB}=1$  ⇒  $tanA+tanB=1-tanA\,tanB$',
 r'⇒  $tanA+tanB+tanA\,tanB=1$   ...(i)',
 r'বামপক্ষ $=(1+tanA)(1+tanB)=1+(tanA+tanB+tanA\,tanB)=1+1=[[2]]$ = ডানপক্ষ'])

X('লিখিত 4', r'$A+B=\frac{π}{2}$ হলে দেখাও যে, $tanA-tanB=2tan(A-B)$', '', [
 r'$A+B=\frac{π}{2}$  ⇒  $B=\frac{π}{2}-A$  ⇒  $tanB=tan(\frac{π}{2}-A)=cotA$',
 r'⇒  $tanA\,tanB=tanA\,cotA=1$',
 r'ডানপক্ষ $=2tan(A-B)=2·\frac{tanA-tanB}{1+tanA\,tanB}=2·\frac{tanA-tanB}{1+1}$',
 r'$=[[tanA-tanB]]$ = বামপক্ষ'])

X('লিখিত 12', r'$tanβ=4cotα$ হলে দেখাও যে, $\frac{cos(α+β)}{cos(α-β)}=-\frac{3}{5}$', 'ঢা. বো. ২৫', [
 r'$tanβ=4cotα=\frac{4}{tanα}$  ⇒  $tanα\,tanβ=4$',
 r'বামপক্ষ $=\frac{cos(α+β)}{cos(α-β)}=\frac{cosα\,cosβ-sinα\,sinβ}{cosα\,cosβ+sinα\,sinβ}$',
 r'লব ও হরকে $cosα\,cosβ$ দিয়ে ভাগ করে:   $=\frac{1-tanα\,tanβ}{1+tanα\,tanβ}$',
 r'$=\frac{1-4}{1+4}=[[-\frac{3}{5}]]$ = ডানপক্ষ'])

X('লিখিত 19', r'$tanα-tanβ=a$ এবং $cotβ-cotα=b$ হলে প্রমাণ কর যে, $cot(α-β)=\frac{1}{a}+\frac{1}{b}$', '', [
 r'$cotβ-cotα=\frac{1}{tanβ}-\frac{1}{tanα}=\frac{tanα-tanβ}{tanα\,tanβ}$',
 r'⇒  $b=\frac{a}{tanα\,tanβ}$  ⇒  $tanα\,tanβ=\frac{a}{b}$',
 r'বামপক্ষ $=cot(α-β)=\frac{1}{tan(α-β)}=\frac{1+tanα\,tanβ}{tanα-tanβ}$',
 r'$=\frac{1+\frac{a}{b}}{a}=\frac{1}{a}+\frac{a}{b}·\frac{1}{a}=[[\frac{1}{a}+\frac{1}{b}]]$ = ডানপক্ষ'])

X('লিখিত 26', r'$tanα+tanβ=b$, $cotα+cotβ=a$ এবং $α+β=θ$ হলে প্রমাণ কর যে, $(a-b)\,tanθ=ab$',
  "KUET'12-13, 10-11; দি. বো. ১৬; রা. বো. ১৫; ঢা. বো. ১১; চ. বো. ১৬, ১২; ব. বো. ০৮; য. বো. ০১", [
 r'$cotα+cotβ=\frac{1}{tanα}+\frac{1}{tanβ}=\frac{tanα+tanβ}{tanα\,tanβ}$',
 r'⇒  $a=\frac{b}{tanα\,tanβ}$  ⇒  $tanα\,tanβ=\frac{b}{a}$',
 r'$tanθ=tan(α+β)=\frac{tanα+tanβ}{1-tanα\,tanβ}=\frac{b}{1-\frac{b}{a}}=\frac{ab}{a-b}$',
 r'⇒  $[[(a-b)\,tanθ=ab]]$   (প্রমাণিত)'])

X('লিখিত 13', r'$tanβ=\frac{n\,sinα\,cosα}{1-n\,sin^{2}α}$ হলে দেখাও যে, $tan(α-β)=(1-n)\,tanα$', 'চ. বো. ২৫', [
 r'$tanα-tanβ=\frac{sinα}{cosα}-\frac{n\,sinα\,cosα}{1-n\,sin^{2}α}=\frac{sinα(1-n\,sin^{2}α)-n\,sinα\,cos^{2}α}{cosα(1-n\,sin^{2}α)}$',
 r'$=\frac{sinα\{1-n(sin^{2}α+cos^{2}α)\}}{cosα(1-n\,sin^{2}α)}=\frac{(1-n)\,sinα}{cosα(1-n\,sin^{2}α)}$',
 r'$1+tanα\,tanβ=1+\frac{sinα}{cosα}·\frac{n\,sinα\,cosα}{1-n\,sin^{2}α}=1+\frac{n\,sin^{2}α}{1-n\,sin^{2}α}=\frac{1}{1-n\,sin^{2}α}$',
 r'বামপক্ষ $=tan(α-β)=\frac{tanα-tanβ}{1+tanα\,tanβ}=\frac{(1-n)\,sinα}{cosα(1-n\,sin^{2}α)}×(1-n\,sin^{2}α)$',
 r'$=(1-n)\frac{sinα}{cosα}=[[(1-n)\,tanα]]$ = ডানপক্ষ'])

X('লিখিত 32', r'$tanθ=\frac{tanx+tany}{1+tanx\,tany}$ হলে দেখাও যে, $sin2θ=\frac{sin2x+sin2y}{1+sin2x\,sin2y}$', '', [
 r'ধরি $tanx=p$, $tany=q$  ⇒  $tanθ=\frac{p+q}{1+pq}$',
 r'$sin2θ=\frac{2tanθ}{1+tan^{2}θ}=\frac{\frac{2(p+q)}{1+pq}}{1+\frac{(p+q)^{2}}{(1+pq)^{2}}}=\frac{2(p+q)(1+pq)}{(1+pq)^{2}+(p+q)^{2}}$',
 r'লব $=2(p+q+p^{2}q+pq^{2})=2\{p(1+q^{2})+q(1+p^{2})\}$',
 r'হর $=1+2pq+p^{2}q^{2}+p^{2}+2pq+q^{2}=(1+p^{2}+q^{2}+p^{2}q^{2})+4pq=(1+p^{2})(1+q^{2})+4pq$',
 r'লব ও হরকে $(1+p^{2})(1+q^{2})$ দিয়ে ভাগ করে:   $sin2θ=\frac{\frac{2p}{1+p^{2}}+\frac{2q}{1+q^{2}}}{1+\frac{2p}{1+p^{2}}·\frac{2q}{1+q^{2}}}$',
 r'কিন্তু $\frac{2p}{1+p^{2}}=\frac{2tanx}{1+tan^{2}x}=sin2x$  এবং  $\frac{2q}{1+q^{2}}=sin2y$',
 r'∴  $[[sin2θ=\frac{sin2x+sin2y}{1+sin2x\,sin2y}]]$'])

X('লিখিত 8', r'$cosα\,cosβ-sinα\,sinβ=1$ হলে প্রমাণ কর যে, $1+cotα\,tanβ=0$', 'সি. বো. ১৬; রা. বো. ২২', [
 r'$cosα\,cosβ-sinα\,sinβ=1$  ⇒  $cos(α+β)=1$',
 r'∴  $sin^{2}(α+β)=1-cos^{2}(α+β)=0$  ⇒  $sin(α+β)=0$',
 r'⇒  $sinα\,cosβ+cosα\,sinβ=0$',
 r'উভয়পক্ষকে $sinα\,cosβ$ দিয়ে ভাগ করে:   $1+\frac{cosα}{sinα}·\frac{sinβ}{cosβ}=0$',
 r'⇒  $[[1+cotα\,tanβ=0]]$   (প্রমাণিত)'])

# ------------------------------------------------------------ কৌশল ২
D += [('C', '৫.৩  কৌশল ২ : বিস্তার করে sin ও cos এর পদ আলাদা করা')]

X('লিখিত 10', r'$sinθ=k\,cos(θ-α)$ হলে দেখাও যে, $cotθ=\frac{1-k\,sinα}{k\,cosα}$', '', [
 r'$sinθ=k\,cos(θ-α)=k\,cosθ\,cosα+k\,sinθ\,sinα$',
 r'⇒  $sinθ-k\,sinθ\,sinα=k\,cosθ\,cosα$  ⇒  $sinθ(1-k\,sinα)=k\,cosθ\,cosα$',
 r'উভয়পক্ষকে $sinθ\,·\,k\,cosα$ দিয়ে ভাগ করে:   $\frac{cosθ}{sinθ}=\frac{1-k\,sinα}{k\,cosα}$',
 r'⇒  $[[cotθ=\frac{1-k\,sinα}{k\,cosα}]]$'])

X('লিখিত 20', r'$a\,sin(θ+α)=b\,sin(θ+β)$ হলে প্রমাণ কর যে, $cotθ=\frac{a\,cosα-b\,cosβ}{b\,sinβ-a\,sinα}$', 'য. বো. ০৫', [
 r'$a(sinθ\,cosα+cosθ\,sinα)=b(sinθ\,cosβ+cosθ\,sinβ)$',
 r'⇒  $a\,sinθ\,cosα-b\,sinθ\,cosβ=b\,cosθ\,sinβ-a\,cosθ\,sinα$',
 r'⇒  $sinθ(a\,cosα-b\,cosβ)=cosθ(b\,sinβ-a\,sinα)$',
 r'⇒  $[[cotθ=\frac{a\,cosα-b\,cosβ}{b\,sinβ-a\,sinα}]]$'])

X('লিখিত 11', r'$sinα=K\,sin(α+β)$ হলে প্রমাণ কর যে, $tan(α+β)=\frac{sinβ}{cosβ-K}$', '', [
 r'$α=(α+β)-β$ লিখি:   $sin\{(α+β)-β\}=K\,sin(α+β)$',
 r'⇒  $sin(α+β)\,cosβ-cos(α+β)\,sinβ=K\,sin(α+β)$',
 r'⇒  $sin(α+β)\,cosβ-K\,sin(α+β)=cos(α+β)\,sinβ$  ⇒  $sin(α+β)(cosβ-K)=cos(α+β)\,sinβ$',
 r'⇒  $[[tan(α+β)=\frac{sinβ}{cosβ-K}]]$'])

X('লিখিত 15', r'$\frac{sin(α+θ)}{sinα}=\frac{2sin(β+θ)}{sinβ}$ হলে দেখাও যে, $cotα-cotθ=2cotβ$', '', [
 r'শর্তের বামপক্ষ $=\frac{sinα\,cosθ+cosα\,sinθ}{sinα}=cosθ+cotα\,sinθ$',
 r'শর্তের ডানপক্ষ $=\frac{2(sinβ\,cosθ+cosβ\,sinθ)}{sinβ}=2cosθ+2cotβ\,sinθ$',
 r'⇒  $cosθ+cotα\,sinθ=2cosθ+2cotβ\,sinθ$  ⇒  $cotα\,sinθ-2cotβ\,sinθ=cosθ$',
 r'$sinθ$ দিয়ে ভাগ করে:   $cotα-2cotβ=cotθ$  ⇒  $[[cotα-cotθ=2cotβ]]$'])

X('লিখিত 14', r'$tanβ=\frac{2sinα\,sinγ}{sin(α+γ)}$ হলে দেখাও যে, $cotα+cotγ=2cotβ$', '', [
 r'$cotβ=\frac{1}{tanβ}=\frac{sin(α+γ)}{2sinα\,sinγ}=\frac{sinα\,cosγ+cosα\,sinγ}{2sinα\,sinγ}$',
 r'$=\frac{1}{2}(\frac{cosγ}{sinγ}+\frac{cosα}{sinα})=\frac{1}{2}(cotγ+cotα)$',
 r'⇒  $[[cotα+cotγ=2cotβ]]$'])

X('লিখিত 34', r'$tanβ=\frac{2sinα\,sinγ}{sin(α+γ)}$ হলে প্রমাণ কর যে, $tanα$, $tanβ$, $tanγ$ হারমনিক প্রগমনে থাকবে', '', [
 r'$cotβ=\frac{sin(α+γ)}{2sinα\,sinγ}=\frac{sinα\,cosγ+cosα\,sinγ}{2sinα\,sinγ}=\frac{1}{2}(cotα+cotγ)$',
 r'⇒  $\frac{2}{tanβ}=\frac{1}{tanα}+\frac{1}{tanγ}$',
 r'অর্থাৎ $\frac{1}{tanα}$, $\frac{1}{tanβ}$, $\frac{1}{tanγ}$ সমান্তর প্রগমনে আছে (মাঝের পদের দ্বিগুণ = দুই পাশের পদের যোগফল)',
 r'যেসব রাশির বিপরীত রাশি সমান্তর প্রগমনে থাকে, সেগুলো হারমনিক প্রগমনে থাকে  ⇒  $[[tanα, tanβ, tanγ]]$ হারমনিক প্রগমনে আছে'])

X('লিখিত 27', r'$cos(α-β)\,cosγ=cos(α-γ+β)$ হলে দেখাও যে, $cotα$, $cotγ$ এবং $cotβ$ সমান্তর প্রগমনভুক্ত', '', [
 r'ডানপক্ষ:  $cos\{(α+β)-γ\}=cos(α+β)\,cosγ+sin(α+β)\,sinγ$',
 r'$=(cosα\,cosβ-sinα\,sinβ)\,cosγ+(sinα\,cosβ+cosα\,sinβ)\,sinγ$',
 r'বামপক্ষ:  $cos(α-β)\,cosγ=(cosα\,cosβ+sinα\,sinβ)\,cosγ$',
 r'দুই পক্ষ সমান করে $cosα\,cosβ\,cosγ$ বাদ দিলে:  $sinα\,sinβ\,cosγ=-sinα\,sinβ\,cosγ+sinα\,cosβ\,sinγ+cosα\,sinβ\,sinγ$',
 r'⇒  $2sinα\,sinβ\,cosγ=sinα\,cosβ\,sinγ+cosα\,sinβ\,sinγ$',
 r'উভয়পক্ষকে $sinα\,sinβ\,sinγ$ দিয়ে ভাগ করে:   $2cotγ=cotβ+cotα$',
 r'∴  $[[cotα, cotγ, cotβ]]$ সমান্তর প্রগমনে আছে'])

X('লিখিত 3', r'$tanθ=\frac{x\,sinφ}{1-x\,cosφ}$ এবং $tanφ=\frac{y\,sinθ}{1-y\,cosθ}$ হলে দেখাও যে, $\frac{sinθ}{sinφ}=\frac{x}{y}$', '', [
 r'১ম শর্ত:  $\frac{sinθ}{cosθ}=\frac{x\,sinφ}{1-x\,cosφ}$  ⇒  $sinθ-x\,sinθ\,cosφ=x\,cosθ\,sinφ$',
 r'⇒  $sinθ=x(sinθ\,cosφ+cosθ\,sinφ)=x\,sin(θ+φ)$   ...(i)',
 r'২য় শর্ত:  $\frac{sinφ}{cosφ}=\frac{y\,sinθ}{1-y\,cosθ}$  ⇒  $sinφ-y\,sinφ\,cosθ=y\,cosφ\,sinθ$',
 r'⇒  $sinφ=y(sinφ\,cosθ+cosφ\,sinθ)=y\,sin(θ+φ)$   ...(ii)',
 r'(i) ÷ (ii):   $[[\frac{sinθ}{sinφ}=\frac{x}{y}]]$'])

X('লিখিত 17', r'$tanα=\frac{b}{a}$ হলে প্রমাণ কর যে, $a\,cosθ+b\,sinθ=\sqrt{a^{2}+b^{2}}\,cos(θ-α)$', '', [
 r'$tanα=\frac{b}{a}$  ⇒  ধরি $a=r\,cosα$, $b=r\,sinα$   (যেখানে $r>0$)',
 r'বর্গ করে যোগ:   $a^{2}+b^{2}=r^{2}(cos^{2}α+sin^{2}α)=r^{2}$  ⇒  $r=\sqrt{a^{2}+b^{2}}$',
 r'বামপক্ষ $=a\,cosθ+b\,sinθ=r\,cosα\,cosθ+r\,sinα\,sinθ=r(cosθ\,cosα+sinθ\,sinα)$',
 r'$=r\,cos(θ-α)=[[\sqrt{a^{2}+b^{2}}\,cos(θ-α)]]$ = ডানপক্ষ'])

# ------------------------------------------------------------ কৌশল ৩
D += [('C', '৫.৪  কৌশল ৩ : অনুপাত বানিয়ে যোজন-বিয়োজন')]

X('লিখিত 1', r'$A$ কোণকে $α$ ও $β$ এমন দুইটি অংশে বিভক্ত করা হলো যেন $tanα:tanβ=x:y$ হয়, তবে দেখাও যে, $sin(α-β)=\frac{x-y}{x+y}sinA$', '', [
 r'$A=α+β$  এবং  $\frac{tanα}{tanβ}=\frac{x}{y}$;   যোজন-বিয়োজন করে:   $\frac{tanα-tanβ}{tanα+tanβ}=\frac{x-y}{x+y}$',
 r'আবার,  $\frac{tanα-tanβ}{tanα+tanβ}=\frac{\frac{sinα}{cosα}-\frac{sinβ}{cosβ}}{\frac{sinα}{cosα}+\frac{sinβ}{cosβ}}=\frac{\frac{sinα\,cosβ-cosα\,sinβ}{cosα\,cosβ}}{\frac{sinα\,cosβ+cosα\,sinβ}{cosα\,cosβ}}$',
 r'$=\frac{sinα\,cosβ-cosα\,sinβ}{sinα\,cosβ+cosα\,sinβ}=\frac{sin(α-β)}{sin(α+β)}$',
 r'⇒  $\frac{sin(α-β)}{sin(α+β)}=\frac{x-y}{x+y}$;   $α+β=A$ বসিয়ে:   $[[sin(α-β)=\frac{x-y}{x+y}sinA]]$'])

X('লিখিত 2', r'$θ+φ=α$ এবং $tanθ=k\,tanφ$ হলে দেখাও যে, $sin(θ-φ)=\frac{k-1}{k+1}sinα$', "KUET'03-04; BIT'01-02; সি. বো. ০২", [
 r'$\frac{tanθ}{tanφ}=\frac{k}{1}$;   যোজন-বিয়োজন করে:   $\frac{tanθ-tanφ}{tanθ+tanφ}=\frac{k-1}{k+1}$',
 r'আবার,  $\frac{tanθ-tanφ}{tanθ+tanφ}=\frac{\frac{sinθ\,cosφ-cosθ\,sinφ}{cosθ\,cosφ}}{\frac{sinθ\,cosφ+cosθ\,sinφ}{cosθ\,cosφ}}=\frac{sinθ\,cosφ-cosθ\,sinφ}{sinθ\,cosφ+cosθ\,sinφ}=\frac{sin(θ-φ)}{sin(θ+φ)}$',
 r'যেহেতু $θ+φ=α$:',
 r'⇒  $\frac{sin(θ-φ)}{sinα}=\frac{k-1}{k+1}$  ⇒  $[[sin(θ-φ)=\frac{k-1}{k+1}sinα]]$'])

X('লিখিত 35', r'$sinx=m\,siny$ হলে দেখাও যে, $tan\frac{1}{2}(x-y)=\frac{m-1}{m+1}tan\frac{1}{2}(x+y)$', "BUET'97-98", [
 r'$\frac{sinx}{siny}=\frac{m}{1}$;   যোজন-বিয়োজন করে:   $\frac{sinx-siny}{sinx+siny}=\frac{m-1}{m+1}$',
 r'বামপক্ষ $=\frac{2cos\frac{x+y}{2}sin\frac{x-y}{2}}{2sin\frac{x+y}{2}cos\frac{x-y}{2}}=tan\frac{x-y}{2}·cot\frac{x+y}{2}$',
 r'⇒  $tan\frac{x-y}{2}·cot\frac{x+y}{2}=\frac{m-1}{m+1}$  ⇒  $[[tan\frac{1}{2}(x-y)=\frac{m-1}{m+1}tan\frac{1}{2}(x+y)]]$'])

X('লিখিত 25', r'$α+β=θ$ এবং $cosα=k\,cosβ$ হলে দেখাও যে, $tan\frac{1}{2}(α-β)=\frac{1-k}{1+k}cot\frac{1}{2}θ$', '', [
 r'$\frac{cosα}{cosβ}=\frac{k}{1}$;   যোজন-বিয়োজন করে:   $\frac{cosβ-cosα}{cosβ+cosα}=\frac{1-k}{1+k}$',
 r'$cosβ-cosα=2sin\frac{α+β}{2}sin\frac{α-β}{2}$;      $cosβ+cosα=2cos\frac{α+β}{2}cos\frac{α-β}{2}$',
 r'⇒  $tan\frac{α+β}{2}·tan\frac{α-β}{2}=\frac{1-k}{1+k}$  ⇒  $tan\frac{α-β}{2}=\frac{1-k}{1+k}·cot\frac{α+β}{2}$',
 r'$α+β=θ$ বসিয়ে:   $[[tan\frac{1}{2}(α-β)=\frac{1-k}{1+k}cot\frac{1}{2}θ]]$'])

X('লিখিত 21', r'$cosx=k\,cosy$ হলে দেখাও যে, $tan(\frac{x+y}{2})=(\frac{k-1}{k+1})cot(\frac{y-x}{2})$', '', [
 r'$\frac{cosx}{cosy}=\frac{k}{1}$;   যোজন-বিয়োজন করে:   $\frac{cosy-cosx}{cosy+cosx}=\frac{1-k}{1+k}$',
 r'$cosy-cosx=2sin\frac{x+y}{2}sin\frac{x-y}{2}$;      $cosy+cosx=2cos\frac{x+y}{2}cos\frac{x-y}{2}$',
 r'⇒  $tan\frac{x+y}{2}·tan\frac{x-y}{2}=\frac{1-k}{1+k}$',
 r'$tan\frac{x-y}{2}=-tan\frac{y-x}{2}$  ⇒  $tan\frac{x+y}{2}·tan\frac{y-x}{2}=\frac{k-1}{k+1}$',
 r'⇒  $[[tan(\frac{x+y}{2})=(\frac{k-1}{k+1})cot(\frac{y-x}{2})]]$'])

X('লিখিত 6', r'$a\,sin(x+θ)=b\,sin(x-θ)$ হলে দেখাও যে, $(a+b)\,tanθ+(a-b)\,tanx=0$', '', [
 r'$\frac{sin(x+θ)}{sin(x-θ)}=\frac{b}{a}$;   যোজন-বিয়োজন করে:   $\frac{sin(x+θ)+sin(x-θ)}{sin(x+θ)-sin(x-θ)}=\frac{b+a}{b-a}$',
 r'$sin(x+θ)+sin(x-θ)=2sinx\,cosθ$;      $sin(x+θ)-sin(x-θ)=2cosx\,sinθ$',
 r'⇒  $\frac{2sinx\,cosθ}{2cosx\,sinθ}=\frac{a+b}{b-a}$  ⇒  $\frac{tanx}{tanθ}=\frac{a+b}{b-a}$',
 r'⇒  $(b-a)\,tanx=(a+b)\,tanθ$  ⇒  $[[(a+b)\,tanθ+(a-b)\,tanx=0]]$'])

X('লিখিত 7', r'$a\,cos(x+α)=b\,cos(x-α)$ হলে প্রমাণ কর যে, $(a+b)\,tanx=(a-b)\,cotα$', 'ঢা. বো. ০৫', [
 r'$\frac{cos(x-α)}{cos(x+α)}=\frac{a}{b}$;   যোজন-বিয়োজন করে:   $\frac{cos(x-α)+cos(x+α)}{cos(x-α)-cos(x+α)}=\frac{a+b}{a-b}$',
 r'$cos(x-α)+cos(x+α)=2cosx\,cosα$;      $cos(x-α)-cos(x+α)=2sinx\,sinα$',
 r'⇒  $\frac{cosx\,cosα}{sinx\,sinα}=\frac{a+b}{a-b}$  ⇒  $cotx\,cotα=\frac{a+b}{a-b}$',
 r'⇒  $(a-b)\,cotα=(a+b)\frac{1}{cotx}$  ⇒  $[[(a+b)\,tanx=(a-b)\,cotα]]$'])

X('লিখিত 16', r'$cos(A+B)\,sin(C+D)=cos(A-B)\,sin(C-D)$ হলে দেখাও যে, $tanA\,tanB\,tanC=tanD$', '', [
 r'$\frac{cos(A+B)}{cos(A-B)}=\frac{sin(C-D)}{sin(C+D)}$;   যোজন-বিয়োজন করে:',
 r'$\frac{cos(A-B)+cos(A+B)}{cos(A-B)-cos(A+B)}=\frac{sin(C+D)+sin(C-D)}{sin(C+D)-sin(C-D)}$',
 r'⇒  $\frac{2cosA\,cosB}{2sinA\,sinB}=\frac{2sinC\,cosD}{2cosC\,sinD}$  ⇒  $cotA\,cotB=tanC\,cotD$',
 r'⇒  $\frac{1}{tanA\,tanB}=\frac{tanC}{tanD}$  ⇒  $[[tanA\,tanB\,tanC=tanD]]$'])

X('লিখিত 36', r'$sinA=\frac{1}{\sqrt{2}}$ এবং $sinB=\frac{1}{\sqrt{3}}$ হলে দেখাও যে, $tan(\frac{A+B}{2})\,cot(\frac{A-B}{2})=5+2\sqrt{6}$', '', [
 r'বামপক্ষ $=\frac{sin\frac{A+B}{2}cos\frac{A-B}{2}}{cos\frac{A+B}{2}sin\frac{A-B}{2}}=\frac{2sin\frac{A+B}{2}cos\frac{A-B}{2}}{2cos\frac{A+B}{2}sin\frac{A-B}{2}}=\frac{sinA+sinB}{sinA-sinB}$',
 r'$=\frac{\frac{1}{\sqrt{2}}+\frac{1}{\sqrt{3}}}{\frac{1}{\sqrt{2}}-\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}+\sqrt{2}}{\sqrt{3}-\sqrt{2}}$   (লব-হরকে $\sqrt{6}$ দিয়ে গুণ করে)',
 r'$=\frac{(\sqrt{3}+\sqrt{2})^{2}}{(\sqrt{3}-\sqrt{2})(\sqrt{3}+\sqrt{2})}=\frac{3+2+2\sqrt{6}}{3-2}=[[5+2\sqrt{6}]]$ = ডানপক্ষ'])

# ------------------------------------------------------------ কৌশল ৪
D += [('C', '৫.৫  কৌশল ৪ : সমান রাশি → যোগফলকে গুণফলে, তারপর সাধারণ উৎপাদক কাটা')]

X('লিখিত 9', r'$sinA+cosA=sinB+cosB$ হলে দেখাও যে, $A+B=\frac{π}{2}$  (যেখানে $A≠B$)', 'কু. বো. ১৯; ব. বো. ১৯, ১২; চ. বো. ১০; দি. বো. ১০; সি. বো. ০৯', [
 r'$sinA-sinB=cosB-cosA$',
 r'⇒  $2cos\frac{A+B}{2}sin\frac{A-B}{2}=2sin\frac{A+B}{2}sin\frac{A-B}{2}$',
 r'$A≠B$  ⇒  $sin\frac{A-B}{2}≠0$;   উভয়পক্ষ থেকে $2sin\frac{A-B}{2}$ কেটে:   $cos\frac{A+B}{2}=sin\frac{A+B}{2}$',
 r'⇒  $tan\frac{A+B}{2}=1=tan\frac{π}{4}$  ⇒  $\frac{A+B}{2}=\frac{π}{4}$  ⇒  $[[A+B=\frac{π}{2}]]$'])

X('লিখিত 18', r'$cosecA+secA=cosecB+secB$ হলে দেখাও যে, $tanA\,tanB=cot\frac{1}{2}(A+B)$', '', [
 r'$cosecA-cosecB=secB-secA$  ⇒  $\frac{sinB-sinA}{sinA\,sinB}=\frac{cosA-cosB}{cosA\,cosB}$',
 r'$sinB-sinA=2cos\frac{A+B}{2}sin\frac{B-A}{2}$;      $cosA-cosB=2sin\frac{A+B}{2}sin\frac{B-A}{2}$',
 r'⇒  $\frac{2cos\frac{A+B}{2}sin\frac{B-A}{2}}{sinA\,sinB}=\frac{2sin\frac{A+B}{2}sin\frac{B-A}{2}}{cosA\,cosB}$',
 r'$A≠B$ ধরে $2sin\frac{B-A}{2}$ কেটে:   $\frac{cosA\,cosB}{sinA\,sinB}=\frac{sin\frac{A+B}{2}}{cos\frac{A+B}{2}}$  ⇒  $cotA\,cotB=tan\frac{A+B}{2}$',
 r'উভয়পক্ষের বিপরীত নিয়ে:   $[[tanA\,tanB=cot\frac{1}{2}(A+B)]]$'])

X('লিখিত 28', r'$a\,cosα+b\,sinα=a\,cosβ+b\,sinβ$ হলে দেখাও যে, $cos^{2}(\frac{α+β}{2})-sin^{2}(\frac{α+β}{2})=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$', 'কু. বো. ০৮; সি. বো. ০৩', [
 r'$a(cosα-cosβ)=b(sinβ-sinα)$',
 r'$cosα-cosβ=2sin\frac{α+β}{2}sin\frac{β-α}{2}$;      $sinβ-sinα=2cos\frac{α+β}{2}sin\frac{β-α}{2}$',
 r'⇒  $2a\,sin\frac{α+β}{2}sin\frac{β-α}{2}=2b\,cos\frac{α+β}{2}sin\frac{β-α}{2}$',
 r'$α≠β$ ধরে $2sin\frac{β-α}{2}$ কেটে:   $a\,sin\frac{α+β}{2}=b\,cos\frac{α+β}{2}$  ⇒  $tan\frac{α+β}{2}=\frac{b}{a}$',
 r'বামপক্ষ $=cos^{2}\frac{α+β}{2}-sin^{2}\frac{α+β}{2}=cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}$',
 r'$=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=\frac{\frac{a^{2}-b^{2}}{a^{2}}}{\frac{a^{2}+b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$ = ডানপক্ষ'])

X('লিখিত 29', r'$a\,cosα+b\,sinα=a\,cosβ+b\,sinβ$ হলে দেখাও যে, $cos(α+β)=\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$', "CUET'24-25", [
 r'$a\,cosα-a\,cosβ=b\,sinβ-b\,sinα$  ⇒  $a(cosα-cosβ)=b(sinβ-sinα)$',
 r'$cosα-cosβ=2sin\frac{α+β}{2}sin\frac{β-α}{2}$;      $sinβ-sinα=2cos\frac{β+α}{2}sin\frac{β-α}{2}$',
 r'⇒  $2a\,sin\frac{α+β}{2}sin\frac{β-α}{2}=2b\,cos\frac{α+β}{2}sin\frac{β-α}{2}$',
 r'$α≠β$ ধরে উভয়পক্ষ থেকে $2sin\frac{β-α}{2}$ কেটে:   $a\,sin\frac{α+β}{2}=b\,cos\frac{α+β}{2}$  ⇒  $tan\frac{α+β}{2}=\frac{b}{a}$',
 r'অর্ধকোণের সূত্র:  $cos(α+β)=\frac{1-tan^{2}\frac{α+β}{2}}{1+tan^{2}\frac{α+β}{2}}$',
 r'$=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=\frac{\frac{a^{2}-b^{2}}{a^{2}}}{\frac{a^{2}+b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$ = ডানপক্ষ'])

X('লিখিত 30', r'$x\,cosα+y\,sinα=k=x\,cosβ+y\,sinβ$ হলে দেখাও যে, $\frac{x}{cos\frac{1}{2}(α+β)}=\frac{y}{sin\frac{1}{2}(α+β)}=\frac{k}{cos\frac{1}{2}(α-β)}$', '', [
 r'$x(cosα-cosβ)+y(sinα-sinβ)=0$',
 r'⇒  $2x\,sin\frac{α+β}{2}sin\frac{β-α}{2}+2y\,cos\frac{α+β}{2}sin\frac{α-β}{2}=0$',
 r'$sin\frac{β-α}{2}=-sin\frac{α-β}{2}$;   $2sin\frac{α-β}{2}$ কেটে:   $-x\,sin\frac{α+β}{2}+y\,cos\frac{α+β}{2}=0$',
 r'⇒  $\frac{x}{cos\frac{α+β}{2}}=\frac{y}{sin\frac{α+β}{2}}=λ$ (ধরি)  ⇒  $x=λ\,cos\frac{α+β}{2}$,   $y=λ\,sin\frac{α+β}{2}$',
 r'$k=x\,cosα+y\,sinα=λ(cosα\,cos\frac{α+β}{2}+sinα\,sin\frac{α+β}{2})=λ\,cos(α-\frac{α+β}{2})=λ\,cos\frac{α-β}{2}$',
 r'⇒  $λ=\frac{k}{cos\frac{α-β}{2}}$   ∴  $[[\frac{x}{cos\frac{1}{2}(α+β)}=\frac{y}{sin\frac{1}{2}(α+β)}=\frac{k}{cos\frac{1}{2}(α-β)}]]$'])

X('লিখিত 22', r'$(θ-φ)$ সূক্ষ্মকোণ এবং $sinθ+sinφ=\sqrt{3}(cosφ-cosθ)$ হলে দেখাও যে, $sin3θ+sin3φ=0$', '', [
 r'$2sin\frac{θ+φ}{2}cos\frac{θ-φ}{2}=\sqrt{3}·2sin\frac{θ+φ}{2}sin\frac{θ-φ}{2}$',
 r'$2sin\frac{θ+φ}{2}$ কেটে:   $cos\frac{θ-φ}{2}=\sqrt{3}\,sin\frac{θ-φ}{2}$  ⇒  $tan\frac{θ-φ}{2}=\frac{1}{\sqrt{3}}=tan30°$',
 r'$θ-φ$ সূক্ষ্মকোণ  ⇒  $\frac{θ-φ}{2}=30°$  ⇒  $θ-φ=60°$',
 r'বামপক্ষ $=sin3θ+sin3φ=2sin\frac{3(θ+φ)}{2}cos\frac{3(θ-φ)}{2}=2sin\frac{3(θ+φ)}{2}cos90°=[[0]]$ = ডানপক্ষ',
 r'($sin\frac{θ+φ}{2}=0$ হলেও $\frac{θ+φ}{2}=nπ$ ⇒ $sin\frac{3(θ+φ)}{2}=sin3nπ=0$, তাই ফল একই)'])

X('লিখিত 23', r'$sinx+siny=1$ এবং $cosx+cosy=0$ হলে প্রমাণ কর যে, $x+y=π$', "BUET'02-03; RUET'18-19", [
 r'$2sin\frac{x+y}{2}cos\frac{x-y}{2}=1$   ...(i);       $2cos\frac{x+y}{2}cos\frac{x-y}{2}=0$   ...(ii)',
 r'(i) এর ডানপক্ষ $1≠0$  ⇒  $cos\frac{x-y}{2}≠0$;   তাই (ii) থেকে  $cos\frac{x+y}{2}=0$',
 r'⇒  $\frac{x+y}{2}=\frac{π}{2}$  ⇒  $[[x+y=π]]$'])

# ------------------------------------------------------------ কৌশল ৫
D += [('C', '৫.৬  কৌশল ৫ : বর্গ করে যোগ')]

X('লিখিত 24', r'$sinx+siny=a$ এবং $cosx+cosy=b$ হলে দেখাও যে, $sin\frac{1}{2}(x-y)=±\frac{1}{2}\sqrt{4-a^{2}-b^{2}}$', "BUET'16-17", [
 r'বর্গ করে যোগ:   $a^{2}+b^{2}=(sin^{2}x+cos^{2}x)+(sin^{2}y+cos^{2}y)+2(cosx\,cosy+sinx\,siny)$',
 r'$=2+2cos(x-y)$  ⇒  $cos(x-y)=\frac{a^{2}+b^{2}-2}{2}$',
 r'$cos(x-y)=1-2sin^{2}\frac{x-y}{2}$  ⇒  $2sin^{2}\frac{x-y}{2}=1-\frac{a^{2}+b^{2}-2}{2}=\frac{4-a^{2}-b^{2}}{2}$',
 r'⇒  $sin^{2}\frac{x-y}{2}=\frac{4-a^{2}-b^{2}}{4}$  ⇒  $[[sin\frac{1}{2}(x-y)=±\frac{1}{2}\sqrt{4-a^{2}-b^{2}}]]$'])

X('লিখিত 31', r'$cos(β-γ)+cos(γ-α)+cos(α-β)=-\frac{3}{2}$ হলে দেখাও যে, $Σcosα=0$ এবং $Σsinα=0$', '', [
 r'$(cosα+cosβ+cosγ)^{2}+(sinα+sinβ+sinγ)^{2}$',
 r'$=(cos^{2}α+sin^{2}α)+(cos^{2}β+sin^{2}β)+(cos^{2}γ+sin^{2}γ)+2\{cos(α-β)+cos(β-γ)+cos(γ-α)\}$',
 r'(কারণ $2cosα\,cosβ+2sinα\,sinβ=2cos(α-β)$, এভাবে বাকি জোড়গুলোও)',
 r'$=3+2(-\frac{3}{2})=0$',
 r'দুটি বাস্তব সংখ্যার বর্গের যোগফল $0$  ⇒  প্রত্যেকটি $0$  ⇒  $[[Σcosα=0]]$ এবং $[[Σsinα=0]]$'])

X('লিখিত 33', r'$\sqrt{2}\,cosA=cosB+cos^{3}B$ এবং $\sqrt{2}\,sinA=sinB-sin^{3}B$ হলে দেখাও যে, $sin(A-B)=±\frac{1}{3}$', '', [
 r'বর্গ করে যোগ:   $2=cos^{2}B(1+cos^{2}B)^{2}+sin^{2}B(1-sin^{2}B)^{2}=cos^{2}B(1+cos^{2}B)^{2}+sin^{2}B\,cos^{4}B$',
 r'ধরি $cos^{2}B=c$:   $2=c(1+c)^{2}+(1-c)c^{2}=c+2c^{2}+c^{3}+c^{2}-c^{3}=3c^{2}+c$',
 r'⇒  $3c^{2}+c-2=0$  ⇒  $(3c-2)(c+1)=0$  ⇒  $c=\frac{2}{3}$   ($c=-1$ অসম্ভব)',
 r'∴  $cos^{2}B=\frac{2}{3}$,  $sin^{2}B=\frac{1}{3}$  ⇒  $sinB\,cosB=±\sqrt{\frac{2}{9}}=±\frac{\sqrt{2}}{3}$',
 r'$\sqrt{2}\,sin(A-B)=\sqrt{2}\,sinA\,cosB-\sqrt{2}\,cosA\,sinB=(sinB-sin^{3}B)cosB-(cosB+cos^{3}B)sinB$',
 r'$=-sin^{3}B\,cosB-cos^{3}B\,sinB=-sinB\,cosB(sin^{2}B+cos^{2}B)=-sinB\,cosB=∓\frac{\sqrt{2}}{3}$',
 r'⇒  $[[sin(A-B)=±\frac{1}{3}]]$'])

# ------------------------------------------------------------ MCQ
D += [('C', '৫.৭  বহুনির্বাচনী (MCQ) : tan এর যোগ-বিয়োগ সূত্র')]

X('MCQ 2', r'$tan15°$ এর মান কত?    (a) $2-\sqrt{3}$    (b) $1-\sqrt{3}$    (c) $\sqrt{3}+1$    (d) $\sqrt{3}-2$', '', [
 r'$tan15°=tan(45°-30°)=\frac{tan45°-tan30°}{1+tan45°\,tan30°}=\frac{1-\frac{1}{\sqrt{3}}}{1+\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}-1}{\sqrt{3}+1}$   (লব-হরকে $\sqrt{3}$ দিয়ে গুণ করে)',
 r'$=\frac{(\sqrt{3}-1)(\sqrt{3}-1)}{(\sqrt{3}+1)(\sqrt{3}-1)}=\frac{3+1-2\sqrt{3}}{3-1}=\frac{4-2\sqrt{3}}{2}=[[2-\sqrt{3}]]$     ⇒  উত্তর **(a)**'])

X('MCQ 4', r'$tan17°+tan28°+tan17°\,tan28°$ এর মান কত?    (a) $1$    (b) $-1$    (c) $\sqrt{3}$    (d) $\frac{1}{\sqrt{3}}$', '', [
 r'$17°+28°=45°$  ⇒  $\frac{tan17°+tan28°}{1-tan17°\,tan28°}=tan45°=1$',
 r'⇒  $tan17°+tan28°=1-tan17°\,tan28°$  ⇒  রাশি $=[[1]]$     ⇒  উত্তর **(a)**'])

X('MCQ 3', r'$tan20°+2tan50°=?$    (a) $tan50°$    (b) $tan70°$    (c) $tan25°$    (d) $cot25°$', '', [
 r'$70°=50°+20°$  ⇒  $tan70°=\frac{tan50°+tan20°}{1-tan50°\,tan20°}$  ⇒  $tan70°-tan70°\,tan50°\,tan20°=tan50°+tan20°$',
 r'$tan70°\,tan20°=tan70°\,cot70°=1$  ⇒  $tan70°-tan50°=tan50°+tan20°$',
 r'⇒  $tan20°+2tan50°=[[tan70°]]$     ⇒  উত্তর **(b)**'])

X('MCQ 1', r'$x$ দ্বিতীয় চতুর্ভাগে অবস্থিত, $sinx=\frac{5}{13}$ এবং $tany=\frac{15}{8}$ হলে $tan(x-y)=?$    (a) $-\frac{140}{171}$    (b) $\frac{21}{221}$    (c) $-\frac{220}{21}$    (d) None', "BUET'24-25", [
 r'২য় চতুর্ভাগে cos ঋণাত্মক  ⇒  $cosx=-\frac{12}{13}$  ⇒  $tanx=-\frac{5}{12}$',
 r'$tan(x-y)=\frac{-\frac{5}{12}-\frac{15}{8}}{1+(-\frac{5}{12})(\frac{15}{8})}=\frac{-\frac{55}{24}}{\frac{21}{96}}=-\frac{55}{24}×\frac{96}{21}=[[-\frac{220}{21}]]$     ⇒  উত্তর **(c)**'])

X('MCQ 23', r'$tanθ=\frac{5}{12}$ এবং $cosθ$ ঋণাত্মক হলে $\frac{sinθ+cos(-θ)}{sec(-θ)+tanθ}$ এর মান কত?    (a) $\sqrt{313}$    (b) $-\frac{14}{39}$    (c) $\frac{21}{26}$    (d) $\frac{14}{39}$    (e) $\frac{51}{26}$', "CKRUET'22-23", [
 r'tan ধনাত্মক, cos ঋণাত্মক  ⇒  $θ$ তৃতীয় চতুর্ভাগে  ⇒  $sinθ=-\frac{5}{13}$,  $cosθ=-\frac{12}{13}$,  $secθ=-\frac{13}{12}$',
 r'রাশি $=\frac{sinθ+cosθ}{secθ+tanθ}=\frac{-\frac{17}{13}}{-\frac{13}{12}+\frac{5}{12}}=\frac{-\frac{17}{13}}{-\frac{2}{3}}=\frac{17}{13}×\frac{3}{2}=[[\frac{51}{26}]]$     ⇒  উত্তর **(e)**'])

X('MCQ 11', r'$cosec(x-y)$ এর মান কোনটি?    (a) $cosx-cosy$    (b) $sinx-siny$    (c) $tanx-tany$    (d) $\frac{sinx-siny}{cosx+cosy}$    (e) $\frac{secx\,secy}{tanx-tany}$', "KUET'18-19", [
 r'$tanx-tany=\frac{sinx\,cosy-cosx\,siny}{cosx\,cosy}=\frac{sin(x-y)}{cosx\,cosy}$',
 r'⇒  $\frac{secx\,secy}{tanx-tany}=\frac{1}{cosx\,cosy}×\frac{cosx\,cosy}{sin(x-y)}=\frac{1}{sin(x-y)}=[[cosec(x-y)]]$     ⇒  উত্তর **(e)**'])

X('MCQ 22', r'$tanα-tanβ=p$, $cotβ-cotα=q$ এবং $α-β=θ$ হলে $cotθ$ এর মান কত?    (a) $\frac{1}{p}-\frac{1}{q}$    (b) $\frac{1}{q}-\frac{1}{p}$    (c) $\frac{1}{p}+\frac{1}{q}$    (d) $1-\frac{p}{q}$', "BUTEX'15-16; KUET'12-13", [
 r'$cotβ-cotα=\frac{tanα-tanβ}{tanα\,tanβ}$  ⇒  $q=\frac{p}{tanα\,tanβ}$  ⇒  $tanα\,tanβ=\frac{p}{q}$',
 r'$cotθ=\frac{1+tanα\,tanβ}{tanα-tanβ}=\frac{1+\frac{p}{q}}{p}=[[\frac{1}{p}+\frac{1}{q}]]$     ⇒  উত্তর **(c)**'])

D += [('C', '৫.৮  বহুনির্বাচনী (MCQ) : যোগফল ↔ গুণফল ও সরলীকরণ')]

X('MCQ 12', r'$sinx\,sin(x+30°)+cosx\,cos(x+30°)=?$    (a) $\frac{1}{2}$    (b) $1$    (c) $\frac{\sqrt{3}}{2}$    (d) $0$', "IUT'14-15, 08-09", [
 r'রাশি $=cos(x+30°)\,cosx+sin(x+30°)\,sinx=cos\{(x+30°)-x\}=cos30°=[[\frac{\sqrt{3}}{2}]]$     ⇒  উত্তর **(c)**'])

X('MCQ 6', r'$cos(60°-θ)+cos(60°+θ)-cosθ=?$    (a) $1$    (b) $0$    (c) $-1$    (d) $\frac{1}{2}$', '', [
 r'$cos(60°-θ)+cos(60°+θ)=2cos60°\,cosθ=2·\frac{1}{2}cosθ=cosθ$  ⇒  রাশি $=cosθ-cosθ=[[0]]$     ⇒  উত্তর **(b)**'])

X('MCQ 9', r'$sin(A-30°)+sin(150°+A)=?$    (a) $1$    (b) $2$    (c) $0$    (d) $3$', "BUET'24-25", [
 r'$sin(150°+A)=sin\{180°-(30°-A)\}=sin(30°-A)=-sin(A-30°)$  ⇒  রাশি $=[[0]]$     ⇒  উত্তর **(c)**'])

X('MCQ 5', r'$cos70°-cos10°+sin40°=?$    (a) $2$    (b) $-1$    (c) $1$    (d) $0$', '', [
 r'$cos70°-cos10°=2sin\frac{70°+10°}{2}sin\frac{10°-70°}{2}=2sin40°\,sin(-30°)=-sin40°$',
 r'⇒  রাশি $=-sin40°+sin40°=[[0]]$     ⇒  উত্তর **(d)**'])

X('MCQ 7', r'$\frac{cos27°-cos63°}{cos27°+cos63°}=?$    (a) $sin18°$    (b) $tan18°$    (c) $cos18°$    (d) $tan15°$    (e) $cot15°$', "RUET'10-11", [
 r'$cos63°=cos(90°-27°)=sin27°$  ⇒  রাশি $=\frac{cos27°-sin27°}{cos27°+sin27°}=\frac{1-tan27°}{1+tan27°}$   (লব-হরকে $cos27°$ দিয়ে ভাগ)',
 r'$=\frac{tan45°-tan27°}{1+tan45°\,tan27°}=tan(45°-27°)=[[tan18°]]$     ⇒  উত্তর **(b)**'])

X('MCQ 10', r'$sin18°+cos18°$ এর মান নির্ণয় কর।    (a) $sin36°$    (b) $-\sqrt{2}\,cos27°$    (c) $(\frac{1}{\sqrt{2}})sin27°$    (d) $\sqrt{2}\,cos27°$', "BUET'24-25", [
 r'$cos18°=sin72°$  ⇒  $sin18°+sin72°=2sin45°\,cos27°=2·\frac{1}{\sqrt{2}}cos27°=[[\sqrt{2}\,cos27°]]$     ⇒  উত্তর **(d)**'])

X('MCQ 8', r'$cos^{2}(x+y)+cos^{2}(x-y)-1=?$    (a) $cos^{2}2x-sin^{2}2y$    (b) $2cosx\,cosy$    (c) $cos2x\,cos2y$    (d) $0$', '', [
 r'রাশি $=cos^{2}(x+y)-\{1-cos^{2}(x-y)\}=cos^{2}(x+y)-sin^{2}(x-y)$',
 r'সূত্র: $cos(A+B)\,cos(A-B)=(cosA\,cosB-sinA\,sinB)(cosA\,cosB+sinA\,sinB)=cos^{2}A\,cos^{2}B-sin^{2}A\,sin^{2}B$',
 r'$=cos^{2}A(1-sin^{2}B)-(1-cos^{2}A)sin^{2}B=cos^{2}A-sin^{2}B$',
 r'$A=x+y$, $B=x-y$ বসিয়ে:  রাশি $=cos\{(x+y)+(x-y)\}\,cos\{(x+y)-(x-y)\}=[[cos2x\,cos2y]]$     ⇒  উত্তর **(c)**'])

X('MCQ 13', r'$A+B=\frac{π}{2}$ হলে $cos^{2}A-cos^{2}B$ এর মান কত?    (a) $sin(A-B)$    (b) $sin(B-A)$    (c) $cos(B-A)$    (d) $-cos(B-A)$    (e) $1$', "KUET'11-12", [
 r'$cos^{2}A-cos^{2}B=(1-sin^{2}A)-(1-sin^{2}B)=sin^{2}B-sin^{2}A=sin(B+A)\,sin(B-A)$',
 r'$A+B=\frac{π}{2}$  ⇒  $sin(A+B)=1$  ⇒  রাশি $=[[sin(B-A)]]$     ⇒  উত্তর **(b)**'])

X('MCQ 14', r'$x=4cos(t+\frac{π}{6})$, $y=2sint$, $0≤t≤2π$ হলে $x+y=?$    (a) $1\sqrt{3}\,sint$    (b) $2\sqrt{3}\,cost$    (c) $2\sqrt{3}\,sint$    (d) $1\sqrt{3}\,cost$', "IUT'18-19", [
 r'$x=4(cost\,cos\frac{π}{6}-sint\,sin\frac{π}{6})=4(\frac{\sqrt{3}}{2}cost-\frac{1}{2}sint)=2\sqrt{3}\,cost-2sint$',
 r'$x+y=2\sqrt{3}\,cost-2sint+2sint=[[2\sqrt{3}\,cost]]$     ⇒  উত্তর **(b)**'])

X('MCQ 17', r'$2cos(\frac{π}{13})cos(\frac{9π}{13})+cos(\frac{3π}{13})+cos(\frac{5π}{13})$ এর মান—    (a) $1$    (b) $-1$    (c) $\frac{1}{2}$    (d) $0$', "IUT'11-12", [
 r'$2cos\frac{π}{13}cos\frac{9π}{13}=cos\frac{10π}{13}+cos\frac{8π}{13}$',
 r'$cos\frac{10π}{13}=cos(π-\frac{3π}{13})=-cos\frac{3π}{13}$;      $cos\frac{8π}{13}=cos(π-\frac{5π}{13})=-cos\frac{5π}{13}$',
 r'⇒  রাশি $=-cos\frac{3π}{13}-cos\frac{5π}{13}+cos\frac{3π}{13}+cos\frac{5π}{13}=[[0]]$     ⇒  উত্তর **(d)**'])

X('MCQ 15', r'$A$ এর কোন মানের জন্য $cosA\,sin(A-\frac{π}{6})$ এর মান বৃহত্তম হবে?    (a) $\frac{π}{2}$    (b) $\frac{π}{3}$    (c) $\frac{π}{4}$    (d) None', "CUET'14-15", [
 r'$cosA\,sin(A-\frac{π}{6})=\frac{1}{2}\{sin(2A-\frac{π}{6})+sin(-\frac{π}{6})\}=\frac{1}{2}sin(2A-\frac{π}{6})-\frac{1}{4}$',
 r'বৃহত্তম যখন $sin(2A-\frac{π}{6})=1$  ⇒  $2A-\frac{π}{6}=\frac{π}{2}$  ⇒  $A=[[\frac{π}{3}]]$     ⇒  উত্তর **(b)**'])

D += [('C', '৫.৯  বহুনির্বাচনী (MCQ) : শর্তসাপেক্ষ')]

X('MCQ 16', r'$cos(A+B)\,sin(C+D)=cos(A-B)\,sin(C-D)$ হলে $tanD$ এর মান কোনটি?    (a) $tanA\,tanB\,tanC$    (b) $cotA\,cotB\,cotC$    (c) $sinA\,sinB\,sinC$    (d) $cosA\,cosB\,cosC$    (e) $secA\,secB\,secC$', "KUET'15-16", [
 r'$\frac{cos(A+B)}{cos(A-B)}=\frac{sin(C-D)}{sin(C+D)}$;   যোজন-বিয়োজন:   $\frac{cos(A-B)+cos(A+B)}{cos(A-B)-cos(A+B)}=\frac{sin(C+D)+sin(C-D)}{sin(C+D)-sin(C-D)}$',
 r'$cos(A-B)+cos(A+B)=2cosA\,cosB$;   $cos(A-B)-cos(A+B)=2sinA\,sinB$;   $sin(C+D)+sin(C-D)=2sinC\,cosD$;   $sin(C+D)-sin(C-D)=2cosC\,sinD$',
 r'⇒  $\frac{cosA\,cosB}{sinA\,sinB}=\frac{sinC\,cosD}{cosC\,sinD}$  ⇒  $cotA\,cotB=\frac{tanC}{tanD}$  ⇒  $tanD=\frac{tanC}{cotA\,cotB}=[[tanA\,tanB\,tanC]]$     ⇒  উত্তর **(a)**'])

X('MCQ 20', r'$sinA+cosA=sinB+cosB$ হলে নিচের কোনটি সঠিক?    (a) $A-B=\frac{π}{4}$    (b) $A+B=\frac{π}{6}$    (c) $A+B=\frac{π}{2}$    (d) $A-B=\frac{π}{2}$', "BUTEX'14-15", [
 r'$sinA-sinB=cosB-cosA$  ⇒  $2cos\frac{A+B}{2}sin\frac{A-B}{2}=2sin\frac{A+B}{2}sin\frac{A-B}{2}$',
 r'$A≠B$ ⇒ $sin\frac{A-B}{2}≠0$;  উভয়পক্ষ থেকে কেটে:   $cos\frac{A+B}{2}=sin\frac{A+B}{2}$',
 r'⇒  $tan\frac{A+B}{2}=1=tan\frac{π}{4}$  ⇒  $\frac{A+B}{2}=\frac{π}{4}$  ⇒  $[[A+B=\frac{π}{2}]]$     ⇒  উত্তর **(c)**'])

X('MCQ 18', r'$sin3x+sin3y=3$ এবং $cos3x+cos3y=0$ হলে $x$ ও $y$ এর মধ্যে কোন সম্পর্কটি সঠিক?    (a) $x+y=0$    (b) $x+y=\frac{π}{2}$    (c) $x+y=\frac{3π}{2}$    (d) $x+y=π$    (e) $x+y=\frac{π}{3}$', "RUET'25-26; CKRUET'23-24", [
 r'$cos3x+cos3y=2cos\frac{3(x+y)}{2}cos\frac{3(x-y)}{2}=0$',
 r'$sin3x+sin3y=2sin\frac{3(x+y)}{2}cos\frac{3(x-y)}{2}≠0$  ⇒  $cos\frac{3(x-y)}{2}≠0$',
 r'⇒  $cos\frac{3(x+y)}{2}=0$  ⇒  $\frac{3(x+y)}{2}=\frac{π}{2}$  ⇒  $[[x+y=\frac{π}{3}]]$     ⇒  উত্তর **(e)**',
 r'দ্রষ্টব্য: $sin3x+sin3y$ এর মান কখনো $2$ এর বেশি হয় না, তাই প্রশ্নের "$=3$" ত্রুটিপূর্ণ;  সমাধানে শুধু "$≠0$" অংশটুকু লাগে'])

X('MCQ 19', r'$sinα+sinβ=a$ এবং $cosα+cosβ=b$ হলে $cos(α-β)$ এর মান কত?    (a) $\frac{a^{2}+b^{2}+2}{2}$    (b) $\frac{a^{2}+b^{2}-2}{2}$    (c) $\frac{a^{2}-b^{2}-2}{2}$    (d) $\frac{a^{2}-b^{2}+2}{2}$', "CUET'14-15", [
 r'বর্গ করে যোগ:   $a^{2}+b^{2}=(sin^{2}α+cos^{2}α)+(sin^{2}β+cos^{2}β)+2(cosα\,cosβ+sinα\,sinβ)$',
 r'$=1+1+2cos(α-β)=2+2cos(α-β)$',
 r'⇒  $cos(α-β)=[[\frac{a^{2}+b^{2}-2}{2}]]$     ⇒  উত্তর **(b)**'])

X('MCQ 21', r'$cosx+cosy=a$ এবং $sinx+siny=b$ হলে $cos(x+y)$ এর মান কোনটি?    (a) $\frac{a-b}{a+b}$    (b) $\frac{a^{2}-b^{2}}{a^{2}+b^{2}}$    (c) $\frac{2a^{2}-b^{2}}{a^{2}+b^{2}}$    (d) $\frac{a^{3}+2b^{2}}{a^{3}-b^{2}}$    (e) $\frac{a^{2}+3b^{2}}{a^{2}-2b^{2}}$', "KUET'11-12, 10-11", [
 r'$a=2cos\frac{x+y}{2}cos\frac{x-y}{2}$,     $b=2sin\frac{x+y}{2}cos\frac{x-y}{2}$  ⇒  $\frac{b}{a}=tan\frac{x+y}{2}$',
 r'$cos(x+y)=\frac{1-tan^{2}\frac{x+y}{2}}{1+tan^{2}\frac{x+y}{2}}=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$     ⇒  উত্তর **(b)**'])

