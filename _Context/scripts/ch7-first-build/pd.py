# -*- coding: utf-8 -*-
from core import S

# ======================================================= T-12 কোণ ও বাহু নির্ণয়
S(12, 2, 'গ', r'$ΔABC$ এ $s=\frac{a+b+c}{2}$ এবং $4s(s-b)=3ca$ হলে $∠B$ এর মান নির্ণয় কর।', [
    r'$2s=a+b+c$, $2(s-b)=a+c-b$   ⇒   $4s(s-b)=(a+c+b)(a+c-b)=(a+c)^{2}-b^{2}$',
    r'$(a+c)^{2}-b^{2}=3ca$   ⇒   $c^{2}+a^{2}-b^{2}=ca$',
    r'কোসাইন সূত্র:  $cosB=\frac{c^{2}+a^{2}-b^{2}}{2ca}=\frac{ca}{2ca}=\frac{1}{2}$   ⇒   $[[∠B=\frac{π}{3}=60°]]$'])

S(12, 3, 'গ', r'$ΔLMN$ এ $l=\sqrt{m^{2}+n^{2}-\sqrt{2}mn}$ হলে $∠M+∠N$ এর মান নির্ণয় কর।', [
    r'$l^{2}=m^{2}+n^{2}-\sqrt{2}mn$   ⇒   $m^{2}+n^{2}-l^{2}=\sqrt{2}mn$',
    r'$cosL=\frac{m^{2}+n^{2}-l^{2}}{2mn}=\frac{\sqrt{2}mn}{2mn}=\frac{1}{\sqrt{2}}$   ⇒   $L=45°$',
    r'∴  $∠M+∠N=180°-45°=[[135°]]$'])

S(12, 16, 'খ', r'চিত্রে $O$ থেকে $12$ কি.মি. উত্তরে $A$; $OB=9$ কি.মি., $ON\parallel BN′$ এবং $∠OBN′=45°$। $AB$ দূরত্ব নির্ণয় কর।', [
    r'$ON\parallel BN′$ এবং $OB$ ছেদক  ⇒  একই পার্শ্বস্থ অন্তঃস্থ কোণ:  $∠AOB+∠OBN′=180°$  ⇒  $∠AOB=135°$',
    r'$ΔAOB$ এ কোসাইন সূত্র:  $AB^{2}=OA^{2}+OB^{2}-2·OA·OB·cos135°$',
    r'$=144+81-2·12·9·(-\frac{1}{\sqrt{2}})=225+108\sqrt{2}=377.735$',
    r'∴  $AB=\sqrt{377.735}≈[[19.44]]$ কি.মি.'], 'q16', 3.4)

S(12, 16, 'গ', r'$ΔPQR$ এ $n=PQ$, $m=PR$, $l=QR$, $T=l+m+n$। $\frac{1}{T-m}+\frac{1}{T-l}=\frac{3}{T}$ হলে $R$ কোণ নির্ণয় কর।', [
    r'$T-m=l+n$,  $T-l=m+n$   ⇒   $\frac{1}{l+n}+\frac{1}{m+n}=\frac{3}{l+m+n}$',
    r'$\frac{l+m+2n}{(l+n)(m+n)}=\frac{3}{l+m+n}$   ⇒   $(l+m+2n)(l+m+n)=3(l+n)(m+n)$',
    r'বামপক্ষ $=(l+m)^{2}+3n(l+m)+2n^{2}$;    ডানপক্ষ $=3lm+3n(l+m)+3n^{2}$',
    r'⇒  $l^{2}+2lm+m^{2}+2n^{2}=3lm+3n^{2}$   ⇒   $l^{2}+m^{2}-n^{2}=lm$',
    r'$R$ এর বিপরীত বাহু $n$:  $cosR=\frac{l^{2}+m^{2}-n^{2}}{2lm}=\frac{1}{2}$   ⇒   $[[R=60°]]$'])

S(12, 23, 'ক', r'একটি ত্রিভুজের বাহুগুলো $3a$, $5a$, $7a$ হলে বৃহত্তম কোণটি নির্ণয় কর।', [
    r'বৃহত্তম বাহু $7a$ এর বিপরীত কোণ বৃহত্তম; ধরি $θ$',
    r'$cosθ=\frac{(3a)^{2}+(5a)^{2}-(7a)^{2}}{2·3a·5a}=\frac{9+25-49}{30}=-\frac{1}{2}$   ⇒   $[[θ=120°]]$'])

S(12, 28, 'ক', r'$ΔABC$ এ $a=\sqrt{3}+1$, $b=\sqrt{3}-1$ এবং $C=60°$ হলে $c$ বাহুর দৈর্ঘ্য নির্ণয় কর।', [
    r'$c^{2}=a^{2}+b^{2}-2abcosC$;   $a^{2}+b^{2}=(4+2\sqrt{3})+(4-2\sqrt{3})=8$,   $ab=3-1=2$',
    r'$c^{2}=8-2·2·\frac{1}{2}=6$   ⇒   $[[c=\sqrt{6}]]$ একক'])

