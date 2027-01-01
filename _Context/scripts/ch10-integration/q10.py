# -*- coding: utf-8 -*-
import re
START = 0
KIND = 'Practice'
TITLE = 'Practice Sheet : যোগজীকরণ 10.3 (Case 01 – Case 21)'
HDR = ['Higher Math 1st Paper', 'অধ্যায় ১০ : যোগজীকরণ', 'Case 01 থেকে Case 21']
OUT = 'q10'
D = []
I = '∫'


K = [0]


def CASE(title, form, rule, qs, nc=3):
    D.append(('H', title))
    forms = [f.strip() for f in re.split(r',\s+(?=\$)|\s+বা\s+', form)]
    D.append(('CB', forms, rule if isinstance(rule, list) else [rule], K[0]))
    K[0] += 1
    D.append(('QG', nc, qs))


def q(s, dx=True):
    return '$' + I + s + ('\\,dx' if dx else '') + '$'


# ------------------------------------------------ basic rules
D += [
('H', 'দুটি বেসিক নিয়ম'),
('C', 'নিয়ম ১ :  উপরে-নিচে $x$ এর ঘাত একই হলে লবকে হরের মতো বানাতে হবে'),
('QG', 3, [q('\\frac{x}{\\sqrt{1-x}}'), q('\\frac{x}{1-x}'), q('\\frac{x^{2}}{x^{2}+4}')]),
('C', 'নিয়ম ২ :  হরে $e^{x}$ সম্বলিত টার্ম আছে কিন্তু লবে নেই, তাহলে প্রথমেই $e^{x}$ সম্বলিত টার্ম দিয়ে লব ও হরকে গুণ করতে হবে'),
('QG', 3, [q('\\frac{1}{e^{x}+1}'), q('\\frac{1}{1+e^{-x}}'), q('\\frac{1}{e^{x}+e^{2x}}'), q('\\frac{1}{e^{x}+e^{-x}}'),
           q('\\frac{tanx+tan^{3}x}{e^{sec^{2}x}+e^{-sec^{2}x}}')]),
]

CASE('Case 01 : a² + x² আকার', '$∫\\frac{dx}{a^{2}+x^{2}}$,   $∫\\frac{dx}{\\sqrt{a^{2}+x^{2}}}$,   $∫\\sqrt{a^{2}+x^{2}}\\,dx$', 'ধরি $x=a\\,tanθ$', [
 q('\\frac{1}{36+x^{2}}'), q('\\frac{1}{4x^{2}+9}'), q('\\frac{1}{(a^{2}+x^{2})^{\\frac{3}{2}}}'), q('\\frac{1}{(x^{2}+9)^{2}}'),
 q('\\frac{1}{x\\sqrt{x^{2}+1}}'), q('\\frac{1}{(x^{2}+1)\\sqrt{x^{2}+4}}'), q('\\frac{3x^{2}}{1+x^{6}}'), q('\\frac{x}{x^{4}+1}'),
 q('\\frac{x}{x^{4}+3}'), q('\\frac{5e^{2x}}{1+e^{4x}}'), q('\\sqrt{a^{2}+4x^{2}}'), q('\\sqrt{9x^{2}+16}'), q('\\sqrt{4x^{2}+25}')])

CASE('Case 02 : a² − x² আকার', '$∫\\frac{dx}{a^{2}-x^{2}}$,   $∫\\frac{dx}{\\sqrt{a^{2}-x^{2}}}$,   $∫\\sqrt{a^{2}-x^{2}}\\,dx$', 'ধরি $x=a\\,sinθ$', [
 q('\\frac{1}{36-4x^{2}}'), q('\\frac{1}{\\sqrt{5-4x^{2}}}'), q('\\frac{cosx}{3+cos^{2}x}'), q('\\frac{1}{\\sqrt{2-3x^{2}}}'),
 q('\\frac{sec^{2}x}{\\sqrt{1-tan^{2}x}}'), q('\\frac{x^{2}}{\\sqrt{1-x^{6}}}'), q('\\frac{1}{(1+x^{2})\\sqrt{1-x^{2}}}'),
 q('\\sqrt{1-a^{2}x^{2}}'), q('\\sqrt{a^{2}-4x^{2}}')])

