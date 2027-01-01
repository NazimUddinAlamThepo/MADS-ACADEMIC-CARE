# -*- coding: utf-8 -*-
from core import S

# ======================================================= T-10 A+B+C=π : sin, cos
S(10, 2, 'খ', r'$ΔABC$ এর ক্ষেত্রফল $Δ$ হলে প্রমাণ কর যে, $sin(B+C-A)+sin(C+A-B)+sin(A+B-C)=\frac{32Δ^{3}}{a^{2}b^{2}c^{2}}$', [
    r'$B+C-A=π-2A$ ইত্যাদি  ⇒  বামপক্ষ $=sin2A+sin2B+sin2C$',
    r'$sin2A+sin2B=2sin(A+B)cos(A-B)=2sinC\,cos(A-B)$;    $sin2C=2sinCcosC=-2sinCcos(A+B)$',
    r'বামপক্ষ $=2sinC[cos(A-B)-cos(A+B)]=2sinC·2sinAsinB=4sinAsinBsinC$',
    r'সাইন সূত্র ও $R=\frac{abc}{4Δ}$:   $sinA=\frac{a}{2R}$ ইত্যাদি  ⇒  $4sinAsinBsinC=\frac{4abc}{8R^{3}}=\frac{abc}{2R^{3}}$',
    r'$R^{3}=\frac{a^{3}b^{3}c^{3}}{64Δ^{3}}$   ⇒   $\frac{abc}{2}·\frac{64Δ^{3}}{a^{3}b^{3}c^{3}}=[[\frac{32Δ^{3}}{a^{2}b^{2}c^{2}}]]$'])

S(10, 5, 'গ', r'$m=sin2α$, $n=sin2β$, $r=sin2γ$ এবং $α+β+γ=π$ হলে প্রমাণ কর যে, $m^{2}+n^{2}+r^{2}+2cos2αcos2βcos2γ=2$', [
    r'$cos^{2}2α+cos^{2}2β=1+\frac{1}{2}(cos4α+cos4β)=1+cos2(α+β)cos2(α-β)$',
    r'$2(α+β)=2π-2γ$  ⇒  $cos2(α+β)=cos2γ$   ⇒   $cos^{2}2α+cos^{2}2β=1+cos2γcos2(α-β)$',
    r'এর সাথে $cos^{2}2γ=cos2γ\,cos2(α+β)$ যোগ করে:   $1+cos2γ[cos2(α-β)+cos2(α+β)]=1+2cos2αcos2βcos2γ$',
    r'∴  $m^{2}+n^{2}+r^{2}=3-(cos^{2}2α+cos^{2}2β+cos^{2}2γ)=2-2cos2αcos2βcos2γ$',
    r'⇒  $m^{2}+n^{2}+r^{2}+2cos2αcos2βcos2γ=[[2]]$'])

S(10, 8, 'গ', r'$cotA+cotB+cotC=cotAcotBcotC$ হলে প্রমাণ কর যে, $cos^{2}A+cos^{2}B+sin^{2}C=1+2cosAcosBsinC$', [
    r'শর্ত:  $cotC(cotAcotB-1)=cotA+cotB$   ⇒   $cotC=\frac{cotA+cotB}{cotAcotB-1}=\frac{1}{cot(A+B)}=tan(A+B)$',
    r'$cotC=tan(\frac{π}{2}-C)$   ⇒   $A+B=\frac{π}{2}-C$   ⇒   $A+B+C=\frac{π}{2}$',
    r'$cos^{2}A+cos^{2}B=1+\frac{1}{2}(cos2A+cos2B)=1+cos(A+B)cos(A-B)=1+sinC\,cos(A-B)$   [$cos(A+B)=sinC$]',
    r'$sin^{2}C=sinC·cos(A+B)$   ⇒   বামপক্ষ $=1+sinC[cos(A-B)+cos(A+B)]$',
    r'$=[[1+2cosAcosBsinC]]$ = ডানপক্ষ'])

S(10, 10, 'খ', r'$f(x)=sinx$ এবং $A+B+C=π$ হলে দেখাও যে, $f(4A)+f(4B)+f(4C)=-4f(2A)f(2B)f(2C)$', [
    r'$sin4A+sin4B=2sin2(A+B)cos2(A-B)=-2sin2C\,cos2(A-B)$   [$sin(2π-2C)=-sin2C$]',
    r'$sin4C=2sin2Ccos2C$;   $cos2C=cos(2π-2(A+B))=cos2(A+B)$',
    r'বামপক্ষ $=-2sin2C[cos2(A-B)-cos2(A+B)]=-2sin2C·2sin2Asin2B$',
    r'$=[[-4sin2Asin2Bsin2C]]=-4f(2A)f(2B)f(2C)$'])