S(12, 32, 'গ', r'চিত্রে $ΔABC$ এ $AB=3$, $BC=4$, $∠B=\frac{π}{15}$। ত্রিভুজটির সমাধান কর।', [
    r'$B=\frac{180°}{15}=12°$,  $c=3$,  $a=4$;   কোসাইন সূত্র:  $b^{2}=c^{2}+a^{2}-2cacosB$',
    r'$b^{2}=9+16-24cos12°=25-24(0.97815)=1.52446$   ⇒   $b≈1.2347$',
    r'সাইন সূত্র:  $sinC=\frac{csinB}{b}=\frac{3(0.20791)}{1.2347}=0.50518$   ⇒   $C≈30.34°$  ($c<a$ বলে $C$ সূক্ষ্মকোণ)',
    r'$A=180°-12°-30.34°=137.66°$',
    r'∴  $[[b≈1.235,\; C≈30°20′,\; A≈137°40′]]$'], 'q32', 5.2)

S(12, 33, 'ক', r'$ΔABC$ এ $b=4$ সে.মি., $c=3$ সে.মি., $C=30°$ হলে $B$ কোণের মান নির্ণয় কর।', [
    r'সাইন সূত্র:  $\frac{b}{sinB}=\frac{c}{sinC}$   ⇒   $sinB=\frac{bsinC}{c}=\frac{4×0.5}{3}=\frac{2}{3}$',
    r'$B=sin^{-1}\frac{2}{3}=41.81°$  অথবা  $180°-41.81°=138.19°$',
    r'$b>c$ বলে $B>C$; উভয় মানেই $B+C<180°$ ⇒ দুইটি সমাধানই গ্রহণযোগ্য:  $[[B≈41°49′\text{ বা }138°11′]]$'])

S(12, 41, 'গ', r'$ΔPQR$ এ $p=2q$ এবং $P=3Q$ হলে $R$ এর মান নির্ণয় কর।', [
    r'সাইন সূত্র:  $\frac{sinP}{sinQ}=\frac{p}{q}=2$   ⇒   $sin3Q=2sinQ$',
    r'$3sinQ-4sin^{3}Q=2sinQ$   ⇒   $sinQ(1-4sin^{2}Q)=0$;   $sinQ\ne 0$  ⇒  $sinQ=\frac{1}{2}$  ⇒  $Q=30°$',
    r'$P=90°$   ⇒   $R=180°-90°-30°=[[60°]]$'])

S(12, 42, 'খ', r'$ΔABC$ এ $a=\sqrt{b^{2}+bc+c^{2}}$ হলে সূক্ষ্মকোণদ্বয়ের যোগফল নির্ণয় কর।', [
    r'$a^{2}=b^{2}+bc+c^{2}$  ⇒  $b^{2}+c^{2}-a^{2}=-bc$',
    r'$cosA=\frac{b^{2}+c^{2}-a^{2}}{2bc}=-\frac{1}{2}$   ⇒   $A=120°$ (স্থূলকোণ)',
    r'∴  সূক্ষ্মকোণদ্বয়ের যোগফল $B+C=180°-120°=[[60°]]$'])

S(12, 43, 'গ', r'$ΔABC$ এ $a=\sqrt{3}+1$, $b=\sqrt{3}-1$, $C=60°$ হলে ত্রিভুজটির সমাধান কর।', [
    r'$c^{2}=a^{2}+b^{2}-2abcosC=8-2·2·\frac{1}{2}=6$   ⇒   $c=\sqrt{6}$',
    r'ট্যানজেন্ট সূত্র:  $tan\frac{A-B}{2}=\frac{a-b}{a+b}cot\frac{C}{2}=\frac{2}{2\sqrt{3}}·cot30°=\frac{1}{\sqrt{3}}·\sqrt{3}=1$',
    r'$\frac{A-B}{2}=45°$  ⇒  $A-B=90°$;   $A+B=120°$   ⇒   $A=105°$, $B=15°$',
    r'∴  $[[c=\sqrt{6},\; A=105°,\; B=15°]]$'])

S(12, 48, 'খ', r'চিত্রে $ΔABC$ এ $BC=2$, $∠C=120°$, $∠A=θ$, $∠B=2θ$। $b$ এবং $c$ এর মান নির্ণয় কর।', [
    r'$θ+2θ+120°=180°$  ⇒  $θ=20°$;   $A=20°$, $B=40°$, $a=2$',
    r'সাইন সূত্র:  $b=\frac{asinB}{sinA}=\frac{2sin40°}{sin20°}=\frac{2·2sin20°cos20°}{sin20°}=4cos20°≈3.759$',
    r'$c=\frac{asinC}{sinA}=\frac{2sin120°}{sin20°}=\frac{\sqrt{3}}{sin20°}≈5.064$',
    r'∴  $[[b=4cos20°≈3.76,\; c=\sqrt{3}cosec20°≈5.06]]$'], 'q48', 6.0)

S(12, 50, 'ক', r'$ΔPQR$ এর বাহু $p, q, r$ এবং $p^{2}+q^{2}-r^{2}=\sqrt{2}pq$ হলে $R$ কোণের মান নির্ণয় কর।', [
    r'$cosR=\frac{p^{2}+q^{2}-r^{2}}{2pq}=\frac{\sqrt{2}pq}{2pq}=\frac{1}{\sqrt{2}}$   ⇒   $[[R=45°]]$'])

