# -*- coding: utf-8 -*-
from core import S

# ======================================================= T-01 সংযুক্ত কোণ
S(1, 24, 'ক', r'$tanθ=\frac{3}{4}$ এবং $π<θ<\frac{3π}{2}$ হলে $cosec(-θ)+sec(-θ)$ এর মান নির্ণয় কর।', [
    r'$π<θ<\frac{3π}{2}$  ⇒  $θ$ তৃতীয় চতুর্ভাগে; সেখানে শুধু tan ও cot ধনাত্মক, sin ও cos ঋণাত্মক',
    r'লম্ব $3$, ভূমি $4$  ⇒  অতিভুজ $=\sqrt{3^{2}+4^{2}}=5$   ⇒   $sinθ=-\frac{3}{5}$,   $cosθ=-\frac{4}{5}$',
    r'সংযুক্ত কোণ:  $cosec(-θ)=-cosecθ$,   $sec(-θ)=secθ$',
    r'∴  রাশি $=-cosecθ+secθ=-(-\frac{5}{3})+(-\frac{5}{4})=\frac{5}{3}-\frac{5}{4}=[[\frac{5}{12}]]$'])

S(1, 26, 'খ', r'$sinθ=\frac{3}{5}$ এবং $\frac{π}{2}<θ<π$ হলে $\frac{cotθ+cos(-θ)}{cosec(-θ)+tanθ}$ এর মান নির্ণয় কর।', [
    r'$θ$ দ্বিতীয় চতুর্ভাগে ⇒ শুধু sin ও cosec ধনাত্মক।   $cosθ=-\sqrt{1-\frac{9}{25}}=-\frac{4}{5}$',
    r'$tanθ=\frac{sinθ}{cosθ}=-\frac{3}{4}$,   $cotθ=-\frac{4}{3}$,   $cosecθ=\frac{5}{3}$',
    r'$cos(-θ)=cosθ=-\frac{4}{5}$,   $cosec(-θ)=-cosecθ=-\frac{5}{3}$',
    r'লব $=-\frac{4}{3}-\frac{4}{5}=-\frac{32}{15}$;    হর $=-\frac{5}{3}-\frac{3}{4}=-\frac{29}{12}$',
    r'∴  রাশি $=\frac{-\frac{32}{15}}{-\frac{29}{12}}=\frac{32}{15}×\frac{12}{29}=\frac{384}{435}=[[\frac{128}{145}]]$'])

S(1, 41, 'ক', r'পৃথিবীর ব্যাসার্ধ $6371$ কি.মি.। ঢাকা ও দিল্লির দূরত্ব (পৃথিবীর পৃষ্ঠ বরাবর) $1882$ কি.মি. হলে এরা পৃথিবীর কেন্দ্রে কত কোণ উৎপন্ন করে?', [
    r'বৃত্তচাপ সূত্র:  $s=rθ$  (θ রেডিয়ানে)   ⇒   $θ=\frac{s}{r}=\frac{1882}{6371}=0.29540$ রেডিয়ান',
    r'ডিগ্রিতে:  $θ=0.29540×\frac{180°}{π}=16.925°$',
    r'$0.925°=0.925×60′=55.5′$   ⇒   $θ≈[[16°55′]]$  (প্রায়)'])

S(1, 54, 'ক', r'$tanθ=\frac{b}{a}$ হলে $\frac{acosθ+bsinθ}{acosθ-bsinθ}$ এর মান নির্ণয় কর।', [
    r'লব ও হরকে $acosθ$ দিয়ে ভাগ করি:   রাশি $=\frac{1+\frac{b}{a}tanθ}{1-\frac{b}{a}tanθ}$',
    r'$tanθ=\frac{b}{a}$ বসিয়ে:   $\frac{1+\frac{b^{2}}{a^{2}}}{1-\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}+b^{2}}{a^{2}-b^{2}}]]$'])

# ======================================================= T-02 ধারা
S(6, 13, 'খ', r'$x=α-120°$ ও $y=α+120°$ হলে প্রমাণ কর যে, $cos^{2}x+cos^{2}\frac{x+y}{2}+cos^{2}y=\frac{3}{2}$', [
    r'$\frac{x+y}{2}=\frac{2α}{2}=α$;   সূত্র:  $cos^{2}θ=\frac{1+cos2θ}{2}$',
    r'বামপক্ষ $=\frac{1+cos(2α-240°)}{2}+\frac{1+cos2α}{2}+\frac{1+cos(2α+240°)}{2}$',
    r'$=\frac{3}{2}+\frac{1}{2}[cos2α+cos(2α+240°)+cos(2α-240°)]$',
    r'$cos(2α+240°)+cos(2α-240°)=2cos2α\,cos240°=2cos2α(-\frac{1}{2})=-cos2α$   [$cos240°=cos(180°+60°)=-\frac{1}{2}$]',
    r'∴  বামপক্ষ $=\frac{3}{2}+\frac{1}{2}[cos2α-cos2α]=[[\frac{3}{2}]]$ = ডানপক্ষ'])

