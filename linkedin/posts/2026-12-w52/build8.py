from gen import card
card('sapsaml.html','SAP','● EXPLOITED · MAX SEVERITY',
 'Log in as<br>SAP*.<br><span>No password.</span>',
 'NetWeaver AS ABAP CVE-2026-120017<br>SAML 2.0 signature never checked',
 [('needs','network access + a username','y'),('forged','unsigned SAML responses','r'),('targets','SAP* · DDIC','r'),('seen','automated attempts, Dec','r'),('fix','November SAP patch day','k')],
 'for zero-day alerts', 'amber', 110)
