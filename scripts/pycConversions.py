import sys,string,re

inString = sys.stdin.read()
foo = inString

foo = foo.replace("VBF","VBP")
foo = foo.replace("VLF","VLP")
foo = foo.replace("HVF","HVP")

foo = foo.replace("VBP איז","BEF איז")
foo = foo.replace("VBP <איז","BEF <איז")
foo = foo.replace("VBP בין","BEF בין")
foo = foo.replace("VBP זײַנען","BEF זײַנען")
foo = foo.replace("VBP זענען","BEF זענען")
foo = foo.replace("VB זײַן","BE זײַן")
foo = foo.replace("VB זײן","BE זײן")
foo = foo.replace("VBN געװען","BEN געװען")
foo = foo.replace("VBN געװעזן","BEN געװעזן")

foo = foo.replace("VBP האָב", "HVP האָב")
foo = foo.replace("VBP האָסט", "HVP האָסט")
foo = foo.replace("VBN געהאַט", "HVN געהאַט")
foo = foo.replace("VBP האָט", "HVP האָט")

foo = foo.replace("(ADVP (ADV שױן","(ADVP-DIAGN-TMP (ADV שױן")
foo = foo.replace("PRO מע","MAN מע")
foo = foo.replace("PRO מ’>","MAN מ’>")

foo = foo.replace("ADV אַזױ","ADVR אַזױ")
foo = foo.replace("ADV אַזױ","ADVR אַזױ")
foo = foo.replace("(ADV צוריק","(RP-ADV צוריק")
foo = foo.replace("(ADV אװעק","(RP-ADV אװעק")
foo = foo.replace("(ADV אװעק>","(RP-ADV אװעק>")

foo = foo.replace("(ADV אַװעק","(RP-ADV אַװעק")
foo = foo.replace("(ADV אַװעק>","(RP-ADV אַװעק>")

foo = foo.replace("(NUM און","(CONJ און")

foo = foo.replace("BEF","BEP")
foo = foo.replace("MDF","MDP")
foo = foo.replace("RDF","RDP")

foo = foo.replace("NP-DTV","NP-OB2")
foo = foo.replace("NP-ACC","NP-OB1")

foo = foo.replace("(C װעלכער","(WPRO װעלכער")

sys.stdout.write(foo)
