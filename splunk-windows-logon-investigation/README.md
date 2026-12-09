# Windows Logon Investigation with Splunk

I used Splunk to investigate suspicious authentication activity on a Windows server during my Diploma of Cyber Security at Victoria University. I reviewed failed and successful logons, built an event timeline and assessed whether the activity was consistent with a possible password-guessing attempt.

## How I investigated

1. Filtered Windows Security logs to the server in scope and grouped failed logons by timestamp and account.
2. Compared failure substatus codes to distinguish unknown usernames from incorrect passwords for a recognised account.
3. Correlated failed logons (4625), successful logons (4624) and explicit credential use (4648) in the final burst.
4. Documented the evidence, the limits of the conclusion and recommended follow-up.

## What I found

| Evidence | Observation |
| --- | --- |
| Repeated failed logons | Bursts appeared at 00:19:28, 00:30:32, 04:25:44 and 22:53:42 on 29 April 2024, using the timestamps displayed in Splunk. |
| Failure reasons | Several usernames returned `0xC0000064` (unknown user). Administrator failures returned `0xC000006A` (incorrect password). |
| Final activity cluster | The review identified 58 failures and two successful Administrator logons in the cluster around 22:53:42. |
| Explicit credentials | Event 4648 recorded `svchost.exe`, running as SYSTEM, supplying Administrator credentials to localhost. |

The repeated attempts were consistent with possible password guessing. The successful Administrator logons made the final cluster worth investigating further. The available evidence left the origin of the activity and whether the successful logons were authorised unresolved.

## Evidence from the assessment report

### Failed logon bursts

![Failed logon counts by target account across the four bursts.](images/failed-logons-by-account.png)

*Failed logon counts by target account across the four bursts.*

![Caller process, process ID and failure reasons for the four bursts.](images/caller-process-and-failure-reasons.png)

*Caller process, process ID and failure reasons for the four bursts.*

![Expanded failed logon record (Event ID 4625) at 22:53:42.](images/event-4625-failed-logon.png)

*Expanded failed logon record (Event ID 4625) at 22:53:42.*

### Administrator session at 22:53:42

![Successful Administrator logon (Event ID 4624).](images/event-4624-successful-logon.png)

*Successful Administrator logon (Event ID 4624).*

![Special privileges assigned to the session (Event ID 4672), correlated by Logon ID.](images/event-4672-special-privileges.png)

*Special privileges assigned to the session (Event ID 4672), correlated by Logon ID.*

![Explicit Administrator credential use targeting localhost (Event ID 4648).](images/event-4648-explicit-credentials.png)

*Explicit Administrator credential use targeting localhost (Event ID 4648).*

### Splunk detection test

![Correlation search grouping Windows logons by minute, host and target account.](images/correlation-search.png)

*Correlation search grouping Windows logons by minute, host and target account.*

![Test results for the Splunk correlation search.](images/correlation-search-results.png)

*Test results for the Splunk correlation search.*

## Recommended follow-up

- Match the logon IDs and review logon types, source fields and process context to see which events belong to the same session.
- Check whether expected services or scheduled tasks explain the localhost activity, and review what happened after the successful logons.
- If the activity is confirmed as unauthorised, contain affected sessions, rotate affected credentials and review privileged account access.
- Use repeated failures within a short window as a triage signal. Review the threshold against normal activity before relying on it for alerts.

## Skills demonstrated

Splunk search and filtering, Windows Security log analysis, event correlation, timeline development and incident reporting.

This educational case study summarises the assessment findings. The original dataset is omitted.