S(6, 14, 'গ', r'চিত্রে $ΔABC$ এ $∠B=40°$, $∠ACB=120°$ এবং $C$ বিন্দুতে বহিঃস্থ কোণ $θ$। দেখাও যে, $3-cos^{2}(θ+A)-cos^{2}A-cos^{2}(θ-A)=\frac{3}{2}$', [
    r'$θ=180°-120°=60°$  এবং  $A=180°-40°-120°=20°$  (তবে প্রমাণটি যেকোনো $A$ এর জন্য সত্য)',
    r'$cos^{2}(60°+A)+cos^{2}(60°-A)=\frac{1+cos(120°+2A)}{2}+\frac{1+cos(120°-2A)}{2}$',
    r'$=1+\frac{1}{2}·2cos120°\,cos2A=1-\frac{1}{2}cos2A$       [$cos120°=-\frac{1}{2}$]',
    r'$cos^{2}A=\frac{1+cos2A}{2}$   ⇒   তিনটির যোগফল $=1-\frac{1}{2}cos2A+\frac{1}{2}+\frac{1}{2}cos2A=\frac{3}{2}$',
    r'∴  বামপক্ষ $=3-\frac{3}{2}=[[\frac{3}{2}]]$ = ডানপক্ষ'])

S(6, 28, 'খ', r'$ΔABC$ এর $C$ বিন্দুতে বহিঃস্থ কোণ $∠ACD=2θ$ এবং $A+B=120°$ হলে দেখাও যে, $sin^{2}(θ+α)+sin^{2}(θ-α)-cos^{2}α=\frac{1}{2}$', [
    r'বহিঃস্থ কোণ = অন্তঃস্থ বিপরীত কোণদ্বয়ের যোগফল  ⇒  $2θ=A+B=120°$  ⇒  $θ=60°$',
    r'$sin^{2}θ=\frac{1-cos2θ}{2}$ সূত্রে:  $sin^{2}(60°+α)+sin^{2}(60°-α)=1-\frac{1}{2}[cos(120°+2α)+cos(120°-2α)]$',
    r'$=1-\frac{1}{2}·2cos120°\,cos2α=1+\frac{1}{2}cos2α$',
    r'বামপক্ষ $=1+\frac{1}{2}(2cos^{2}α-1)-cos^{2}α=1-\frac{1}{2}=[[\frac{1}{2}]]$ = ডানপক্ষ'])

S(4, 31, 'ক', r'প্রমাণ কর যে, $sinθ+sin(120°+θ)+sin(240°+θ)=0$', [
    r'$sinC+sinD=2sin\frac{C+D}{2}cos\frac{C-D}{2}$ সূত্রে:',
    r'$sin(240°+θ)+sin(120°+θ)=2sin(180°+θ)cos60°=2(-sinθ)·\frac{1}{2}=-sinθ$',
    r'∴  বামপক্ষ $=sinθ-sinθ=[[0]]$ = ডানপক্ষ'])

S(6, 35, 'গ', r'$M=cos^{3}x+cos^{3}(60°-x)+cos^{3}(60°+x)$ হলে দেখাও যে, $4M=6cosx-cos3x$', [
    r'$cos3θ=4cos^{3}θ-3cosθ$   ⇒   $4cos^{3}θ=3cosθ+cos3θ$',
    r'$4M=3[cosx+cos(60°-x)+cos(60°+x)]+[cos3x+cos(180°-3x)+cos(180°+3x)]$',
    r'$cos(60°+x)+cos(60°-x)=2cos60°cosx=cosx$   ⇒   প্রথম বন্ধনী $=2cosx$',
    r'$cos(180°-3x)=-cos3x$,   $cos(180°+3x)=-cos3x$   ⇒   দ্বিতীয় বন্ধনী $=-cos3x$',
    r'∴  $4M=3·2cosx-cos3x=[[6cosx-cos3x]]$'])

# ======================================================= T-03 যৌগিক কোণ
S(3, 5, 'ক', r'$tan75°$ এর মান নির্ণয় কর।', [
    r'$tan75°=tan(45°+30°)=\frac{tan45°+tan30°}{1-tan45°tan30°}=\frac{1+\frac{1}{\sqrt{3}}}{1-\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}+1}{\sqrt{3}-1}$',
    r'হরকে মূলদ করি:  $\frac{(\sqrt{3}+1)^{2}}{3-1}=\frac{4+2\sqrt{3}}{2}=[[2+\sqrt{3}]]$'])

