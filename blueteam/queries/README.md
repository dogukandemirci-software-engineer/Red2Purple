# SIEM Query Starters

Aşağıdaki alanlar Sysmon ve Windows Event Log normalizasyonundan sonra sorgulanmalıdır:

```text
ProcessCreate | where Image endswith_any ('\\nmap.exe','\\nuclei.exe')
ProcessCreate | where CommandLine has_any ('kerberoast','asreproast','dcsync','beacon')
NetworkConnect | summarize count() by Image, DestinationIp, DestinationPort, bin(TimeGenerated, 5m)
```

Sorgular SIEM ürününe göre uyarlanmalı, önce yalnızca `lab=true` olaylarıyla test edilmeli ve production'a alınmadan önce false-positive ölçümü yapılmalıdır.