S(12, 53, 'গ', r'$ABC$ ত্রিভুজের পরিসীমা $2s$ এবং $4s(s-b)=3ca$ হলে $∠B$ এর মান কত?', [
    r'$4s(s-b)=(a+b+c)(a+c-b)=(a+c)^{2}-b^{2}=3ca$   ⇒   $a^{2}+c^{2}-b^{2}=ca$',
    r'$cosB=\frac{a^{2}+c^{2}-b^{2}}{2ca}=\frac{1}{2}$   ⇒   $[[B=60°]]$'])

S(12, 55, 'গ', r'$ΔPQS$ এ $\frac{1}{PQ+PS}=\frac{3}{PS+PQ+QS}-\frac{1}{PS+QS}$ হলে $∠Q$ নির্ণয় কর।', [
    r'ধরি $PQ=s$, $PS=q$, $QS=p$  ($q$ হলো $∠Q$ এর বিপরীত বাহু)   ⇒   $\frac{1}{s+q}+\frac{1}{q+p}=\frac{3}{p+q+s}$',
    r'$(p+2q+s)(p+q+s)=3(s+q)(q+p)$   ⇒   $(p+s)^{2}+3q(p+s)+2q^{2}=3ps+3q(p+s)+3q^{2}$',
    r'⇒  $p^{2}+s^{2}-q^{2}=ps$   ⇒   $cosQ=\frac{p^{2}+s^{2}-q^{2}}{2ps}=\frac{1}{2}$   ⇒   $[[∠Q=60°]]$'])

# ======================================================= T-13 ক্ষেত্রফল, R, r
S(13, 4, 'ক', r'$ΔABC$ এ $a=2.5$, $c=3.5$ এবং $B=30°$ হলে ত্রিভুজটির ক্ষেত্রফল নির্ণয় কর।', [
    r'$Δ=\frac{1}{2}ca\,sinB=\frac{1}{2}×3.5×2.5×\frac{1}{2}=[[2.1875]]$ বর্গ একক'])

S(13, 7, 'গ', r'$ΔABC$ এ $B=45°$, $C=60°$ এবং $a=\sqrt{3}+1$ সে.মি. হলে ক্ষেত্রফল নির্ণয় কর।', [
    r'$A=180°-45°-60°=75°$;   $sin75°=sin(45°+30°)=\frac{\sqrt{3}+1}{2\sqrt{2}}$',
    r'সাইন সূত্র:  $b=\frac{asinB}{sinA}=(\sqrt{3}+1)·\frac{1}{\sqrt{2}}÷\frac{\sqrt{3}+1}{2\sqrt{2}}=(\sqrt{3}+1)·\frac{1}{\sqrt{2}}·\frac{2\sqrt{2}}{\sqrt{3}+1}=2$',
    r'$Δ=\frac{1}{2}absinC=\frac{1}{2}(\sqrt{3}+1)·2·\frac{\sqrt{3}}{2}=\frac{(\sqrt{3}+1)\sqrt{3}}{2}=[[\frac{3+\sqrt{3}}{2}]]$ বর্গ সে.মি.'])

S(13, 9, 'গ', r'$ΔPQR$ এ $PQ=10$, $QR=6$, $RP=8$। অন্তর্বৃত্তের ব্যাসার্ধ $r_{1}$ ও পরিবৃত্তের ব্যাসার্ধ $r_{2}$ হলে দেখাও যে, $r_{1}:r_{2}=2:5$', [
    r'$6^{2}+8^{2}=100=10^{2}$  ⇒  সমকোণী ত্রিভুজ;   $Δ=\frac{1}{2}·6·8=24$,   $s=\frac{10+6+8}{2}=12$',
    r'$r_{1}=\frac{Δ}{s}=\frac{24}{12}=2$;    $r_{2}=\frac{abc}{4Δ}=\frac{10·6·8}{96}=5$',
    r'∴  $[[r_{1}:r_{2}=2:5]]$'])

S(13, 11, 'গ', r'ত্রিভুজের $B=30°$, $A=45°$ এবং $c=\sqrt{3}+1$ সে.মি. হলে ক্ষেত্রফল নির্ণয় কর।', [
    r'$C=180°-45°-30°=105°$;   $sin105°=sin(180°-75°)=sin75°=\frac{\sqrt{3}+1}{2\sqrt{2}}$',
    r'সাইন সূত্র:  $a=\frac{csinA}{sinC}=(\sqrt{3}+1)·\frac{1}{\sqrt{2}}÷\frac{\sqrt{3}+1}{2\sqrt{2}}=(\sqrt{3}+1)·\frac{1}{\sqrt{2}}·\frac{2\sqrt{2}}{\sqrt{3}+1}=2$',
    r'$Δ=\frac{1}{2}ca\,sinB=\frac{1}{2}(\sqrt{3}+1)·2·\frac{1}{2}=[[\frac{\sqrt{3}+1}{2}]]$ বর্গ সে.মি.  ($≈1.366$)'])

S(13, 24, 'গ', r'ত্রিভুজে $AB=3$, $AC=4$, $BC=\sqrt{13}$। $∠A$ এর সাহায্যে ক্ষেত্রফল নির্ণয় কর।', [
    r'$cosA=\frac{AB^{2}+AC^{2}-BC^{2}}{2·AB·AC}=\frac{9+16-13}{24}=\frac{1}{2}$   ⇒   $A=60°$',
    r'$Δ=\frac{1}{2}·AB·AC·sinA=\frac{1}{2}·3·4·\frac{\sqrt{3}}{2}=[[3\sqrt{3}]]$ বর্গ একক'])