S(3, 8, 'ক', r'প্রমাণ কর যে, $sin^{2}(\frac{π}{4}+\frac{θ}{2})-sin^{2}(\frac{π}{4}-\frac{θ}{2})=sinθ$', [
    r'সূত্র:  $sin^{2}A-sin^{2}B=sin(A+B)sin(A-B)$',
    r'$A=\frac{π}{4}+\frac{θ}{2}$, $B=\frac{π}{4}-\frac{θ}{2}$  ⇒  $A+B=\frac{π}{2}$,  $A-B=θ$',
    r'∴  বামপক্ষ $=sin\frac{π}{2}·sinθ=[[sinθ]]$ = ডানপক্ষ'])

S(3, 9, 'ক', r'দেখাও যে, $tan22°+tan23°=1-tan22°tan23°$', [
    r'$22°+23°=45°$  ⇒  $tan(22°+23°)=tan45°=1$',
    r'$\frac{tan22°+tan23°}{1-tan22°tan23°}=1$   ⇒   $[[tan22°+tan23°=1-tan22°tan23°]]$'])

S(3, 12, 'ক', r'প্রমাণ কর যে, $tan33°+tan12°+tan33°tan12°=1$', [
    r'$33°+12°=45°$  ⇒  $\frac{tan33°+tan12°}{1-tan33°tan12°}=tan45°=1$',
    r'$tan33°+tan12°=1-tan33°tan12°$   ⇒   $[[tan33°+tan12°+tan33°tan12°=1]]$'])

S(3, 13, 'ক', r'দেখাও যে, $2tan20°=tan55°-tan35°$', [
    r'$tanA-tanB=\frac{sinA}{cosA}-\frac{sinB}{cosB}=\frac{sin(A-B)}{cosA\,cosB}$',
    r'$tan55°-tan35°=\frac{sin20°}{cos55°cos35°}=\frac{2sin20°}{2cos55°cos35°}=\frac{2sin20°}{cos90°+cos20°}$',
    r'$cos90°=0$   ⇒   $=\frac{2sin20°}{cos20°}=[[2tan20°]]$'])

S(3, 26, 'ক', r'প্রমাণ কর যে, $cos75°=\frac{1}{4}(\sqrt{6}-\sqrt{2})$', [
    r'$cos75°=cos(45°+30°)=cos45°cos30°-sin45°sin30°$',
    r'$=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}-\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}-1}{2\sqrt{2}}=\frac{\sqrt{2}(\sqrt{3}-1)}{4}=[[\frac{1}{4}(\sqrt{6}-\sqrt{2})]]$'])

S(3, 30, 'ক', r'$ABC$ ত্রিভুজে $f(x)=sinx$ হলে দেখাও যে, $f(A)=sinBcosC+cosBsinC$', [
    r'$A+B+C=π$  ⇒  $A=π-(B+C)$',
    r'$f(A)=sinA=sin\{π-(B+C)\}=sin(B+C)$   [সংযুক্ত কোণ]',
    r'$=[[sinBcosC+cosBsinC]]$   [$sin(A+B)$ সূত্র]'])

S(3, 32, 'ক', r'প্রমাণ কর: $tan35°+tan10°+tan35°tan10°=1$', [
    r'$35°+10°=45°$  ⇒  $\frac{tan35°+tan10°}{1-tan35°tan10°}=1$',
    r'⇒  $tan35°+tan10°=1-tan35°tan10°$   ⇒   $[[tan35°+tan10°+tan35°tan10°=1]]$'])

S(3, 39, 'ক', r'ক্যালকুলেটর ব্যবহার না করে $cos75°$ এর মান নির্ণয় কর।', [
    r'$cos75°=cos(45°+30°)=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}-\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}-1}{2\sqrt{2}}=[[\frac{\sqrt{6}-\sqrt{2}}{4}]]$'])

S(3, 42, 'ক', r'প্রমাণ কর যে, $sin78°19′cos18°19′-sin11°41′sin18°19′=\frac{\sqrt{3}}{2}$', [
    r'$11°41′=90°-78°19′$  ⇒  $sin11°41′=cos78°19′$',
    r'বামপক্ষ $=sin78°19′cos18°19′-cos78°19′sin18°19′=sin(78°19′-18°19′)$',
    r'$=sin60°=[[\frac{\sqrt{3}}{2}]]$ = ডানপক্ষ'])

