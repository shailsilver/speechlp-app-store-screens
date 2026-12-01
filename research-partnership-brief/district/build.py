import os
here=os.path.dirname(os.path.abspath(__file__))
t=open(os.path.join(here,'template.html')).read()
V={
'district': dict(
 DOCTITLE='SpeechLP School District Partnership Brief',
 TITLE='Extending Speech Practice Beyond the Therapy Room',
 SUB='A pilot and research partnership proposal for school districts',
 INTRO='''<p>School SLPs carry large caseloads, and children need far more practice on their speech sounds than therapy time allows. SpeechLP gives students structured, engaging practice at home and in school, and its companion tool, SpeechTherapist.app, lets SLPs assign that practice and see whether it happened. We are looking for school districts to pilot SpeechLP with their SLPs and students, evaluated by an independent university researcher.</p>''',
 WHO='a district', WHO_SHORT='the district', WHY_WHO='districts',
 ASK='''  <li><b>A pilot with a comparison group:</b> SLPs at two or more schools and students on their speech sound caseloads, for at least 10 weeks.</li>
  <li><b>A district contact,</b> such as the special education or related-services lead.</li>
  <li><b>Research approval</b> through the district&rsquo;s process, with an independent university evaluator leading the study.</li>
  <li><b>A signed data privacy agreement</b> and any state student-privacy documents.</li>''',
 FIT='''<p><b>Fit with district priorities.</b> A pilot supports literacy goals, since clear speech sounds and sound awareness are building blocks for phonics and decoding. It also helps SLPs extend practice between sessions when speech-language staff are in short supply, and gives SLPs data on home practice for students they serve. SpeechLP can also fit within a multi-tiered system of supports (MTSS), for example as part of Tier 2 or Tier 3 intervention, and in preschool classroom centers.</p>''',
 PILOT='''  <li><b>Who:</b> SLPs at two or more elementary schools and students on their caseloads working on speech sounds, for at least 10 weeks.</li>
  <li><b>How:</b> SLPs choose each student&rsquo;s target sounds in SpeechTherapist.app; students practice at home with a caregiver, and in school where the SLP chooses.</li>
  <li><b>Evaluator:</b> an independent university researcher leads the design, ethics approval, and analysis.</li>''',
 PRIVACY='For a pilot, SpeechLP signs the district&rsquo;s data privacy agreement, uses student data only for the pilot, and never sells or advertises with it.',
 NEXT='a 30-minute call with your special education or related-services team to see whether a pilot fits.',
 OUT='SpeechLP_District_Partnership_Brief'),
'buffalo': dict(
 DOCTITLE='SpeechLP Partnership Brief for Buffalo Public Schools',
 TITLE='Extending Speech Practice Beyond the Therapy Room',
 SUB='A pilot and research partnership proposal for Buffalo Public Schools',
 INTRO='''<p>Buffalo Public Schools&rsquo; SLPs, like SLPs across New York, serve large caseloads, and children need far more practice on their speech sounds than therapy time allows. SpeechLP gives students structured, engaging practice at home and in school, and its companion tool, SpeechTherapist.app, lets SLPs assign that practice and see whether it happened. We would like to explore a small pilot with Buffalo&rsquo;s SLPs and students, evaluated by an independent university researcher.</p>''',
 WHO='Buffalo Public Schools', WHO_SHORT='Buffalo Public Schools', WHY_WHO='Buffalo',
 ASK='''  <li><b>A pilot with a comparison group:</b> SLPs at two or more elementary schools and K&ndash;2 students on their speech sound caseloads, for at least 10 weeks.</li>
  <li><b>A district contact</b> in special education or related services.</li>
  <li><b>Research approval</b> through the Office of Shared Accountability&rsquo;s research request process, submitted with our university evaluator.</li>
  <li><b>A signed BPS Data Privacy Agreement</b>, with the Parents&rsquo; Bill of Rights and supplemental information required under New York Education Law &sect;2-d.</li>''',
 FIT='''<p><b>Fit with Buffalo&rsquo;s priorities.</b> A pilot would support academic excellence and the whole child, two priorities of the district&rsquo;s strategic plan, <i>Moving Forward Together</i>. It also connects to the district&rsquo;s science-of-reading work: clear speech sounds and sound awareness are building blocks for phonics and decoding. And it would help SLPs extend practice between sessions at a time when speech-language staff are in high demand.</p>''',
 PILOT='''  <li><b>Who:</b> SLPs at two or more Buffalo elementary schools and K&ndash;2 students on their caseloads working on speech sounds, for at least 10 weeks.</li>
  <li><b>How:</b> SLPs choose each student&rsquo;s target sounds in SpeechTherapist.app; students practice at home with a caregiver, and in school where the SLP chooses.</li>
  <li><b>Evaluator:</b> an independent researcher, ideally from a Western New York university, leads the design, ethics approval, and analysis.</li>''',
 PRIVACY='For a pilot, SpeechLP would sign the BPS Data Privacy Agreement and provide the Parents&rsquo; Bill of Rights and supplemental information required under New York Education Law &sect;2-d. Student data would be used only for the pilot and never sold or used for advertising.',
 NEXT='a 30-minute call with Buffalo&rsquo;s special education or related-services team to see whether a pilot fits.',
 OUT='SpeechLP_Buffalo_Public_Schools_Partnership_Brief'),
}
for k,v in V.items():
    s=t
    for key,val in v.items(): s=s.replace('{{%s}}'%key,val)
    assert '{{' not in s, k
    open(os.path.join(here,f'{k}.html'),'w').write(s)
print('built')