S(10, 13, 'গ', r'$A+B+C=π$ হলে প্রমাণ কর যে, $cos^{2}(π-B-C)+cos^{2}(π-C-A)+cos^{2}(π-A-B)=1+2cos(π-A)cos(π-B)cos(π-C)$  (সংশোধিত)', [
    r'$π-B-C=A$ ইত্যাদি;  $cos(π-A)=-cosA$   ⇒   দেখাতে হবে:  $cos^{2}A+cos^{2}B+cos^{2}C=1-2cosAcosBcosC$',
    r'$cos^{2}A+cos^{2}B=1+cos(A+B)cos(A-B)=1-cosC\,cos(A-B)$',
    r'$cos^{2}C=-cosC\,cos(A+B)$   ⇒   বামপক্ষ $=1-cosC[cos(A-B)+cos(A+B)]=1-2cosAcosBcosC$',
    r'$=1+2(-cosA)(-cosB)(-cosC)=[[1+2cos(π-A)cos(π-B)cos(π-C)]]$'])

S(10, 18, 'গ', r'$A+B+C=π$ হলে প্রমাণ কর যে, $sin^{2}\frac{A}{2}+sin^{2}\frac{B}{2}+sin^{2}\frac{C}{2}=1-2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}$', [
    r'$sin^{2}\frac{A}{2}+sin^{2}\frac{B}{2}=1-\frac{1}{2}(cosA+cosB)=1-cos\frac{A+B}{2}cos\frac{A-B}{2}=1-sin\frac{C}{2}cos\frac{A-B}{2}$',
    r'$sin^{2}\frac{C}{2}=sin\frac{C}{2}cos\frac{A+B}{2}$   [$\frac{C}{2}=\frac{π}{2}-\frac{A+B}{2}$]',
    r'বামপক্ষ $=1-sin\frac{C}{2}[cos\frac{A-B}{2}-cos\frac{A+B}{2}]=1-sin\frac{C}{2}·2sin\frac{A}{2}sin\frac{B}{2}$',
    r'$=[[1-2sin\frac{A}{2}sin\frac{B}{2}sin\frac{C}{2}]]$'])

S(10, 19, 'খ', r'$ΔPQR$ এ প্রমাণ কর যে, $1+4sin\frac{Q+R}{4}sin\frac{R+P}{4}sin\frac{P+Q}{4}=sin\frac{P}{2}+sin\frac{Q}{2}+sin\frac{R}{2}$', [
    r'ধরি $x=\frac{P}{2}$, $y=\frac{Q}{2}$, $z=\frac{R}{2}$  ⇒  $x+y+z=\frac{π}{2}$;   $\frac{Q+R}{4}=\frac{y+z}{2}=\frac{π}{4}-\frac{x}{2}$',
    r'$sinx+siny=2sin\frac{x+y}{2}cos\frac{x-y}{2}$;    $sinz=cos(x+y)=1-2sin^{2}\frac{x+y}{2}$',
    r'ডানপক্ষ $=1+2sin\frac{x+y}{2}[cos\frac{x-y}{2}-sin\frac{x+y}{2}]=1+2sin\frac{x+y}{2}[cos\frac{x-y}{2}-cos(\frac{π}{2}-\frac{x+y}{2})]$',
    r'বন্ধনী $=2sin(\frac{π}{4}-\frac{y}{2})sin(\frac{π}{4}-\frac{x}{2})$  এবং  $sin\frac{x+y}{2}=sin(\frac{π}{4}-\frac{z}{2})$',
    r'∴  ডানপক্ষ $=1+4sin(\frac{π}{4}-\frac{x}{2})sin(\frac{π}{4}-\frac{y}{2})sin(\frac{π}{4}-\frac{z}{2})=[[1+4sin\frac{Q+R}{4}sin\frac{R+P}{4}sin\frac{P+Q}{4}]]$'])