S(3, 43, 'ক', r'$cos30°32′cos29°28′-sin149°28′sin29°28′$ এর মান নির্ণয় কর।', [
    r'$sin149°28′=sin(180°-30°32′)=sin30°32′$',
    r'রাশি $=cos30°32′cos29°28′-sin30°32′sin29°28′=cos(30°32′+29°28′)=cos60°=[[\frac{1}{2}]]$'])

S(3, 47, 'ক', r'প্রমাণ কর যে, $tan70°=tan20°+2tan50°$', [
    r'$70°=50°+20°$  ⇒  $tan70°=\frac{tan50°+tan20°}{1-tan50°tan20°}$',
    r'$tan70°-tan70°tan50°tan20°=tan50°+tan20°$',
    r'$tan70°tan20°=tan70°cot70°=1$  [যেহেতু $tan20°=tan(90°-70°)=cot70°$]',
    r'⇒  $tan70°-tan50°=tan50°+tan20°$   ⇒   $[[tan70°=tan20°+2tan50°]]$'])

S(3, 52, 'ক', r'প্রমাণ কর যে, $tan75°=2+\sqrt{3}$', [
    r'$tan75°=tan(45°+30°)=\frac{1+\frac{1}{\sqrt{3}}}{1-\frac{1}{\sqrt{3}}}=\frac{\sqrt{3}+1}{\sqrt{3}-1}=\frac{(\sqrt{3}+1)^{2}}{2}=\frac{4+2\sqrt{3}}{2}=[[2+\sqrt{3}]]$'])

S(3, 55, 'ক', r'$ΔABC$ এ $A+B=105°$ হলে $sinC$ নির্ণয় কর।', [
    r'$C=180°-105°=75°$',
    r'$sin75°=sin(45°+30°)=\frac{1}{\sqrt{2}}·\frac{\sqrt{3}}{2}+\frac{1}{\sqrt{2}}·\frac{1}{2}=\frac{\sqrt{3}+1}{2\sqrt{2}}=[[\frac{\sqrt{6}+\sqrt{2}}{4}]]$'])

# ======================================================= T-04 যোগফল ↔ গুণফল
S(4, 6, 'ক', r'প্রমাণ কর যে, $sec(\frac{π}{4}+θ)sec(\frac{π}{4}-θ)=2sec2θ$', [
    r'$2cosAcosB=cos(A+B)+cos(A-B)$ সূত্রে:',
    r'$2cos(\frac{π}{4}+θ)cos(\frac{π}{4}-θ)=cos\frac{π}{2}+cos2θ=cos2θ$',
    r'⇒  $cos(\frac{π}{4}+θ)cos(\frac{π}{4}-θ)=\frac{1}{2}cos2θ$',
    r'∴  বামপক্ষ $=\frac{1}{\frac{1}{2}cos2θ}=[[2sec2θ]]$ = ডানপক্ষ'])

S(4, 10, 'ক', r'প্রমাণ কর যে, $sin33°+cos33°=\sqrt{2}cos12°$', [
    r'$cos33°=sin(90°-33°)=sin57°$',
    r'$sin57°+sin33°=2sin\frac{57°+33°}{2}cos\frac{57°-33°}{2}=2sin45°cos12°$',
    r'$=2·\frac{1}{\sqrt{2}}cos12°=[[\sqrt{2}cos12°]]$'])

S(4, 20, 'ক', r'প্রমাণ কর যে, $\frac{sin75°+sin15°}{sin75°-sin15°}=\sqrt{3}$', [
    r'লব $=2sin45°cos30°$;    হর $=2cos45°sin30°$',
    r'$sin45°=cos45°$   ⇒   রাশি $=\frac{cos30°}{sin30°}=cot30°=[[\sqrt{3}]]$'])

S(4, 21, 'ক', r'প্রমাণ কর যে, $sin29°+cos29°=\sqrt{2}cos16°$', [
    r'$cos29°=sin61°$   ⇒   $sin61°+sin29°=2sin45°cos16°=2·\frac{1}{\sqrt{2}}cos16°=[[\sqrt{2}cos16°]]$'])

S(4, 40, 'ক', r'$2P=tan\frac{x+y}{2}+tan\frac{x-y}{2}$ হলে দেখাও যে, $P=\frac{sinx}{cosx+cosy}$', [
    r'$tanu+tanv=\frac{sinu\,cosv+cosu\,sinv}{cosu\,cosv}=\frac{sin(u+v)}{cosu\,cosv}$',
    r'$u=\frac{x+y}{2}$, $v=\frac{x-y}{2}$  ⇒  $u+v=x$;   $2cosu\,cosv=cos(u+v)+cos(u-v)=cosx+cosy$',
    r'$2P=\frac{sinx}{\frac{1}{2}(cosx+cosy)}=\frac{2sinx}{cosx+cosy}$   ⇒   $[[P=\frac{sinx}{cosx+cosy}]]$'])