CASE('Case 03 : x² − a² আকার', '$∫\\frac{dx}{x^{2}-a^{2}}$,   $∫\\frac{dx}{\\sqrt{x^{2}-a^{2}}}$,   $∫\\sqrt{x^{2}-a^{2}}\\,dx$', 'ধরি $x=a\\,secθ$', [
 q('\\frac{1}{x^{2}-16}'), q('\\frac{1}{9x^{2}-16}'), q('\\frac{1}{x\\sqrt{x^{4}-1}}'), q('\\frac{1}{x\\sqrt{x^{2}-a^{2}}}'),
 q('\\frac{x^{2}}{\\sqrt{x^{2}-a^{2}}}'), q('\\frac{1}{x^{2}\\sqrt{x^{2}-a^{2}}}'), q('\\frac{1}{(x^{2}-a^{2})^{\\frac{3}{2}}}'), q('\\frac{x}{\\sqrt{x^{2}-a^{2}}}')])

CASE('Case 04 : Quadratic আকার', '$∫\\frac{dx}{\\text{Quadratic}}$,   $∫\\frac{dx}{\\sqrt{\\text{Quadratic}}}$,   $∫\\sqrt{\\text{Quadratic}}\\,dx$', 'Quadratic কে পূর্ণবর্গ আকারে লিখে Case 01–03 এর কোনো একটিতে আনতে হবে', [
 q('\\frac{1}{x^{2}+6x+13}'), q('\\frac{1}{x^{2}-4x+8}'), q('\\frac{1}{\\sqrt{x^{2}+6x+10}}'), q('\\frac{1}{\\sqrt{x^{2}-4x+7}}'),
 q('\\sqrt{x^{2}+6x+13}'), q('\\sqrt{x^{2}-4x+8}'), q('\\frac{1}{x^{2}+x}'), q('\\frac{1}{5+4x-x^{2}}'), q('\\frac{1}{\\sqrt{(x-3)(5-x)}}')])

CASE('Case 05 : Quadratic ÷ Quadratic', '$∫\\frac{\\text{লব}}{\\text{Quadratic}}dx=∫\\left(\\text{ভাগফল}+\\frac{\\text{অবশিষ্ট}}{\\text{Quadratic}}\\right)dx$', 'লবকে হর দিয়ে ভাগ করে ভাগফল + অবশিষ্ট/হর আকারে ভাঙতে হবে', [
 q('\\frac{x^{2}+2x-1}{x^{2}+2x-3}'), q('\\frac{x^{2}+4x+5}{x^{2}+4x+2}'), q('\\frac{2x^{3}+5x^{2}-3x+7}{x^{2}+2x-3}'), q('\\frac{2x^{4}+3x^{3}-5x^{2}+7x-4}{x^{2}+2x-3}')], nc=2)

CASE('Case 06 : Linear ÷ Quadratic', '$∫\\frac{\\text{Linear}}{\\sqrt{\\text{Quadratic}}}dx$   বা   $∫\\frac{\\text{Linear}}{\\text{Quadratic}}dx$',
     'Linear $=A\\frac{d}{dx}(\\text{Quadratic})+B$ লিখে দুই ভাগে ভাঙতে হবে', [
 q('\\frac{x+1}{\\sqrt{x^{2}-2x+5}}'), q('\\frac{2x-1}{\\sqrt{x^{2}+4x+8}}'), q('\\frac{x+1}{x^{2}-2x+5}'), q('\\frac{2x-1}{x^{2}+4x+8}')], nc=2)