S(10, 20, 'খ', r'$ΔPQR$ এর কোণগুলো $α, β, γ$ হলে প্রমাণ কর যে, $sin^{2}α-sin^{2}β+sin^{2}γ=2sinα\,cosβ\,sinγ$', [
    r'$sin^{2}α-sin^{2}β=sin(α+β)sin(α-β)=sinγ\,sin(α-β)$   [$sin(α+β)=sin(π-γ)=sinγ$]',
    r'$sin^{2}γ=sinγ\,sin(α+β)$',
    r'বামপক্ষ $=sinγ[sin(α-β)+sin(α+β)]=sinγ·2sinαcosβ=[[2sinαcosβsinγ]]$'])

S(10, 22, 'খ', r'$A+B+C=\frac{π}{2}$ হলে প্রমাণ কর যে, $cos(B+C)+cos(C+A)+cos(A+B)=1+4sin\frac{π-2A}{4}sin\frac{π-2B}{4}sin\frac{π-2C}{4}$', [
    r'$cos(B+C)=cos(\frac{π}{2}-A)=sinA$ ইত্যাদি  ⇒  বামপক্ষ $=sinA+sinB+sinC$',
    r'$sinA+sinB=2sin\frac{A+B}{2}cos\frac{A-B}{2}$;   $sinC=cos(A+B)=1-2sin^{2}\frac{A+B}{2}$',
    r'বামপক্ষ $=1+2sin\frac{A+B}{2}[cos\frac{A-B}{2}-cos(\frac{π}{2}-\frac{A+B}{2})]=1+2sin\frac{A+B}{2}·2sin(\frac{π}{4}-\frac{A}{2})sin(\frac{π}{4}-\frac{B}{2})$',
    r'$\frac{A+B}{2}=\frac{π}{4}-\frac{C}{2}$  এবং  $\frac{π}{4}-\frac{A}{2}=\frac{π-2A}{4}$',
    r'∴  বামপক্ষ $=[[1+4sin\frac{π-2A}{4}sin\frac{π-2B}{4}sin\frac{π-2C}{4}]]$'])

S(10, 25, 'গ', r'$ΔABC$ এ $sin^{2}A+sin^{2}B+sin^{2}C-2cosAcosBcosC$ এর মান নির্ণয় কর।', [
    r'$sin^{2}A+sin^{2}B=1-\frac{1}{2}(cos2A+cos2B)=1-cos(A+B)cos(A-B)=1+cosCcos(A-B)$',
    r'$sin^{2}C=1-cos^{2}C=1+cosC\,cos(A+B)$',
    r'$sin^{2}A+sin^{2}B+sin^{2}C=2+cosC[cos(A-B)+cos(A+B)]=2+2cosAcosBcosC$',
    r'∴  রাশি $=2+2cosAcosBcosC-2cosAcosBcosC=[[2]]$'])

S(10, 28, 'গ', r'$ΔABC$ এর বহিঃস্থ কোণ $∠ACD=2θ$ হলে দেখাও যে, $sin2A-sin2B+sin2C=-4cosAsinBcos2θ$', [
    r'$2θ=A+B=π-C$  ⇒  $cos2θ=-cosC$   ⇒   দেখাতে হবে:  $sin2A-sin2B+sin2C=4cosAsinBcosC$',
    r'$sin2A-sin2B=2cos(A+B)sin(A-B)=-2cosC\,sin(A-B)$;    $sin2C=2sinCcosC=2cosC\,sin(A+B)$',
    r'বামপক্ষ $=2cosC[sin(A+B)-sin(A-B)]=2cosC·2cosAsinB=4cosAsinBcosC$',
    r'$=[[-4cosAsinBcos2θ]]$'])

S(10, 30, 'গ', r'$ABC$ ত্রিভুজে $f(x)=sinx$ হলে প্রমাণ কর যে, $f(A+B-C)+f(B+C-A)+f(C+A-B)=4sinAsinBsinC$', [
    r'$A+B-C=π-2C$ ইত্যাদি  ⇒  বামপক্ষ $=sin2C+sin2A+sin2B$',
    r'$sin2A+sin2B=2sinCcos(A-B)$;   $sin2C=-2sinCcos(A+B)$',
    r'বামপক্ষ $=2sinC[cos(A-B)-cos(A+B)]=2sinC·2sinAsinB=[[4sinAsinBsinC]]$'])