S(4, 40, 'খ', r'উপরের $P$ এর ক্ষেত্রে $y=90°$ হলে $P$ এর লেখচিত্র অঙ্কন কর ($-\frac{3π}{2}\le x\le \frac{3π}{2}$)।', [
    r'$y=90°$  ⇒  $cosy=0$   ⇒   $P=\frac{sinx}{cosx}=tanx$',
    r'**মান তালিকা:**   $x=0, ±\frac{π}{6}, ±\frac{π}{4}, ±\frac{π}{3}$ এ $tanx=0, ±0.58, ±1, ±1.73$;   $x=±π$ এ $0$',
    r'$x\to \frac{π}{2}$ (বাম দিক থেকে) হলে $tanx\to +∞$ এবং ডান দিক থেকে $-∞$   ⇒   $x=±\frac{π}{2}, ±\frac{3π}{2}$ রেখাগুলো অসীমতট',
    r'পর্যায় $π$;  প্রতি $π$ ব্যবধানে লেখের একই রূপ পুনরাবৃত্ত হয়;  লেখটি মূলবিন্দুগামী ও ক্রমবর্ধমান',
    r'লেখচিত্র: পাশের চিত্রে $[[P=tanx]]$ এর লেখ দেখানো হলো'], 'tanx', 7.2)

S(4, 48, 'ক', r'$sin25°+cos25°$ এর মান কত?', [
    r'$cos25°=sin65°$   ⇒   $sin65°+sin25°=2sin45°cos20°=[[\sqrt{2}cos20°]]$'])

S(4, 53, 'ক', r'$\frac{cos75°+cos15°}{cos75°-cos15°}$ এর মান নির্ণয় কর।', [
    r'লব $=2cos\frac{75°+15°}{2}cos\frac{75°-15°}{2}=2cos45°cos30°$',
    r'হর $=-2sin\frac{75°+15°}{2}sin\frac{75°-15°}{2}=-2sin45°sin30°$',
    r'$cos45°=sin45°$   ⇒   রাশি $=-\frac{cos30°}{sin30°}=-cot30°=[[-\sqrt{3}]]$'])

# ======================================================= T-05 শর্তসাপেক্ষ (যৌগিক)
S(5, 2, 'ক', r'$tanβ=4cotα$ হলে দেখাও যে, $\frac{cos(α+β)}{cos(α-β)}=-\frac{3}{5}$', [
    r'$tanβ=\frac{4}{tanα}$  ⇒  $tanα\,tanβ=4$',
    r'$\frac{cos(α+β)}{cos(α-β)}=\frac{cosαcosβ-sinαsinβ}{cosαcosβ+sinαsinβ}$;  লব-হরকে $cosαcosβ$ দিয়ে ভাগ করে',
    r'$=\frac{1-tanαtanβ}{1+tanαtanβ}=\frac{1-4}{1+4}=[[-\frac{3}{5}]]$'])

S(5, 4, 'খ', r'$msinα+nsinβ=P=mcosα+ncosβ$ হলে দেখাও যে, $cos\frac{α-β}{2}=±\sqrt{\frac{2P^{2}-(m-n)^{2}}{4mn}}$', [
    r'$msinα+nsinβ=P$ … (i),   $mcosα+ncosβ=P$ … (ii);   বর্গ করে যোগ করি:',
    r'$m^{2}(sin^{2}α+cos^{2}α)+n^{2}(sin^{2}β+cos^{2}β)+2mn(cosαcosβ+sinαsinβ)=2P^{2}$',
    r'$m^{2}+n^{2}+2mn\,cos(α-β)=2P^{2}$   ⇒   $cos(α-β)=\frac{2P^{2}-m^{2}-n^{2}}{2mn}$',
    r'$2cos^{2}\frac{α-β}{2}=1+cos(α-β)=\frac{2mn+2P^{2}-m^{2}-n^{2}}{2mn}=\frac{2P^{2}-(m-n)^{2}}{2mn}$',
    r'⇒  $cos^{2}\frac{α-β}{2}=\frac{2P^{2}-(m-n)^{2}}{4mn}$   ⇒   $[[cos\frac{α-β}{2}=±\sqrt{\frac{2P^{2}-(m-n)^{2}}{4mn}}]]$'])