S(13, 27, 'গ', r'$ΔABC$ এ $B=45°$, $C=60°$ এবং $a=\sqrt{3}+1$ সে.মি. হলে ক্ষেত্রফল নির্ণয় কর।', [
    r'$A=75°$;   সাইন সূত্র:  $b=\frac{asinB}{sinA}=(\sqrt{3}+1)·\frac{1}{\sqrt{2}}·\frac{2\sqrt{2}}{\sqrt{3}+1}=2$',
    r'$Δ=\frac{1}{2}absinC=\frac{1}{2}(\sqrt{3}+1)·2·\frac{\sqrt{3}}{2}=[[\frac{3+\sqrt{3}}{2}]]$ বর্গ সে.মি.'])

S(13, 31, 'গ', r'$ΔABC$ এ $AB=\sqrt{5}$, $AC=\sqrt{2}-1$, $BC=\sqrt{2}+1$। $∠C$ নির্ণয় কর এবং দেখাও যে, ক্ষেত্রফল $\frac{\sqrt{3}}{4}$ বর্গ একক।', [
    r'$a=\sqrt{2}+1$, $b=\sqrt{2}-1$, $c=\sqrt{5}$;   $a^{2}+b^{2}=(3+2\sqrt{2})+(3-2\sqrt{2})=6$,   $ab=1$',
    r'$cosC=\frac{a^{2}+b^{2}-c^{2}}{2ab}=\frac{6-5}{2}=\frac{1}{2}$   ⇒   $C=60°$',
    r'$Δ=\frac{1}{2}absinC=\frac{1}{2}·1·\frac{\sqrt{3}}{2}=[[\frac{\sqrt{3}}{4}]]$ বর্গ একক'])

S(13, 41, 'খ', r'ত্রিভুজে $AB=8$ সে.মি., $AC=7$ সে.মি., $BC=13$ সে.মি.। $∠A$ এর সাহায্যে ক্ষেত্রফল নির্ণয় কর।', [
    r'$cosA=\frac{8^{2}+7^{2}-13^{2}}{2·8·7}=\frac{64+49-169}{112}=-\frac{1}{2}$   ⇒   $A=120°$',
    r'$Δ=\frac{1}{2}·8·7·sin120°=28·\frac{\sqrt{3}}{2}=[[14\sqrt{3}]]$ বর্গ সে.মি.'])

S(13, 54, 'খ', r'চিত্রে কেন্দ্র $C$, ব্যাসার্ধ $CA=CB=4$ এবং জ্যা $AB=4\sqrt{2}$। ছায়াঘেরা অংশের (বৃত্তাংশ) ক্ষেত্রফল নির্ণয় কর।', [
    r'$CA^{2}+CB^{2}=16+16=32=(4\sqrt{2})^{2}$   ⇒   $∠ACB=90°=\frac{π}{2}$',
    r'বৃত্তকলার ক্ষেত্রফল $=\frac{1}{2}r^{2}θ=\frac{1}{2}·16·\frac{π}{2}=4π$',
    r'$ΔACB=\frac{1}{2}·4·4·sin90°=8$',
    r'ছায়াঘেরা অংশ $=4π-8≈[[4.566]]$ বর্গ একক'], 'q54', 3.6)

# ======================================================= T-14 প্রকৃতি ও শর্তসাপেক্ষ প্রমাণ
S(14, 1, 'গ', r'$ΔPQR$ এর অন্তঃকেন্দ্র $O$; $∠OPQ=α$, $∠OQR=β$, $∠ORP=θ$। দেখাও যে, $\frac{PR-PQ}{QR}cosα=sin(β-θ)$', [
    r'$α=\frac{P}{2}$, $β=\frac{Q}{2}$, $θ=\frac{R}{2}$;   $PR=q$, $PQ=r$, $QR=p$',
    r'সাইন সূত্র:  $\frac{q-r}{p}=\frac{sinQ-sinR}{sinP}=\frac{2cos\frac{Q+R}{2}sin\frac{Q-R}{2}}{2sin\frac{P}{2}cos\frac{P}{2}}$',
    r'$cos\frac{Q+R}{2}=sin\frac{P}{2}$   ⇒   $\frac{q-r}{p}=\frac{sin\frac{Q-R}{2}}{cos\frac{P}{2}}$',
    r'∴  $\frac{PR-PQ}{QR}cosα=sin\frac{Q-R}{2}=[[sin(β-θ)]]$'])

S(14, 5, 'খ', r'$ΔABC$ এ $A=60°$ হলে দেখাও যে, $\frac{b+c}{a}=2cos\frac{B-C}{2}$', [
    r'$\frac{b+c}{a}=\frac{sinB+sinC}{sinA}=\frac{2sin\frac{B+C}{2}cos\frac{B-C}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$   [$sin\frac{B+C}{2}=cos\frac{A}{2}$]',
    r'$A=60°$  ⇒  $sin30°=\frac{1}{2}$   ⇒   $[[\frac{b+c}{a}=2cos\frac{B-C}{2}]]$'])