D += [
('C', 'সারসংক্ষেপ :  $∫\\frac{dx}{f(x)\\sqrt{φ(x)}}$'),
('TABW', [2300, 2300, 6398], [
 ['$f(x)$ এর মাত্রা', '$φ(x)$ এর মাত্রা', 'কী ধরতে হবে'],
 ['1', '1', '$φ(x)=z^{2}$'],
 ['1', '2', '$f(x)=\\frac{1}{z}$  অথবা  $x=a\\,tanθ$,  $x=a\\,sinθ$,  $x=a\\,secθ$'],
 ['2', '1', '$φ(x)=z^{2}$'],
 ['2', '2', 'Quadratic $=x^{2}z^{2}$  অথবা  $x=\\frac{1}{z}$  অথবা  $x=a\\,tanθ$,  $a\\,sinθ$,  $a\\,secθ$']]),
]

CASE('Case 07 : Linear × √Quadratic', '$∫\\frac{dx}{(\\text{Linear})\\sqrt{\\text{Quadratic}}}$', 'Linear $=\\frac{1}{z}$;   Linear যদি Quadratic এর অন্তরজ হয় তবে Quadratic $=z^{2}$ (Special)', [
 q('\\frac{1}{(x+1)\\sqrt{3x^{2}+2x+1}}'), q('\\frac{1}{(4x+6)\\sqrt{2x^{2}+6x+1}}'), q('\\frac{1}{(1+x)\\sqrt{1-x^{2}}}')], nc=2)

CASE('Case 08 : একঘাত রাশির বর্গমূল', '$∫\\frac{dx}{(\\text{Quadratic})\\sqrt{\\text{Linear}}}$,   $∫\\frac{dx}{(\\text{Linear})\\sqrt{\\text{Linear}}}$,   $∫(\\text{Linear})\\sqrt{\\text{Linear}}\\,dx$,   $∫(\\text{Quadratic})\\sqrt{\\text{Linear}}\\,dx$',
     'রুটের ভিতরের একঘাত রাশি $=z^{2}$', [
 q('\\frac{1}{(2x-3)\\sqrt{x+1}}'), q('(2x-3)\\sqrt{x+1}'), q('\\frac{1}{(x^{2}+2x+3)\\sqrt{x+1}}'), q('(x^{2}+2x+3)\\sqrt{x+1}')], nc=2)

CASE('Case 09 : Quadratic × √Quadratic', '$∫\\frac{dx}{(\\text{Quadratic-1})\\sqrt{\\text{Quadratic-2}}}$', 'Quadratic-2 $=x^{2}z^{2}$ (easy)  অথবা  $x=\\frac{1}{z}$', [
 q('\\frac{1}{(1+x^{2})\\sqrt{1-x^{2}}}')], nc=2)

CASE('Case 10 : √((a ± x)/(a ∓ x)) আকার', '$∫\\sqrt{\\frac{a+x}{a-x}}dx$   বা   $∫\\sqrt{\\frac{a-x}{a+x}}dx$', 'লবে রুট মুক্ত করতে হবে, তাই লবের ফাংশন দ্বারা উপরে-নিচে গুণ করতে হবে', [
 q('\\sqrt{\\frac{1+x}{1-x}}'), q('\\sqrt{\\frac{5-x}{5+x}}')], nc=2)

CASE('Case 11 : x⁴ ± … আকার', '$∫\\frac{x^{2}±1}{x^{4}+kx^{2}+1}dx$', ['উপরে-নিচে $x^{2}$ দ্বারা ভাগ করতে হবে', 'লব $x^{2}+1$ হলে $x-\\frac{1}{x}=z$;    লব $x^{2}-1$ হলে $x+\\frac{1}{x}=z$'], [
 q('\\frac{x^{2}+1}{x^{4}+1}'), q('\\frac{x^{2}-1}{x^{4}+1}'), q('\\frac{x^{2}}{x^{4}+1}'), q('\\frac{1}{x^{4}+1}'), q('\\sqrt{tanx}'),
 q('\\sqrt{cotx}'), q('(\\sqrt{tanx}+\\sqrt{cotx})'), q('\\frac{x^{2}-1}{x^{4}+x^{2}+1}'), q('\\frac{a^{2}-x^{2}}{(a^{2}+x^{2})^{2}}')])