S(9, 4, 'গ', r'$sinx+siny=2sin(x+y)$ এবং $x+y\ne 0$ হলে প্রমাণ কর যে, $tan\frac{x}{2}tan\frac{y}{2}=\frac{1}{3}$', [
    r'$2sin\frac{x+y}{2}cos\frac{x-y}{2}=2·2sin\frac{x+y}{2}cos\frac{x+y}{2}$',
    r'$x+y\ne 0$ বলে $sin\frac{x+y}{2}\ne 0$; উভয়পক্ষ থেকে কেটে:   $\frac{cos\frac{x-y}{2}}{cos\frac{x+y}{2}}=\frac{2}{1}$',
    r'যোজন-বিয়োজন করে:   $\frac{cos\frac{x-y}{2}-cos\frac{x+y}{2}}{cos\frac{x-y}{2}+cos\frac{x+y}{2}}=\frac{2-1}{2+1}$',
    r'$\frac{2sin\frac{x}{2}sin\frac{y}{2}}{2cos\frac{x}{2}cos\frac{y}{2}}=\frac{1}{3}$   ⇒   $[[tan\frac{x}{2}tan\frac{y}{2}=\frac{1}{3}]]$'])

S(5, 6, 'খ', r'$P=\frac{nsinαcosα}{1-nsin^{2}α}-tanβ$ এবং $P=0$ হলে দেখাও যে, $tan(α-β)=(1-n)tanα$', [
    r'$P=0$  ⇒  $tanβ=\frac{nsinαcosα}{1-nsin^{2}α}$;  লব-হরকে $cos^{2}α$ দিয়ে ভাগ করি ($t=tanα$):',
    r'$tanβ=\frac{nt}{sec^{2}α-nt^{2}}=\frac{nt}{1+t^{2}-nt^{2}}=\frac{nt}{1+(1-n)t^{2}}$',
    r'$tanα-tanβ=\frac{t+(1-n)t^{3}-nt}{1+(1-n)t^{2}}=\frac{(1-n)t(1+t^{2})}{1+(1-n)t^{2}}$',
    r'$1+tanα\,tanβ=\frac{1+(1-n)t^{2}+nt^{2}}{1+(1-n)t^{2}}=\frac{1+t^{2}}{1+(1-n)t^{2}}$',
    r'$tan(α-β)=\frac{tanα-tanβ}{1+tanαtanβ}=(1-n)t=[[(1-n)tanα]]$'])

S(5, 7, 'খ', r'$ΔABC$ এ $C=\frac{π}{2}$ হলে প্রমাণ কর যে, $(1+tan\frac{A}{2})(1+tan\frac{B}{2})=2$', [
    r'$A+B=π-\frac{π}{2}=\frac{π}{2}$   ⇒   $\frac{A}{2}+\frac{B}{2}=\frac{π}{4}$   ⇒   $tan(\frac{A}{2}+\frac{B}{2})=1$',
    r'$\frac{tan\frac{A}{2}+tan\frac{B}{2}}{1-tan\frac{A}{2}tan\frac{B}{2}}=1$   ⇒   $tan\frac{A}{2}+tan\frac{B}{2}+tan\frac{A}{2}tan\frac{B}{2}=1$',
    r'উভয়পক্ষে $1$ যোগ করে:  $1+tan\frac{A}{2}+tan\frac{B}{2}+tan\frac{A}{2}tan\frac{B}{2}=2$   ⇒   $[[(1+tan\frac{A}{2})(1+tan\frac{B}{2})=2]]$'])

S(5, 15, 'খ', r'$cosx+cosy=a$ এবং $sinx+siny=b$ হলে $cos(x+y)$ এর মান $a$ ও $b$ এর মাধ্যমে নির্ণয় কর।', [
    r'$2cos\frac{x+y}{2}cos\frac{x-y}{2}=a$,   $2sin\frac{x+y}{2}cos\frac{x-y}{2}=b$   ⇒   ভাগ করে  $tan\frac{x+y}{2}=\frac{b}{a}$',
    r'সূত্র:  $cos2θ=\frac{1-tan^{2}θ}{1+tan^{2}θ}$   ⇒   $cos(x+y)=\frac{1-\frac{b^{2}}{a^{2}}}{1+\frac{b^{2}}{a^{2}}}=[[\frac{a^{2}-b^{2}}{a^{2}+b^{2}}]]$'])