S(14, 7, 'ক', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{a+b}{a-b}=tan\frac{A+B}{2}cot\frac{A-B}{2}$', [
    r'$\frac{a+b}{a-b}=\frac{sinA+sinB}{sinA-sinB}=\frac{2sin\frac{A+B}{2}cos\frac{A-B}{2}}{2cos\frac{A+B}{2}sin\frac{A-B}{2}}$',
    r'$=[[tan\frac{A+B}{2}cot\frac{A-B}{2}]]$'])

S(14, 9, 'খ', r'$ΔPQR$ এ $sinP+cosP=sinQ+cosQ$ হলে দেখাও যে, ত্রিভুজটি সমকোণী অথবা সমদ্বিবাহু।', [
    r'$sinP-sinQ=cosQ-cosP$   ⇒   $2cos\frac{P+Q}{2}sin\frac{P-Q}{2}=2sin\frac{P+Q}{2}sin\frac{P-Q}{2}$',
    r'$sin\frac{P-Q}{2}[cos\frac{P+Q}{2}-sin\frac{P+Q}{2}]=0$',
    r'হয় $sin\frac{P-Q}{2}=0$  ⇒  $P=Q$  (সমদ্বিবাহু)',
    r'অথবা $tan\frac{P+Q}{2}=1$  ⇒  $P+Q=90°$  ⇒  $R=90°$  (সমকোণী)   ⇒   $[[\text{সমকোণী অথবা সমদ্বিবাহু}]]$'])

S(14, 10, 'গ', r'ত্রিভুজে $A=15°$ হলে প্রমাণ কর যে, $b^{4}+c^{4}+a^{4}-\sqrt{3}b^{2}c^{2}=2a^{2}(b^{2}+c^{2})$', [
    r'কোসাইন সূত্র:  $b^{2}+c^{2}-a^{2}=2bc\,cosA$;   বর্গ করে:',
    r'$a^{4}+b^{4}+c^{4}+2b^{2}c^{2}-2a^{2}b^{2}-2a^{2}c^{2}=4b^{2}c^{2}cos^{2}A$',
    r'$⇒ a^{4}+b^{4}+c^{4}-2a^{2}(b^{2}+c^{2})=b^{2}c^{2}(4cos^{2}A-2)=2b^{2}c^{2}cos2A$',
    r'$A=15°$  ⇒  $2cos30°=\sqrt{3}$   ⇒   $[[b^{4}+c^{4}+a^{4}-\sqrt{3}b^{2}c^{2}=2a^{2}(b^{2}+c^{2})]]$'])

S(14, 12, 'খ', r'$ΔABC$ এ $(a+b+c)(b+c-a)=3bc$ হলে দেখাও যে, $\frac{b+c}{a}=2cos\frac{B-C}{2}$', [
    r'$(b+c)^{2}-a^{2}=3bc$  ⇒  $b^{2}+c^{2}-a^{2}=bc$  ⇒  $cosA=\frac{1}{2}$  ⇒  $A=60°$',
    r'$\frac{b+c}{a}=\frac{sinB+sinC}{sinA}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}=\frac{cos\frac{B-C}{2}}{sin30°}=[[2cos\frac{B-C}{2}]]$'])

S(14, 12, 'গ', r'$ΔABC$ এ প্রমাণ কর যে, $a^{3}cos(2C+A-π)+b^{3}cos(2A+B-π)=3abc-c^{3}cos(2B+C-π)$', [
    r'$2C+A-π=C-B$  [যেহেতু $A=π-B-C$];  একইভাবে $2A+B-π=A-C$,  $2B+C-π=B-A$',
    r'দেখাতে হবে:  $a^{3}cos(B-C)+b^{3}cos(C-A)+c^{3}cos(A-B)=3abc$',
    r'$a^{3}cos(B-C)=a^{2}·2RsinA\,cos(B-C)=a^{2}R·2sin(B+C)cos(B-C)=a^{2}R(sin2B+sin2C)$',
    r'$=a^{2}R(2sinBcosB+2sinCcosC)=a^{2}(bcosB+ccosC)$',
    r'যোগ:  $a^{2}bcosB+a^{2}ccosC+b^{2}ccosC+b^{2}acosA+c^{2}acosA+c^{2}bcosB$',
    r'$=ab(acosB+bcosA)+bc(bcosC+ccosB)+ca(ccosA+acosC)=ab·c+bc·a+ca·b=[[3abc]]$  [প্রক্ষেপণ সূত্র]'])

S(14, 15, 'গ', r'$ΔABC$ এ প্রমাণ কর যে, $BC\,cosC-BC\,cosB=(AC-AB)(1+cosA)$', [
    r'দেখাতে হবে:  $a(cosC-cosB)=(b-c)(1+cosA)$',
    r'$a(cosC-cosB)=2RsinA·2sin\frac{B+C}{2}sin\frac{B-C}{2}=2R·2sin\frac{A}{2}cos\frac{A}{2}·2cos\frac{A}{2}sin\frac{B-C}{2}$',
    r'$b-c=2R(sinB-sinC)=2R·2cos\frac{B+C}{2}sin\frac{B-C}{2}=2R·2sin\frac{A}{2}sin\frac{B-C}{2}$',
    r'⇒  $a(cosC-cosB)=(b-c)·2cos^{2}\frac{A}{2}=[[(b-c)(1+cosA)]]$'])