CASE('Case 12 : x এর ভগ্নাংশ ঘাত', '$∫\\frac{a+b\\sqrt[q]{x^{p}}}{c+d\\sqrt[s]{x^{r}}}dx$', '$x=z^{n}$,  যেখানে $n=$ ল.সা.গু.$(q, s)$', [
 q('\\frac{1}{x^{\\frac{1}{2}}-x^{\\frac{1}{4}}}'), q('\\frac{\\sqrt{x}}{1+\\sqrt[3]{x}}')], nc=2)

CASE('Case 13 : sin বা cos এর বিজোড় ঘাত', '$∫sin^{\\text{বিজোড়}}x\\,dx$   বা   $∫cos^{\\text{বিজোড়}}x\\,dx$', '$sin^{\\text{বিজোড়}}x$ এ $cosx=z$;    $cos^{\\text{বিজোড়}}x$ এ $sinx=z$', [
 q('sin^{3}x'), q('sin^{5}x'), q('cos^{7}x')])

CASE('Case 14 : tan, sec, cot, cosec এর ঘাত', '$∫tan^{n}x\\,dx$,   $∫sec^{n}x\\,dx$,   $∫cot^{n}x\\,dx$,   $∫cosec^{n}x\\,dx$', [
 '$tan^{n}x$:  $tan^{2}x$ আলাদা করে, বাকি অংশকে $secx$ এর মাধ্যমে রূপান্তর করতে হবে',
 '$sec^{n}x$:  $sec^{2}x$ আলাদা করে, বাকি অংশকে $tanx$ এর মাধ্যমে রূপান্তর করতে হবে',
 '$cot^{n}x$:  $cot^{2}x$ আলাদা করে, বাকি অংশকে $cosecx$ এর মাধ্যমে রূপান্তর করতে হবে',
 '$cosec^{n}x$:  $cosec^{2}x$ আলাদা করে, বাকি অংশকে $cotx$ এর মাধ্যমে রূপান্তর করতে হবে'], [
 q('tan^{3}x'), q('tan^{4}x'), q('cosec^{5}x'), q('sec^{4}x'), q('cot^{5}x')])

CASE('Case 15 : sin ও cos উভয়ের বিজোড় ঘাত', '$∫sin^{\\text{বিজোড়}}x·cos^{\\text{বিজোড়}}x\\,dx$', '$sinx$ ও $cosx$ এর উভয় ঘাত বিজোড় হলে, যার ঘাত বেশি সেটিকে $z$ ধরে সমাধান করতে হবে', [
 q('sin^{5}x\\,cos^{3}x'), q('sin^{3}x\\,cos^{7}x')], nc=2)

CASE('Case 16 : একটি বিজোড়, একটি জোড় ঘাত', '$∫sin^{\\text{বিজোড়}}x·cos^{\\text{জোড়}}x\\,dx$   বা   $∫sin^{\\text{জোড়}}x·cos^{\\text{বিজোড়}}x\\,dx$', 'যার ঘাত বিজোড়, তার অপরটিকে $z$ ধরে সমাধান করতে হবে (বিজোড় ঘাতের একটি গুণনীয়ক $dz$ তে যায়)', [
 q('sin^{5}x\\,cos^{4}x'), q('sin^{4}x\\,cos^{7}x')], nc=2)

CASE('Case 17 : sin ও cos উভয়ের জোড় ঘাত', '$∫sin^{\\text{জোড়}}x·cos^{\\text{জোড়}}x\\,dx$', '$sin^{2}x=\\frac{1-cos2x}{2}$,   $cos^{2}x=\\frac{1+cos2x}{2}$ ব্যবহার করে সমাধান করতে হবে', [
 q('sin^{4}x\\,cos^{2}x')], nc=2)

