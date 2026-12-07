# Active Directory Home Lab

**Status: proposed lab — deployment and validation not yet documented.**

## Objective

Build a small isolated Windows domain to practice identity administration, DNS troubleshooting, Group Policy, least privilege, and basic security auditing.

## Proposed topology

```mermaid
flowchart LR
    DC["DC01: Windows Server / AD DS / DNS"] --- NET["Isolated virtual network"]
    NET --- PC["CLIENT01: Windows Pro or Enterprise"]
```

Use a hypervisor compatible with your computer, licensed or evaluation Windows media, and a private virtual network. Keep the lab separate from production environments and use only fictional identities. Do not expose the domain controller to the internet.

## Build and validation checklist

- [ ] Create the Windows Server and Windows client VMs; take clean snapshots.
- [ ] Assign a stable private IP to DC01 and install the AD DS role.
- [ ] Promote DC01 to a new forest (example: `ad.example.test`) with DNS.
- [ ] Point the client DNS resolver at DC01 and join the test domain.
- [ ] Create organizational units, standard users, and security groups.
- [ ] Apply a test Group Policy and validate it with `gpresult /r`.
- [ ] Test authorized sign-in and one intentionally incorrect password with a fictional account; review Windows Security events 4624 and 4625.
- [ ] Record DNS resolution, domain join status, policy results and lessons learned.

## Evidence to collect

| Validation | Expected evidence | Actual result |
| --- | --- | --- |
| Domain join | Client membership in the lab domain | Pending |
| DNS | Domain controller name resolves from client | Pending |
| Group Policy | Expected policy appears in client results | Pending |
| Audit logs | Relevant event IDs observed when audit policy is enabled | Pending |

No successful deployment or test results are claimed here. Add sanitized screenshots and observed outcomes after completing the lab. Never commit credentials, personal information, or real customer data.

## References

- [Microsoft Learn — Install AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/install-active-directory-domain-services--level-100-)
- [Microsoft Learn — Audit logon](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-logon)