S(14, 17, 'খ', r'$ΔSTE$ এ $p=TE$, $q=SE$, $r=ST$। প্রমাণ কর যে, $tan\frac{E}{2}=\frac{p-q}{p+q}cot\frac{S-T}{2}$', [
    r'$\frac{p-q}{p+q}=\frac{sinS-sinT}{sinS+sinT}=\frac{2cos\frac{S+T}{2}sin\frac{S-T}{2}}{2sin\frac{S+T}{2}cos\frac{S-T}{2}}=cot\frac{S+T}{2}tan\frac{S-T}{2}$',
    r'$\frac{S+T}{2}=90°-\frac{E}{2}$  ⇒  $cot\frac{S+T}{2}=tan\frac{E}{2}$   ⇒   $\frac{p-q}{p+q}=tan\frac{E}{2}tan\frac{S-T}{2}$',
    r'উভয়পক্ষকে $cot\frac{S-T}{2}$ দিয়ে গুণ করে:  $[[tan\frac{E}{2}=\frac{p-q}{p+q}cot\frac{S-T}{2}]]$'])

S(14, 17, 'গ', r'$ΔSTE$ এ ($p=TE$, $q=SE$, $r=ST$) $p^{4}+q^{4}+r^{4}=2p^{2}(q^{2}+r^{2})$ হলে দেখাও যে, $S=45°$ অথবা $135°$', [
    r'$S$ এর বিপরীত বাহু $p$:  $q^{2}+r^{2}-p^{2}=2qr\,cosS$;  বর্গ করে:',
    r'$p^{4}+q^{4}+r^{4}-2p^{2}(q^{2}+r^{2})+2q^{2}r^{2}=4q^{2}r^{2}cos^{2}S$',
    r'শর্ত বসিয়ে:  $2q^{2}r^{2}=4q^{2}r^{2}cos^{2}S$   ⇒   $cos^{2}S=\frac{1}{2}$   ⇒   $cosS=±\frac{1}{\sqrt{2}}$',
    r'∴  $[[S=45°\text{ অথবা }135°]]$'])

S(14, 18, 'খ', r'$ΔABC$ এ প্রমাণ কর যে, $tan\frac{C-A}{2}=\frac{c-a}{c+a}cot\frac{B}{2}$', [
    r'$\frac{c-a}{c+a}=\frac{sinC-sinA}{sinC+sinA}=\frac{2cos\frac{C+A}{2}sin\frac{C-A}{2}}{2sin\frac{C+A}{2}cos\frac{C-A}{2}}=cot\frac{C+A}{2}tan\frac{C-A}{2}$',
    r'$cot\frac{C+A}{2}=cot(90°-\frac{B}{2})=tan\frac{B}{2}$   ⇒   $\frac{c-a}{c+a}cot\frac{B}{2}=[[tan\frac{C-A}{2}]]$'])

S(14, 19, 'গ', r'$ΔPQR$ এ প্রমাণ কর যে, $p^{3}cos(Q-R)+q^{3}cos(R-P)+r^{3}cos(P-Q)=3pqr$', [
    r'$p^{3}cos(Q-R)=p^{2}·2RsinP\,cos(Q-R)=p^{2}R·2sin(Q+R)cos(Q-R)=p^{2}R(sin2Q+sin2R)=p^{2}(qcosQ+rcosR)$',
    r'একইভাবে বাকি দুইটি;  যোগ করে পদ সাজিয়ে:  $pq(pcosQ+qcosP)+qr(qcosR+rcosQ)+rp(rcosP+pcosR)$',
    r'প্রক্ষেপণ সূত্র ($r=pcosQ+qcosP$ ইত্যাদি):  $pq·r+qr·p+rp·q=[[3pqr]]$'])

S(14, 20, 'গ', r'$ΔPQR$ এ $cosP=sinQ-cosR$ হলে দেখাও যে, ত্রিভুজটি সমকোণী।', [
    r'$cosP+cosR=sinQ$   ⇒   $2cos\frac{P+R}{2}cos\frac{P-R}{2}=2sin\frac{Q}{2}cos\frac{Q}{2}$',
    r'$cos\frac{P+R}{2}=sin\frac{Q}{2}\ne 0$  ⇒  $cos\frac{P-R}{2}=cos\frac{Q}{2}$   ⇒   $P-R=±Q$',
    r'$P=Q+R$ হলে $P=90°$;   $R=P+Q$ হলে $R=90°$   ⇒   $[[\text{ত্রিভুজটি সমকোণী}]]$'])

S(14, 21, 'খ', r'$ΔABC$ এ $a^{4}+b^{4}+c^{4}=2b^{2}(a^{2}+c^{2})$ হলে দেখাও যে, $B=45°$ অথবা $135°$', [
    r'$c^{2}+a^{2}-b^{2}=2ca\,cosB$;  বর্গ করে:  $a^{4}+b^{4}+c^{4}-2b^{2}(a^{2}+c^{2})+2a^{2}c^{2}=4c^{2}a^{2}cos^{2}B$',
    r'শর্ত বসিয়ে:  $2a^{2}c^{2}=4a^{2}c^{2}cos^{2}B$  ⇒  $cosB=±\frac{1}{\sqrt{2}}$   ⇒   $[[B=45°\text{ অথবা }135°]]$'])