S(10, 31, 'খ', r'$∠P+∠Q=∠R$ হলে দেখাও যে, $cos^{2}\frac{P}{3}+cos^{2}\frac{Q}{3}+cos^{2}\frac{R}{3}=1+2cos\frac{P}{3}cos\frac{Q}{3}cos\frac{R}{3}$', [
    r'ধরি $x=\frac{P}{3}$, $y=\frac{Q}{3}$, $z=\frac{R}{3}$  ⇒  $x+y=z$',
    r'$cos^{2}x+cos^{2}y=1+\frac{1}{2}(cos2x+cos2y)=1+cos(x+y)cos(x-y)=1+cosz\,cos(x-y)$',
    r'$cos^{2}z=cosz\,cos(x+y)$   ⇒   বামপক্ষ $=1+cosz[cos(x-y)+cos(x+y)]=1+2cosxcosycosz$',
    r'$=[[1+2cos\frac{P}{3}cos\frac{Q}{3}cos\frac{R}{3}]]$'])

S(10, 33, 'খ', r'$M=cos^{2}5α+cos^{2}5β-sin^{2}5γ+2cos5αcos5βcos5γ$ হলে দেখাও যে, $α+β+γ=π$ হলে $M=0$', [
    r'$5α+5β=5π-5γ$  ⇒  $cos(5α+5β)=cos(5π-5γ)=-cos5γ$  [$5π$ বিজোড় গুণিতক]',
    r'$cos^{2}5α+cos^{2}5β=1+cos(5α+5β)cos(5α-5β)=1-cos5γ\,cos(5α-5β)$',
    r'$-sin^{2}5γ=cos^{2}5γ-1=-cos5γ\,cos(5α+5β)-1$',
    r'$M=1-cos5γ[cos(5α-5β)+cos(5α+5β)]-1+2cos5αcos5βcos5γ=-2cos5αcos5βcos5γ+2cos5αcos5βcos5γ$',
    r'∴  $[[M=0]]$'])

S(10, 36, 'খ', r'ত্রিভুজের কোণগুলো $2α, 2β, 2γ$ হলে প্রমাণ কর যে, $sin^{2}α+sin^{2}β+sin^{2}γ+2sinαsinβsinγ=1$', [
    r'$2α+2β+2γ=π$  ⇒  $α+β+γ=\frac{π}{2}$  ⇒  $cos(α+β)=sinγ$',
    r'$sin^{2}α+sin^{2}β=1-\frac{1}{2}(cos2α+cos2β)=1-cos(α+β)cos(α-β)=1-sinγ\,cos(α-β)$',
    r'$sin^{2}γ=sinγ\,cos(α+β)$   ⇒   $sin^{2}α+sin^{2}β+sin^{2}γ=1-sinγ[cos(α-β)-cos(α+β)]=1-2sinαsinβsinγ$',
    r'∴  বামপক্ষ $=[[1]]$'])

S(10, 37, 'খ', r'$ΔABC$ এ $cos^{2}A+cos^{2}B+cos^{2}C+2cosAcosBcosC$ এর মান নির্ণয় কর।', [
    r'$cos^{2}A+cos^{2}B=1+cos(A+B)cos(A-B)=1-cosC\,cos(A-B)$',
    r'$cos^{2}C=-cosC\,cos(A+B)$   ⇒   $cos^{2}A+cos^{2}B+cos^{2}C=1-cosC[cos(A-B)+cos(A+B)]=1-2cosAcosBcosC$',
    r'∴  রাশি $=[[1]]$'])

S(10, 38, 'গ', r'$ΔABC$ এ $A=α$, $B=β$ এবং $C$ বিন্দুতে বহিঃস্থ কোণ $γ$ হলে প্রমাণ কর যে, $cos^{2}α+cos^{2}β+cos^{2}γ=1+2cosαcosβcosγ$', [
    r'বহিঃস্থ কোণ:  $γ=α+β$',
    r'$cos^{2}α+cos^{2}β=1+cos(α+β)cos(α-β)=1+cosγ\,cos(α-β)$;    $cos^{2}γ=cosγ\,cos(α+β)$',
    r'বামপক্ষ $=1+cosγ[cos(α-β)+cos(α+β)]=[[1+2cosαcosβcosγ]]$'])

S(10, 39, 'গ', r'$r=4sin\frac{α}{2}sin\frac{β}{2}cos\frac{γ}{2}-1$ এবং $α+β+γ=0$ হলে দেখাও যে, $cosα+cosβ-cosγ=r+2$', [
    r'$\frac{α+β}{2}=-\frac{γ}{2}$  ⇒  $cos\frac{α+β}{2}=cos\frac{γ}{2}$',
    r'$cosα+cosβ=2cos\frac{α+β}{2}cos\frac{α-β}{2}=2cos\frac{γ}{2}cos\frac{α-β}{2}$;    $cosγ=2cos^{2}\frac{γ}{2}-1$',
    r'বামপক্ষ $=1+2cos\frac{γ}{2}[cos\frac{α-β}{2}-cos\frac{α+β}{2}]=1+2cos\frac{γ}{2}·2sin\frac{α}{2}sin\frac{β}{2}$',
    r'$=(r+1)+1=[[r+2]]$'])

