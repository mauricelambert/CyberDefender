# MSIXPhish

 - https://www.virustotal.com/gui/file/11b71429869f29122236a44a292fde3f0269cde8eb76a52c89139f79f4b97e63
     - 23 / 57
     - trojan.python/batloader
     - First Submission: 2023-12-12 18:08:13 UTC
     - Activity Summary
         - MITRE ATT&CK Tactics and Techniques
             - Collection TA0009
                 - Input Capture T1056
     - Community
         - https://www.microsoft.com/en-us/security/blog/2023/12/28/financially-motivated-threat-actors-misusing-app-installer/
             - ms-appinstaller URI scheme
         - https://www.virustotal.com/gui/search/96b2144f6/comments
             - https://scheta.site/api.store/ZoomInstaller.msix
     - File system actions
         - Files written
             - C:\Users\user\AppData\Local\Temp\tgvf5xso.mgu\Install.exe
                 - https://www.virustotal.com/gui/file/48aa2393ef590bab4ff2fd1e7d95af36e5b6911348d7674347626c9aaafa255e
                     - Execution Parents (4)
                         - ZoomInstaller.msix (20 / 59)

1. To effectively mitigate the threat, it's important to determine the origin or category of this malware. Can you identify which malware family this sample is associated with to better understand its typical behaviors and associated risks ? Batloader
2. It's important to identify the malware's first public appearance to effectively track its history and spread. Can you provide the initial submission date and time of this malware on VirusTotal ? 12-12-2023 18:08:13
3. Recognizing a specific MITRE technique employed by the malware helps develop targeted defense strategies. What's the MITRE ID of the technique used by the malware for data collection ? T1056
4. Knowing the names of executable files dropped by the malware aids in detecting and isolating infected machines.What is the name of the executable file (.exe) dropped by the malware. Install.exe
5. Continuing on the previous question. Can you identify the name of the second execution parent observed in the wild for the executable discovered in the previous question ? ZoomInstaller.msix
6. Identifying the domains used in attacks can help block future malicious communication and understand attacker infrastructure. What domain is used by the threat actor to host the illegitimate application installer ? scheta.site
7. We need to identify the access vector abused by the malware to mitigate it. What protocol handler is exploited by the malware ? ms-appinstaller
8. Uncovering the threat actor associated with this malware is key to understanding their tactics, techniques, and procedures (TTPs) and bolstering defenses against future attacks. Can you provide the name of the threat actor ? Storm-0569