S(14, 25, 'খ', r'$ΔABC$ এ $B=60°$ হলে দেখাও যে, $2cos\frac{C-A}{2}=\frac{c+a}{b}$', [
    r'$\frac{c+a}{b}=\frac{sinC+sinA}{sinB}=\frac{2sin\frac{C+A}{2}cos\frac{C-A}{2}}{2sin\frac{B}{2}cos\frac{B}{2}}=\frac{cos\frac{C-A}{2}}{sin\frac{B}{2}}$',
    r'$sin30°=\frac{1}{2}$   ⇒   $[[\frac{c+a}{b}=2cos\frac{C-A}{2}]]$'])

S(14, 27, 'ক', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{b+c}{b-c}=\frac{sinB+sinC}{sinB-sinC}$', [
    r'সাইন সূত্র:  $b=2RsinB$, $c=2RsinC$',
    r'$\frac{b+c}{b-c}=\frac{2R(sinB+sinC)}{2R(sinB-sinC)}=[[\frac{sinB+sinC}{sinB-sinC}]]$'])

S(14, 29, 'গ', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{a^{2}}{bc}sin(B-C)+\frac{b^{2}}{ca}sin(C-A)+\frac{c^{2}}{ab}sin(A-B)=0$', [
    r'$abc$ দিয়ে গুণ করে দেখাতে হবে:  $\sum a^{3}sin(B-C)=0$',
    r'$a^{3}sin(B-C)=8R^{3}sin^{2}A·sin(B+C)sin(B-C)=8R^{3}sin^{2}A(sin^{2}B-sin^{2}C)$',
    r'$\sum =8R^{3}[sin^{2}A(sin^{2}B-sin^{2}C)+sin^{2}B(sin^{2}C-sin^{2}A)+sin^{2}C(sin^{2}A-sin^{2}B)]$',
    r'বন্ধনীর পদগুলো পরস্পর কেটে যায়   ⇒   $[[0]]$'])

S(14, 30, 'খ', r'$ABC$ ত্রিভুজে প্রমাণ কর যে, $c(cosB-cosA)=2(a-b)cos^{2}\frac{C}{2}$  (সংশোধিত)', [
    r'$c(cosB-cosA)=2RsinC·2sin\frac{A+B}{2}sin\frac{A-B}{2}=2R·2sin\frac{C}{2}cos\frac{C}{2}·2cos\frac{C}{2}sin\frac{A-B}{2}$',
    r'$a-b=2R(sinA-sinB)=2R·2cos\frac{A+B}{2}sin\frac{A-B}{2}=2R·2sin\frac{C}{2}sin\frac{A-B}{2}$',
    r'⇒  $c(cosB-cosA)=[[2(a-b)cos^{2}\frac{C}{2}]]$'])

S(14, 33, 'গ', r'$ΔABC$ এ $A=60°$ হলে দেখাও যে, $\frac{b-c}{2a}=\frac{1}{\sqrt{3}}sin\frac{B-C}{2}$', [
    r'$\frac{b-c}{a}=\frac{sinB-sinC}{sinA}=\frac{2cos\frac{B+C}{2}sin\frac{B-C}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}=\frac{sin\frac{B-C}{2}}{cos\frac{A}{2}}$',
    r'$cos30°=\frac{\sqrt{3}}{2}$   ⇒   $\frac{b-c}{a}=\frac{2}{\sqrt{3}}sin\frac{B-C}{2}$   ⇒   $[[\frac{b-c}{2a}=\frac{1}{\sqrt{3}}sin\frac{B-C}{2}]]$'])

S(14, 34, 'খ', r'$ΔABC$ এ প্রমাণ কর যে, $a\,sin(\frac{A}{2}+B)=(b+c)sin\frac{A}{2}$', [
    r'$\frac{A}{2}+B=\frac{π-B-C}{2}+B=\frac{π}{2}+\frac{B-C}{2}$   ⇒   $sin(\frac{A}{2}+B)=cos\frac{B-C}{2}$',
    r'$\frac{b+c}{a}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}$   (সাইন সূত্র ও যোগ→গুণ)',
    r'⇒  $a\,cos\frac{B-C}{2}=(b+c)sin\frac{A}{2}$   ⇒   $[[a\,sin(\frac{A}{2}+B)=(b+c)sin\frac{A}{2}]]$'])

S(14, 36, 'গ', r'ত্রিভুজ $ABC$ এ প্রমাণ কর যে, $(c-b)sec(\frac{A}{2}+B)=a\,sec\frac{A}{2}$', [
    r'$\frac{A}{2}+B=\frac{π}{2}+\frac{B-C}{2}$   ⇒   $cos(\frac{A}{2}+B)=-sin\frac{B-C}{2}=sin\frac{C-B}{2}$',
    r'$\frac{c-b}{a}=\frac{sinC-sinB}{sinA}=\frac{2cos\frac{C+B}{2}sin\frac{C-B}{2}}{2sin\frac{A}{2}cos\frac{A}{2}}=\frac{sin\frac{C-B}{2}}{cos\frac{A}{2}}$',
    r'⇒  $\frac{c-b}{sin\frac{C-B}{2}}=\frac{a}{cos\frac{A}{2}}$   ⇒   $[[(c-b)sec(\frac{A}{2}+B)=a\,sec\frac{A}{2}]]$'])