S(10, 45, 'খ', r'$K=cosP+cosR$ এবং $P+Q+R=π$ হলে দেখাও যে, $K-1+cosQ=4sin\frac{P}{2}sin\frac{Q}{2}sin\frac{R}{2}$', [
    r'$cosP+cosR=2cos\frac{P+R}{2}cos\frac{P-R}{2}=2sin\frac{Q}{2}cos\frac{P-R}{2}$;    $cosQ-1=-2sin^{2}\frac{Q}{2}$',
    r'বামপক্ষ $=2sin\frac{Q}{2}[cos\frac{P-R}{2}-sin\frac{Q}{2}]=2sin\frac{Q}{2}[cos\frac{P-R}{2}-cos\frac{P+R}{2}]$',
    r'$=2sin\frac{Q}{2}·2sin\frac{P}{2}sin\frac{R}{2}=[[4sin\frac{P}{2}sin\frac{Q}{2}sin\frac{R}{2}]]$'])

S(10, 46, 'গ', r'$p=sin2α$, $q=sin2β$, $t=sin2γ$ এবং $α+β+γ=π$ হলে দেখাও যে, $p^{2}+q^{2}+t^{2}=2-2cos2αcos2βcos2γ$', [
    r'$cos^{2}2α+cos^{2}2β=1+cos2(α+β)cos2(α-β)=1+cos2γ\,cos2(α-β)$   [$cos(2π-2γ)=cos2γ$]',
    r'$cos^{2}2γ=cos2γ\,cos2(α+β)$   ⇒   $\sum cos^{2}2α=1+2cos2αcos2βcos2γ$',
    r'$p^{2}+q^{2}+t^{2}=3-\sum cos^{2}2α=[[2-2cos2αcos2βcos2γ]]$'])

S(10, 50, 'গ', r'$ΔABC$ এ $A+B+C=π$ হলে প্রমাণ কর যে, $sin^{2}A-sin^{2}B+sin^{2}C=2sinAcosBsinC$', [
    r'$sin^{2}A-sin^{2}B=sin(A+B)sin(A-B)=sinC\,sin(A-B)$;    $sin^{2}C=sinC\,sin(A+B)$',
    r'বামপক্ষ $=sinC[sin(A-B)+sin(A+B)]=sinC·2sinAcosB=[[2sinAcosBsinC]]$'])

# ======================================================= T-11 tan, cot
S(11, 1, 'খ', r'$ΔPQR$ এর অন্তঃকেন্দ্র $O$; $∠OPQ=α$, $∠OQR=β$, $∠ORP=θ$। $cot2α+cot2β+cot2θ=\sqrt{3}$ হলে দেখাও যে, $cot^{2}P+cot^{2}Q+cot^{2}R=cotPcotQ+cotQcotR+cotRcotP$', [
    r'অন্তঃকেন্দ্র কোণের সমদ্বিখণ্ডকের ছেদবিন্দু  ⇒  $2α=P$, $2β=Q$, $2θ=R$   ⇒   $cotP+cotQ+cotR=\sqrt{3}$',
    r'$P+Q+R=π$  ⇒  $cot(P+Q)=-cotR$  ⇒  $\frac{cotPcotQ-1}{cotP+cotQ}=-cotR$  ⇒  $cotPcotQ+cotQcotR+cotRcotP=1$',
    r'বর্গ করে:  $(cotP+cotQ+cotR)^{2}=3$   ⇒   $\sum cot^{2}P+2·1=3$   ⇒   $\sum cot^{2}P=1$',
    r'∴  $[[cot^{2}P+cot^{2}Q+cot^{2}R=1=cotPcotQ+cotQcotR+cotRcotP]]$'])

