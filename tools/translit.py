import re
C={'ക':'k','ഖ':'kh','ഗ':'g','ഘ':'gh','ങ':'ṅ','ച':'c','ഛ':'ch','ജ':'j','ഝ':'jh','ഞ':'ñ','ട':'ṭ','ഠ':'ṭh','ഡ':'ḍ','ഢ':'ḍh','ണ':'ṇ','ത':'t','ഥ':'th','ദ':'d','ധ':'dh','ന':'n','പ':'p','ഫ':'ph','ബ':'b','ഭ':'bh','മ':'m','യ':'y','ര':'r','ല':'l','വ':'v','ശ':'ś','ഷ':'ṣ','സ':'s','ഹ':'h','ള':'ḷ','ഴ':'ḻ','റ':'ṟ'}
V={'അ':'a','ആ':'ā','ഇ':'i','ഈ':'ī','ഉ':'u','ഊ':'ū','ഋ':'ṛ','ൠ':'ṝ','എ':'e','ഏ':'ē','ഐ':'ai','ഒ':'o','ഓ':'ō','ഔ':'au'}
S={'ാ':'ā','ി':'i','ീ':'ī','ു':'u','ൂ':'ū','ൃ':'ṛ','െ':'e','േ':'ē','ൈ':'ai','ൊ':'o','ോ':'ō','ൗ':'au','ൌ':'au'}
CH={'ൻ':'n','ർ':'r','ൽ':'l','ൾ':'ḷ','ൺ':'ṇ','ൿ':'k'}
def tr(s):
    s=s.replace('‌','')
    out=[];i=0;n=len(s)
    while i<n:
        c=s[i]
        if c in C:
            b=C[c];i+=1
            nx=s[i] if i<n else ''
            if nx=='്':
                i+=1
                if i<n and s[i]=='‍':
                    i+=1; out.append(b)   # chillu form
                else: out.append(b)       # conjunct: consonant without vowel
            elif nx in S: out.append(b+S[nx]);i+=1
            else: out.append(b+'a')
        elif c in V: out.append(V[c]);i+=1
        elif c in CH: out.append(CH[c]);i+=1
        elif c=='ം': out.append('ṁ');i+=1
        elif c=='ഃ': out.append('ḥ');i+=1
        elif c=='ഽ': out.append('’');i+=1
        elif c in ('്','‍'): i+=1
        else: out.append(c);i+=1
    return ''.join(out)
if __name__=='__main__':
    for t in ["ദൈവമേ! കാത്തുകൊള്‍കങ്ങു","ഒന്നൊന്നായെണ്ണിയെണ്ണിത്തൊ-","നീയല്ലോ ദൈവമേ! സൃഷ്ടി-","ക്ഷേത്രം ജ്ഞാനം ദൃക്കുപോലുള്ളം","ആഴിയും തിരയും കാറ്റു-"]: print(tr(t))