CASE('Case 18 : sin ও cos এর ঋণাত্মক ঘাত', '$∫sin^{-m}x·cos^{-n}x\\,dx$   বা   $∫\\frac{dx}{sin^{m}x\\,cos^{n}x}$', '$|m+n|$ জোড় হলে $cos^{|m+n|}x$ দ্বারা উপরে-নিচে ভাগ করতে হবে', [
 q('\\frac{1}{sinx\\,cos^{3}x}'), q('\\frac{1}{\\sqrt{sin^{3}x}\\sqrt{cos^{5}x}}'), q('\\frac{1}{\\sqrt{sinx}\\sqrt{cos^{7}x}}')])

CASE('Case 19 : sin, cos এর combination ÷ combination', '$∫\\frac{sinx, cosx\\text{ এর combination}}{sinx, cosx\\text{ এর combination}}dx$', 'লবকে $m·f(x)+n·f′(x)$ আকারে লিখতে হবে, যেখানে $f(x)$ = হরের $sinx$, $cosx$ এর combination', [
 q('\\frac{cosx+2sinx}{sinx+2cosx}'), q('\\frac{1}{5+cotx}'), q('\\frac{1}{1-cotx}'), q('\\frac{1}{1+tanx}')], nc=2)

CASE('Case 20 : sin² ও cos² এর রৈখিক রাশি হরে', '$∫\\frac{dx}{a\\,sin^{2}x±b\\,cos^{2}x}$,   $∫\\frac{dx}{a\\,cos^{2}x±b\\,sin^{2}x}$,   $∫\\frac{dx}{\\text{ধ্রুবক}±\\text{ধ্রুবক}×cos^{2}x}$,   $∫\\frac{dx}{\\text{ধ্রুবক}±\\text{ধ্রুবক}×sin^{2}x}$', 'উপরে-নিচে $cos^{2}x$ দ্বারা ভাগ করতে হবে', [
 '$∫\\frac{dθ}{1+3cos^{2}θ}$', q('\\frac{1}{1+cos^{2}x}'), q('\\frac{1}{4cos^{2}x+9sin^{2}x}'), q('\\frac{1}{a^{2}-b^{2}cos^{2}x}'), q('\\frac{1}{cos^{4}x+sin^{4}x+sin^{2}x\\,cos^{2}x}')], nc=2)

CASE('Case 21 : a ± b sinx বা a ± b cosx হরে', '$∫\\frac{dx}{a±b\\,sinx}$,   $∫\\frac{dx}{a±b\\,cosx}$,   $∫\\frac{dx}{a\\,sinx±b\\,cosx}$,   $∫\\frac{dx}{a\\,cosx±b\\,sinx}$', ['$tan\\frac{x}{2}=z$  ধরলে   $sinx=\\frac{2z}{1+z^{2}}$,    $cosx=\\frac{1-z^{2}}{1+z^{2}}$,    $dx=\\frac{2\\,dz}{1+z^{2}}$'], [
 q('\\frac{1}{5+4cosx}'), q('\\frac{1}{1+sinx-cosx}'), q('\\frac{1}{3sinx+2cosx+5}'), q('\\frac{1}{a+b\\,cosx}'), q('\\frac{1}{sinx+cosx}'),
 q('\\frac{1}{a\\,cosx-b\\,sinx}'), q('\\frac{sin2x}{sinx+cosx}'), q('\\frac{1}{\\sqrt{x}+\\sqrt{1-x}}')])

D += [
('H', 'কিছু ব্যতিক্রমী অঙ্ক'),
('QG', 3, [q('\\frac{sin(x+b)}{sin(x+a)}'), q('\\frac{1}{\\sqrt{(x-α)(β-x)}}'), q('\\frac{1}{x(x^{4}-1)}'), q('\\sqrt{1+e^{x}}'),
           q('\\frac{sinx}{sin(x+a)}'), q('\\frac{sin2x}{sinx+cosx}'), q('\\sqrt{1+secx}')]),
]
