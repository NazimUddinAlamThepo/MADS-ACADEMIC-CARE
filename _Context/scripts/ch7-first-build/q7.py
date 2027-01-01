# -*- coding: utf-8 -*-
# Question-only version of b7 (same types, groups, numbering and tags; no solutions, boxes or tables)
import b7
START, KIND, XLAB = b7.START, b7.KIND, b7.XLAB
TITLE = 'Board & Admission Question Sheet : টাইপভিত্তিক প্রশ্ন (শুধু প্রশ্ন)'
HDR = b7.HDR
OUT = 'q7'
D = []
for b in b7.D:
    c = b[0]
    if c == 'H' and not b[1].startswith(('টাইপ', 'পরিশিষ্ট')):
        break                      # প্রশ্নসূচি / উত্তরমালা: not needed
    if c in ('H', 'C', 'CS', 'SC'):
        D.append(b)
    elif c == 'X':
        D.append(('X', b[1], b[2], []))
        if len(b) > 4 and b[1].startswith('চিত্রে'):   # the figure is part of the question
            D.append(('IMG', b[4], b[5]))
assert sum(1 for b in D if b[0] == 'X') == 385
