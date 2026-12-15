# 2026-12-20T09:00:00 Cairo · image etherscape.png

FIRST COMMENT:
Sources:
Intel newsroom: https://www.intel.com/content/www/us/en/newsroom/news/client-computing/etherscape-network-cards-cloud-isolation.html
SecurityWeek: https://www.securityweek.com/intels-etherscape-attack-turns-network-cards-into-a-vm-escape-route/

---

In the cloud, the wall between your VM and the next customer's is supposed to be the hypervisor. Intel showed a way around it: the network card.

The research is called Etherscape (Intel INT31, presented at Black Hat Europe).

How it works, in plain English:
↳ Cloud providers use SR-IOV to split one physical network card into many "virtual functions"
↳ Each VM gets direct access to one, for speed
↳ But a driver on the host still handles management requests from those VMs
↳ Send that driver specially crafted commands from inside a VM, and you can exploit bugs in it

The result: code execution in the host kernel, starting from an unprivileged VM. From there, potentially, other tenants' data.

Why it matters:
↳ It's hypervisor-agnostic, it doesn't depend on which hypervisor the cloud runs
↳ A follow-up hunt found 25+ more high or critical driver flaws
↳ Intel says the attack surface extends to other hardware accelerators, and clouds now lean heavily on GPUs and DPUs

The good news: Intel worked with partners on patches before disclosure, and is releasing an open-source fuzzer so other vendors can test their drivers.

If you run your own virtualization, keep NIC drivers and firmware in the patch cycle. They rarely get the attention the hypervisor does.

Do you patch NIC drivers as seriously as your OS? 👇

🔔 Follow me for cloud and zero-day security explained in plain English.

#cybersecurity #cloudsecurity #infosec