S(14, 37, 'গ', r'$ΔABC$ এ $A=60°$ হলে দেখাও যে, $cos\frac{B-C}{2}=\frac{b+c}{2a}$', [
    r'$\frac{b+c}{a}=\frac{cos\frac{B-C}{2}}{sin\frac{A}{2}}=\frac{cos\frac{B-C}{2}}{sin30°}=2cos\frac{B-C}{2}$',
    r'∴  $[[cos\frac{B-C}{2}=\frac{b+c}{2a}]]$'])

S(14, 38, 'খ', r'$ΔABC$ এ প্রমাণ কর যে, $AC\,sin(\frac{B}{2}+C)=(AB+BC)sin\frac{B}{2}$', [
    r'দেখাতে হবে:  $b\,sin(\frac{B}{2}+C)=(c+a)sin\frac{B}{2}$',
    r'$\frac{B}{2}+C=\frac{π-A-C}{2}+C=\frac{π}{2}+\frac{C-A}{2}$   ⇒   $sin(\frac{B}{2}+C)=cos\frac{C-A}{2}$',
    r'$\frac{c+a}{b}=\frac{sinC+sinA}{sinB}=\frac{cos\frac{C-A}{2}}{sin\frac{B}{2}}$   ⇒   $[[b\,sin(\frac{B}{2}+C)=(c+a)sin\frac{B}{2}]]$'])

S(14, 42, 'গ', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{a-b}{c}cosec\frac{A-B}{2}=sec\frac{C}{2}$', [
    r'$\frac{a-b}{c}=\frac{sinA-sinB}{sinC}=\frac{2cos\frac{A+B}{2}sin\frac{A-B}{2}}{2sin\frac{C}{2}cos\frac{C}{2}}=\frac{sin\frac{A-B}{2}}{cos\frac{C}{2}}$   [$cos\frac{A+B}{2}=sin\frac{C}{2}$]',
    r'উভয়পক্ষকে $cosec\frac{A-B}{2}$ দিয়ে গুণ করে:  $[[\frac{a-b}{c}cosec\frac{A-B}{2}=sec\frac{C}{2}]]$'])

S(14, 45, 'গ', r'$ΔPQR$ এ $K=cosP+cosR$ এবং $K=sinQ$ হলে দেখাও যে, ত্রিভুজটি সমকোণী।', [
    r'$2cos\frac{P+R}{2}cos\frac{P-R}{2}=2sin\frac{Q}{2}cos\frac{Q}{2}$;   $cos\frac{P+R}{2}=sin\frac{Q}{2}\ne 0$',
    r'⇒  $cos\frac{P-R}{2}=cos\frac{Q}{2}$  ⇒  $P-R=±Q$  ⇒  $P=90°$ অথবা $R=90°$   ⇒   $[[\text{সমকোণী}]]$'])

S(14, 47, 'খ', r'$ΔABC$ এ $cosA+cosB=sinC$ হলে দেখাও যে, ত্রিভুজটি সমকোণী।', [
    r'$2cos\frac{A+B}{2}cos\frac{A-B}{2}=2sin\frac{C}{2}cos\frac{C}{2}$;   $cos\frac{A+B}{2}=sin\frac{C}{2}\ne 0$',
    r'⇒  $cos\frac{A-B}{2}=cos\frac{C}{2}$  ⇒  $A-B=±C$',
    r'$A=B+C$ হলে $A=90°$;   $B=A+C$ হলে $B=90°$   ⇒   $[[\text{সমকোণী}]]$'])

S(14, 52, 'খ', r'$ΔXYZ$ এ $cosX=sinY-cosZ$ হলে দেখাও যে, ত্রিভুজটি সমকোণী।', [
    r'$cosX+cosZ=sinY$   ⇒   $2cos\frac{X+Z}{2}cos\frac{X-Z}{2}=2sin\frac{Y}{2}cos\frac{Y}{2}$',
    r'$cos\frac{X+Z}{2}=sin\frac{Y}{2}\ne 0$  ⇒  $cos\frac{X-Z}{2}=cos\frac{Y}{2}$  ⇒  $X-Z=±Y$',
    r'$X=90°$ অথবা $Z=90°$   ⇒   $[[\text{সমকোণী}]]$'])

S(14, 55, 'খ', r'$ΔABC$ এর পরিব্যাসার্ধ $R$ হলে প্রমাণ কর যে, $a^{2}+b^{2}+c^{2}=8R^{2}(1+cosAcosBcosC)$', [
    r'সাইন সূত্র:  $a=2RsinA$ ইত্যাদি  ⇒  $a^{2}+b^{2}+c^{2}=4R^{2}(sin^{2}A+sin^{2}B+sin^{2}C)$',
    r'$sin^{2}A+sin^{2}B=1+cosC\,cos(A-B)$,   $sin^{2}C=1+cosC\,cos(A+B)$   (T-10 এর মতো)',
    r'⇒  $\sum sin^{2}A=2+cosC[cos(A-B)+cos(A+B)]=2+2cosAcosBcosC$',
    r'∴  $a^{2}+b^{2}+c^{2}=4R^{2}·2(1+cosAcosBcosC)=[[8R^{2}(1+cosAcosBcosC)]]$'])
