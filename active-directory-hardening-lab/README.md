# Active Directory Hardening and Account Recovery Lab

After investigating suspicious Windows logons in Splunk, I used a Windows Server 2022 lab to practise the response side of the incident. I reviewed account access in Active Directory, simulated a password reset, and configured Group Policy controls for repeated sign-in failures, Remote Desktop access and logon auditing.

**Tools:** Windows Server 2022, Active Directory Domain Services, Active Directory Users and Computers, and Group Policy Management.

## Account access and recovery

I created a standard lab account and verified that its only group membership was **Domain Users**. I restricted its logon hours to weekdays, then simulated credential recovery by resetting its password and requiring a password change at the next sign-in. The reset was performed on the lab account created for the exercise. The status of the Administrator account observed in the historical logs remained unresolved.

## Password and account lockout policy

I reviewed the existing password policy and configured account lockout settings in the Default Domain Policy.

| Control | Lab setting |
| --- | --- |
| Minimum password length | 14 characters |
| Password complexity | Enabled |
| Password history | 24 passwords remembered |
| Minimum and maximum password age | 1 day and 42 days |
| Reversible password encryption | Disabled |
| Account lockout threshold | 10 invalid attempts |
| Lockout duration | 15 minutes |
| Failed-attempt counter reset | 15 minutes |

![Account lockout settings in the Default Domain Policy](images/account-lockout-policy.png)

![Password settings in the Default Domain Policy](images/password-policy.png)

## Remote Desktop access and logon auditing

In the Server Hardening GPO, I configured **Allow log on through Remote Desktop Services** for `BUILTIN\Administrators` only. I also configured **Audit Logon** to record both successes and failures, so future investigations can compare authentication activity against failed logon bursts.

![Remote Desktop logon rights configured for the Administrators group](images/rdp-user-right.png)

![Audit Logon configured for successful and failed sign-ins](images/audit-logon-policy.png)

The screenshots show the lab policy settings. I would verify effective policy on the domain controller and test sign-in behaviour before treating the controls as validated.

## Related project

[Windows Logon Investigation with Splunk](https://github.com/cozywwill/technical-portfolio/tree/main/splunk-windows-logon-investigation)
