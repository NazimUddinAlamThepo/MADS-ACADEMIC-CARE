import docx,sys,re
from lxml import etree
def L(f): return list(docx.Document(f).element.body)
T=lambda e:''.join(x.text or '' for x in e.iter() if x.tag.endswith('}t')).strip()
for a,b,tag in (('base.docx','n1.docx','উদাহরণ'),('qbase.docx','q1.docx','প্রশ্ন')):
    A,B=L(a),L(b)
    def sp(X):
        h=next(i for i,e in enumerate(X) if T(e).startswith('টাইপ ৫')); p=next(i for i in range(h,len(X)) if T(X[i])=='নিজে করো'); return X[:h+1],X[h+1:p],X[p:-1]
    a3,b3=sp(A),sp(B); c=lambda X:[etree.tostring(e,method='c14n') for e in X]
    print(a,'before same',c(a3[0])==c(b3[0]),'after same',c(a3[2])==c(b3[2]))
    q=lambda X:[re.sub(r'^\S+ ৫\.[০-৯]+ : ?','',T(e)) for e in X if re.match(tag+r' ৫\.',T(e))]
    n=[re.match(r'\S+ (৫\.[০-৯]+)',T(e)).group(1) for e in b3[1] if re.match(tag+r' ৫\.',T(e))]
    print('questions',len(q(a3[1])),len(q(b3[1])),'same set',sorted(q(a3[1]))==sorted(q(b3[1])),n[0],n[-1]); 
    print('leftover',[T(e)[:60] for e in b3[1] if re.search(r'\$|\[\[|\]\]|\\|\*\*|##|@',T(e))])