S(5, 21, 'গ', r'$sin2α=Q-sin2β$ এবং $cos2β=P-cos2α$ হলে দেখাও যে, $cos(α+β)=±\frac{P}{\sqrt{P^{2}+Q^{2}}}$', [
    r'$sin2α+sin2β=Q$  ⇒  $2sin(α+β)cos(α-β)=Q$;    $cos2α+cos2β=P$  ⇒  $2cos(α+β)cos(α-β)=P$',
    r'ভাগ করে:  $tan(α+β)=\frac{Q}{P}$   ⇒   $sec^{2}(α+β)=1+\frac{Q^{2}}{P^{2}}=\frac{P^{2}+Q^{2}}{P^{2}}$',
    r'$cos^{2}(α+β)=\frac{P^{2}}{P^{2}+Q^{2}}$   ⇒   $[[cos(α+β)=±\frac{P}{\sqrt{P^{2}+Q^{2}}}]]$'])

S(5, 23, 'গ', r'$φ(x)=cosx$; $pφ(x)+qφ(y)=r=pφ(\frac{π}{2}-x)+qφ(\frac{π}{2}-y)$ হলে দেখাও যে, $φ(\frac{x-y}{2})=±\sqrt{\frac{2r^{2}-(p-q)^{2}}{4pq}}$', [
    r'$φ(\frac{π}{2}-x)=cos(\frac{π}{2}-x)=sinx$   ⇒   $pcosx+qcosy=r$ … (i),   $psinx+qsiny=r$ … (ii)',
    r'বর্গ করে যোগ:  $p^{2}+q^{2}+2pq(cosxcosy+sinxsiny)=2r^{2}$   ⇒   $cos(x-y)=\frac{2r^{2}-p^{2}-q^{2}}{2pq}$',
    r'$2cos^{2}\frac{x-y}{2}=1+cos(x-y)=\frac{2r^{2}-(p-q)^{2}}{2pq}$',
    r'⇒  $[[φ(\frac{x-y}{2})=cos\frac{x-y}{2}=±\sqrt{\frac{2r^{2}-(p-q)^{2}}{4pq}}]]$'])

S(5, 24, 'খ', r'$f(x)=cosx$; $f(α)+f(β)=a$ এবং $f(\frac{π}{2}-α)+f(\frac{π}{2}-β)=b$ হলে দেখাও যে, $sin\frac{α+β}{2}=±\frac{b}{\sqrt{a^{2}+b^{2}}}$', [
    r'$cosα+cosβ=a$  ⇒  $2cos\frac{α+β}{2}cos\frac{α-β}{2}=a$;    $sinα+sinβ=b$  ⇒  $2sin\frac{α+β}{2}cos\frac{α-β}{2}=b$',
    r'ভাগ করে:  $tan\frac{α+β}{2}=\frac{b}{a}$   ⇒   $cot^{2}\frac{α+β}{2}=\frac{a^{2}}{b^{2}}$',
    r'$cosec^{2}\frac{α+β}{2}=1+\frac{a^{2}}{b^{2}}=\frac{a^{2}+b^{2}}{b^{2}}$   ⇒   $[[sin\frac{α+β}{2}=±\frac{b}{\sqrt{a^{2}+b^{2}}}]]$'])

S(5, 29, 'ক', r'$cosαcosβ-sinαsinβ=1$ হলে দেখাও যে, $sinα\,cosecβ+cosα\,secβ=0$', [
    r'$cos(α+β)=1$   ⇒   $sin(α+β)=±\sqrt{1-1}=0$',
    r'বামপক্ষ $=\frac{sinα}{sinβ}+\frac{cosα}{cosβ}=\frac{sinαcosβ+cosαsinβ}{sinβcosβ}=\frac{sin(α+β)}{sinβcosβ}=[[0]]$'])

S(5, 40, 'গ', r'$sinx=a-siny$ এবং $cosx=b-cosy$ হলে দেখাও যে, $sin\frac{x-y}{2}=±\frac{1}{2}\sqrt{4-a^{2}-b^{2}}$', [
    r'$sinx+siny=a$,   $cosx+cosy=b$;   বর্গ করে যোগ:',
    r'$1+1+2(cosxcosy+sinxsiny)=a^{2}+b^{2}$   ⇒   $cos(x-y)=\frac{a^{2}+b^{2}-2}{2}$',
    r'$2sin^{2}\frac{x-y}{2}=1-cos(x-y)=\frac{4-a^{2}-b^{2}}{2}$   ⇒   $sin^{2}\frac{x-y}{2}=\frac{4-a^{2}-b^{2}}{4}$',
    r'∴  $[[sin\frac{x-y}{2}=±\frac{1}{2}\sqrt{4-a^{2}-b^{2}}]]$'])

