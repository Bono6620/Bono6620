# 2026-12-27 · image smb.png · published immediately (user request)

FIRST COMMENT:
Sources:
Microsoft (MSRC): https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126983
Samba advisory: https://www.samba.org/samba/security/CVE-2026-126983.html
BleepingComputer: https://www.bleepingcomputer.com/news/security/microsoft-shares-mitigations-for-unpatched-windows-smb-flaw/

---
Windows has an SMB flaw with no patch yet. Microsoft's advice for now: change how your servers sign SMB traffic.

CVE-2026-126983 (CVSS 7.4) is in SMB 3.1.1. When a session negotiates the AES-GMAC signing algorithm, nonces get reused on session binds (SMB Multichannel). That lets an attacker forge validly signed SMB traffic.

What an attacker can do:
↳ Intercept a victim's SMB traffic (man-in-the-middle)
↳ Forge signed requests and responses for that session
↳ Read, modify or delete any file the signed-in user can access
↳ No account on the server needed

Who's affected:
↳ Windows 23H2 and later, Windows Server 2022 and 2025
↳ Only sessions that negotiate AES-GMAC signing
↳ It's a protocol-level bug, so Samba is affected too. Samba already shipped fixes (4.25.3, 4.24.10, 4.23.14)

Status: Microsoft is still working on the Windows update. No exploitation has been reported. The attack needs a man-in-the-middle position, so it's high complexity.

What to do now (Microsoft's options):
1. Enforce SMB encryption. Works right away, but clients without SMB 3.0+ can't connect
2. Remove AES-GMAC from the signing algorithm order, so AES-CMAC is used. Needs a reboot. Don't use this on SMB over RDMA: Microsoft warns of a 0x27 blue screen
3. Disable SMB Multichannel. Kills performance on multi-NIC and RDMA setups
4. SMB over RDMA? Use option 1 only
5. Whatever you choose: keep TCP 445 on trusted network segments only
6. When the patch ships, install it and review which mitigations to keep

Signing was supposed to be the thing that stops SMB tampering. This time the signing itself is the weak spot.

Do you know which of your file servers use SMB Multichannel? 👇

🔔 Follow me for Windows security and zero-days, explained in plain English.

#cybersecurity #Windows #infosec