S(11, 6, 'গ', r'$Q=cotA+cotB+cotC$, $A+B+C=π$ এবং $Q^{2}=3$ হলে দেখাও যে, $A=B=C$', [
    r'$A+B+C=π$  ⇒  $cotAcotB+cotBcotC+cotCcotA=1$   [$cot(A+B)=-cotC$ থেকে]',
    r'$Q^{2}=3$  ⇒  $\sum cot^{2}A+2\sum cotAcotB=3$   ⇒   $\sum cot^{2}A=1=\sum cotAcotB$',
    r'⇒  $\frac{1}{2}[(cotA-cotB)^{2}+(cotB-cotC)^{2}+(cotC-cotA)^{2}]=\sum cot^{2}A-\sum cotAcotB=0$',
    r'বর্গের যোগফল শূন্য ⇒ প্রত্যেকটি শূন্য  ⇒  $cotA=cotB=cotC$   ⇒   $[[A=B=C]]$'])

S(11, 18, 'ক', r'$ΔABC$ এ $A+B+C=π$ হলে প্রমাণ কর যে, $tanA+tanB+tanC=tanAtanBtanC$', [
    r'$A+B=π-C$   ⇒   $tan(A+B)=tan(π-C)=-tanC$',
    r'$\frac{tanA+tanB}{1-tanAtanB}=-tanC$   ⇒   $tanA+tanB=-tanC+tanAtanBtanC$',
    r'⇒  $[[tanA+tanB+tanC=tanAtanBtanC]]$'])

S(11, 22, 'গ', r'$A+B+C=\frac{π}{2}$ এবং $tanA+tanB+tanC=\sqrt{3}$ হলে দেখাও যে, $A=B=C$', [
    r'$A+B=\frac{π}{2}-C$  ⇒  $tan(A+B)=cotC$  ⇒  $\frac{tanA+tanB}{1-tanAtanB}=\frac{1}{tanC}$',
    r'⇒  $tanAtanB+tanBtanC+tanCtanA=1$',
    r'বর্গ করে:  $\sum tan^{2}A+2=3$  ⇒  $\sum tan^{2}A=1=\sum tanAtanB$',
    r'⇒  $\frac{1}{2}\sum (tanA-tanB)^{2}=0$   ⇒   $tanA=tanB=tanC$   ⇒   $[[A=B=C]]$'])

S(11, 27, 'খ', r'$ΔABC$ এ প্রমাণ কর যে, $\frac{cosA}{sinBsinC}+\frac{cosB}{sinCsinA}+\frac{cosC}{sinAsinB}=2$', [
    r'$cosA=-cos(B+C)=sinBsinC-cosBcosC$   ⇒   $\frac{cosA}{sinBsinC}=1-cotBcotC$',
    r'একইভাবে বাকি দুইটি   ⇒   বামপক্ষ $=3-(cotBcotC+cotCcotA+cotAcotB)$',
    r'$A+B+C=π$ হলে $\sum cotAcotB=1$   ⇒   বামপক্ষ $=3-1=[[2]]$'])

S(11, 49, 'গ', r'$α+β+γ=π$ এবং $cosα=cosβcosγ$ হলে দেখাও যে, $tanα=tanβ+tanγ$', [
    r'$cosα=-cos(β+γ)=-cosβcosγ+sinβsinγ$;   শর্ত বসিয়ে:  $2cosβcosγ=sinβsinγ$   ⇒   $tanβtanγ=2$',
    r'$tanα=tan\{π-(β+γ)\}=-tan(β+γ)=-\frac{tanβ+tanγ}{1-tanβtanγ}=-\frac{tanβ+tanγ}{1-2}$',
    r'∴  $[[tanα=tanβ+tanγ]]$'])

S(11, 53, 'খ', r'$ABC$ ত্রিভুজে $secB=secC\,secA$ হলে দেখাও যে, $tanA=2cotC$', [
    r'$secB=secCsecA$  ⇒  $cosB=cosAcosC$',
    r'$cosB=-cos(A+C)=-cosAcosC+sinAsinC$   ⇒   $2cosAcosC=sinAsinC$',
    r'⇒  $tanA\,tanC=2$   ⇒   $[[tanA=2cotC]]$'])

S(10, 32, 'খ', r'$A+B+C=π$ হলে প্রমাণ কর: $cos^{2}A-cos^{2}B+cos^{2}C=1-2sinAcosBsinC$', [
    r'$cos^{2}A-cos^{2}B=sin^{2}B-sin^{2}A=-sin(A+B)sin(A-B)=-sinC\,sin(A-B)$',
    r'$cos^{2}C=1-sin^{2}C=1-sinC\,sin(A+B)$',
    r'বামপক্ষ $=1-sinC[sin(A+B)+sin(A-B)]=1-sinC·2sinAcosB=[[1-2sinAcosBsinC]]$'])
