from gen import card
card('services.html','POWERSHELL','● MITRE T1543.003',
 'The persistence<br>hiding in<br><span>services.msc</span>',
 'Auto-start services running from<br>places a service should never live.',
 [('cmd','Get-CimInstance Win32_Service','k'),('filter','StartMode = Auto','k'),('flag','path outside OS + app dirs','y'),('look','Temp · ProgramData · Users','r'),('mode','read-only, safe to run','k')],
 'for blue-team scripts', 'green', 96)
card('akira.html','RANSOMWARE','● OPERATION DYSTOPIA',
 'Akira<br><span>disrupted.</span>',
 '13 countries · Europol + Eurojust<br>Bulletproof hosting suspect arrested',
 [('servers','300+ seized or disrupted','k'),('seized','€3M+ (~$3.2M) in crypto/fiat','k'),('victims','1,650+ notified · 50+ countries','y'),('way_in','VPN accounts + edge devices','r'),('leak_site','still online','r')],
 'for threat intel', 'amber', 120)
card('etherscape.html','CLOUD · VM ESCAPE','● BLACK HAT EUROPE',
 'Your VM\'s<br>network card<br><span>is the exit.</span>',
 'Intel INT31 · "Etherscape"<br>SR-IOV driver flaws → host kernel',
 [('from','unprivileged guest VM','y'),('via','crafted commands to NIC driver','r'),('gets','code exec in host kernel','r'),('scope','hypervisor-agnostic','y'),('found','25+ high/critical flaws','r')],
 'for cloud security', 'blue', 96)