S(5, 44, 'খ', r'$X=sinα-cosα$, $Y=cosβ-sinβ$ এবং $α\ne β$। $X=Y$ হলে দেখাও যে, $2(α+β)=π$', [
    r'$sinα-cosα=cosβ-sinβ$   ⇒   $sinα+sinβ=cosα+cosβ$',
    r'$2sin\frac{α+β}{2}cos\frac{α-β}{2}=2cos\frac{α+β}{2}cos\frac{α-β}{2}$',
    r'$α\ne β$ (এবং $cos\frac{α-β}{2}\ne 0$) বলে কেটে:  $tan\frac{α+β}{2}=1=tan\frac{π}{4}$',
    r'$\frac{α+β}{2}=\frac{π}{4}$   ⇒   $[[2(α+β)=π]]$'])

S(5, 46, 'খ', r'$p=sin2α$, $q=sin2β$, $r=cos2α$, $s=cos2β$। $p+q=c$, $r+s=d$ হলে দেখাও যে, $cos(2α+2β)=\frac{d^{2}-c^{2}}{d^{2}+c^{2}}$', [
    r'$sin2α+sin2β=2sin(α+β)cos(α-β)=c$;    $cos2α+cos2β=2cos(α+β)cos(α-β)=d$',
    r'ভাগ করে:  $tan(α+β)=\frac{c}{d}$',
    r'$cos2(α+β)=\frac{1-tan^{2}(α+β)}{1+tan^{2}(α+β)}=\frac{1-\frac{c^{2}}{d^{2}}}{1+\frac{c^{2}}{d^{2}}}=[[\frac{d^{2}-c^{2}}{d^{2}+c^{2}}]]$'])

S(5, 47, 'গ', r'$\sqrt{2}cosA-cosB=cos^{3}B$ এবং $\sqrt{2}sinA+sin^{3}B=sinB$ হলে প্রমাণ কর যে, $cosec(A-B)=±3$', [
    r'$\sqrt{2}cosA=cosB(1+cos^{2}B)$ … (i);    $\sqrt{2}sinA=sinB(1-sin^{2}B)=sinB\,cos^{2}B$ … (ii)',
    r'বর্গ করে যোগ ($c=cos^{2}B$):   $2=c(1+c)^{2}+(1-c)c^{2}=c+3c^{2}$   ⇒   $3c^{2}+c-2=0$',
    r'$(3c-2)(c+1)=0$  ⇒  $cos^{2}B=\frac{2}{3}$  ($c=-1$ অগ্রহণযোগ্য)   ⇒   $sin^{2}B=\frac{1}{3}$',
    r'$\sqrt{2}sin(A-B)=\sqrt{2}sinAcosB-\sqrt{2}cosAsinB=sinBcos^{3}B-sinBcosB(1+cos^{2}B)=-sinBcosB$',
    r'$sin^{2}(A-B)=\frac{1}{2}sin^{2}B\,cos^{2}B=\frac{1}{2}·\frac{1}{3}·\frac{2}{3}=\frac{1}{9}$   ⇒   $sin(A-B)=±\frac{1}{3}$   ⇒   $[[cosec(A-B)=±3]]$'])

S(5, 50, 'খ', r'$sinx+siny=a$ এবং $cosx+cosy=b$ হলে $cos(x+y)$ এর মান নির্ণয় কর।', [
    r'$2sin\frac{x+y}{2}cos\frac{x-y}{2}=a$,   $2cos\frac{x+y}{2}cos\frac{x-y}{2}=b$   ⇒   $tan\frac{x+y}{2}=\frac{a}{b}$',
    r'$cos(x+y)=\frac{1-tan^{2}\frac{x+y}{2}}{1+tan^{2}\frac{x+y}{2}}=\frac{1-\frac{a^{2}}{b^{2}}}{1+\frac{a^{2}}{b^{2}}}=[[\frac{b^{2}-a^{2}}{b^{2}+a^{2}}]]$'])

S(5, 54, 'গ', r'$sinC+sinD=p$ এবং $cosC+cosD=q$ হলে প্রমাণ কর যে, $sin\frac{C-D}{2}=±\frac{1}{2}\sqrt{4-p^{2}-q^{2}}$', [
    r'বর্গ করে যোগ:  $2+2(cosCcosD+sinCsinD)=p^{2}+q^{2}$   ⇒   $cos(C-D)=\frac{p^{2}+q^{2}-2}{2}$',
    r'$2sin^{2}\frac{C-D}{2}=1-cos(C-D)=\frac{4-p^{2}-q^{2}}{2}$',
    r'⇒  $sin^{2}\frac{C-D}{2}=\frac{4-p^{2}-q^{2}}{4}$   ⇒   $[[sin\frac{C-D}{2}=±\frac{1}{2}\sqrt{4-p^{2}-q^{2}}]]$'])
