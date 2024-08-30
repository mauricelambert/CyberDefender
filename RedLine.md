# RedLine

```
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.info
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
Variable        Value

Kernel Base     0xf8076221a000
DTB     0x1ad000
Symbols file:///home/kali/.local/lib/python3.11/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/68A17FAF3012B7846079AEECDBE0A583-1.json.xz
Is64Bit True
IsPAE   False
layer_name      0 WindowsIntel32e
memory_layer    1 FileLayer
KdVersionBlock  0xf80762e29398
Major/Minor     15.19041
MachineType     34404
KeNumberProcessors      4
SystemTime      2023-05-21 23:02:39
NtSystemRoot    C:\Windows
NtProductType   NtProductWinNt
NtMajorVersion  10
NtMinorVersion  0
PE MajorOperatingSystemVersion  10
PE MinorOperatingSystemVersion  0
PE Machine      34404
PE TimeDateStamp        Wed Jun 28 04:14:26 1995
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.pstree
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime

4       0       System  0xad8185883180  157     -       N/A     False   2023-05-21 22:27:10.000000      N/A
* 1280  4       MemCompression  0xad8187835080  62      -       N/A     False   2023-05-21 22:27:49.000000      N/A
* 108   4       Registry        0xad81858f2080  4       -       N/A     False   2023-05-21 22:26:54.000000      N/A
* 332   4       smss.exe        0xad81860dc040  2       -       N/A     False   2023-05-21 22:27:10.000000      N/A
452     444     csrss.exe       0xad81861cd080  12      -       0       False   2023-05-21 22:27:22.000000      N/A
528     520     csrss.exe       0xad8186f1b140  14      -       1       False   2023-05-21 22:27:25.000000      N/A
552     444     wininit.exe     0xad8186f2b080  1       -       0       False   2023-05-21 22:27:25.000000      N/A
* 696   552     lsass.exe       0xad8186fc6080  10      -       0       False   2023-05-21 22:27:29.000000      N/A
* 676   552     services.exe    0xad8186f4d080  7       -       0       False   2023-05-21 22:27:29.000000      N/A
** 4228 676     SearchIndexer.  0xad818ce06240  15      -       0       False   2023-05-21 22:31:27.000000      N/A
** 8708 676     svchost.exe     0xad818d431080  5       -       0       False   2023-05-21 22:57:33.000000      N/A
** 5136 676     SecurityHealth  0xad818d374280  7       -       0       False   2023-05-21 22:32:01.000000      N/A
** 2200 676     VGAuthService.  0xad81896b3300  2       -       0       False   2023-05-21 22:28:19.000000      N/A
** 3608 676     svchost.exe     0xad818d07a080  3       -       0       False   2023-05-21 22:41:28.000000      N/A
** 2076 676     svchost.exe     0xad8187b94080  10      -       0       False   2023-05-21 22:28:19.000000      N/A
** 1448 676     svchost.exe     0xad818796c2c0  30      -       0       False   2023-05-21 22:27:52.000000      N/A
** 1064 676     svchost.exe     0xad8189d7c2c0  15      -       1       False   2023-05-21 22:30:09.000000      N/A
** 6696 676     svchost.exe     0xad818c532080  8       -       0       False   2023-05-21 22:34:07.000000      N/A
** 1196 676     svchost.exe     0xad81877972c0  34      -       0       False   2023-05-21 22:27:46.000000      N/A
** 1840 676     spoolsv.exe     0xad8187acb200  10      -       0       False   2023-05-21 22:28:03.000000      N/A
** 952  676     svchost.exe     0xad81876802c0  12      -       0       False   2023-05-21 22:27:36.000000      N/A
** 824  676     svchost.exe     0xad818761d240  22      -       0       False   2023-05-21 22:27:32.000000      N/A
*** 7312        824     ApplicationFra  0xad818e84f300  10      -       1       False   2023-05-21 22:35:44.000000      N/A
*** 4116        824     RuntimeBroker.  0xad818cd93300  3       -       1       False   2023-05-21 22:31:24.000000      N/A
*** 5656        824     RuntimeBroker.  0xad81876e8080  0       -       1       False   2023-05-21 21:58:19.000000      2023-05-21 22:02:01.000000 
*** 2332        824     TiWorker.exe    0xad818e780080  4       -       0       False   2023-05-21 22:58:13.000000      N/A
*** 7336        824     RuntimeBroker.  0xad818e8bb080  2       -       1       False   2023-05-21 22:11:39.000000      N/A
*** 5808        824     HxTsr.exe       0xad818de5d080  0       -       1       False   2023-05-21 21:59:58.000000      2023-05-21 22:07:45.000000 
*** 7160        824     SearchApp.exe   0xad818ccc4080  57      -       1       False   2023-05-21 22:39:13.000000      N/A
*** 6076        824     ShellExperienc  0xad818eb18080  14      -       1       False   2023-05-21 22:11:36.000000      N/A
*** 5704        824     RuntimeBroker.  0xad8185962080  5       -       1       False   2023-05-21 22:32:44.000000      N/A
*** 8264        824     RuntimeBroker.  0xad818eec8080  4       -       1       False   2023-05-21 22:40:33.000000      N/A
*** 3160        824     StartMenuExper  0xad818cad3240  14      -       1       False   2023-05-21 22:31:21.000000      N/A
*** 4448        824     RuntimeBroker.  0xad818c09a080  9       -       1       False   2023-05-21 22:31:33.000000      N/A
*** 1764        824     dllhost.exe     0xad818d176080  7       -       1       False   2023-05-21 22:32:48.000000      N/A
*** 3944        824     WmiPrvSE.exe    0xad818c054080  13      -       0       False   2023-05-21 22:30:44.000000      N/A
*** 6644        824     SkypeApp.exe    0xad818d3ac080  49      -       1       False   2023-05-21 22:41:52.000000      N/A
*** 372 824     SkypeBackgroun  0xad8186f49080  3       -       1       False   2023-05-21 22:10:00.000000      N/A
*** 7540        824     smartscreen.ex  0xad818e893080  14      -       1       False   2023-05-21 23:02:26.000000      N/A
*** 8952        824     TextInputHost.  0xad818e6db080  10      -       1       False   2023-05-21 21:59:11.000000      N/A
*** 1916        824     SearchApp.exe   0xad818d099080  24      -       1       False   2023-05-21 22:33:05.000000      N/A
** 6200 676     SgrmBroker.exe  0xad818d09f080  7       -       0       False   2023-05-21 22:33:42.000000      N/A
** 3004 676     svchost.exe     0xad818c4212c0  7       -       0       False   2023-05-21 22:30:55.000000      N/A
** 448  676     svchost.exe     0xad8187721240  54      -       0       False   2023-05-21 22:27:41.000000      N/A
*** 1600        448     taskhostw.exe   0xad8189d07300  10      -       1       False   2023-05-21 22:30:09.000000      N/A
*** 6048        448     taskhostw.exe   0xad818dc5d080  5       -       1       False   2023-05-21 22:40:20.000000      N/A
*** 3876        448     taskhostw.exe   0xad8189b30080  8       -       1       False   2023-05-21 22:08:02.000000      N/A
*** 5480        448     oneetx.exe      0xad818d3d6080  6       -       1       True    2023-05-21 23:03:00.000000      N/A
*** 1392        448     sihost.exe      0xad8189e94280  11      -       1       False   2023-05-21 22:30:08.000000      N/A
** 832  676     msdtc.exe       0xad8185861280  9       -       0       False   2023-05-21 22:29:25.000000      N/A
** 6596 676     TrustedInstall  0xad818dc88080  4       -       0       False   2023-05-21 22:58:13.000000      N/A
** 5964 676     svchost.exe     0xad818ef86080  5       -       0       False   2023-05-21 22:27:56.000000      N/A
** 1232 676     svchost.exe     0xad8186f4a2c0  7       -       0       False   2023-05-21 22:29:39.000000      N/A
** 3028 676     dllhost.exe     0xad8185907080  12      -       0       False   2023-05-21 22:29:20.000000      N/A
** 1496 676     svchost.exe     0xad81879752c0  12      -       0       False   2023-05-21 22:27:52.000000      N/A
*** 6324        1496    audiodg.exe     0xad818df2e080  4       -       0       False   2023-05-21 22:42:56.000000      N/A
** 1116 676     svchost.exe     0xad818c426080  6       -       1       False   2023-05-21 22:31:00.000000      N/A
** 7772 676     svchost.exe     0xad818e88e140  3       -       0       False   2023-05-21 22:36:03.000000      N/A
** 1376 676     svchost.exe     0xad81878020c0  15      -       0       False   2023-05-21 22:27:49.000000      N/A
** 2144 676     vmtoolsd.exe    0xad81896ab080  11      -       0       False   2023-05-21 22:28:19.000000      N/A
** 1120 676     MsMpEng.exe     0xad818945c080  12      -       0       False   2023-05-21 22:10:01.000000      N/A
** 1892 676     svchost.exe     0xad8187b34080  14      -       0       False   2023-05-21 22:28:05.000000      N/A
** 5476 676     svchost.exe     0xad818e752080  9       -       0       False   2023-05-21 22:58:08.000000      N/A
** 2024 676     svchost.exe     0xad8187b65240  7       -       0       False   2023-05-21 22:28:11.000000      N/A
** 2152 676     vm3dservice.ex  0xad81896ae240  2       -       0       False   2023-05-21 22:28:19.000000      N/A
*** 2404        2152    vm3dservice.ex  0xad8186619200  2       -       1       False   2023-05-21 22:28:32.000000      N/A
** 1644 676     svchost.exe     0xad8187a112c0  6       -       0       False   2023-05-21 22:27:58.000000      N/A
** 752  676     svchost.exe     0xad8187758280  21      -       0       False   2023-05-21 22:27:43.000000      N/A
*** 3204        752     ctfmon.exe      0xad8189c8b280  12      -       1       False   2023-05-21 22:30:11.000000      N/A
** 1012 676     svchost.exe     0xad818774c080  19      -       0       False   2023-05-21 22:27:43.000000      N/A
** 1652 676     svchost.exe     0xad8187a2d2c0  10      -       0       False   2023-05-21 22:27:58.000000      N/A
** 4340 676     VSSVC.exe       0xad818e888080  3       -       0       False   2023-05-21 23:01:06.000000      N/A
** 2044 676     svchost.exe     0xad8189b27080  28      -       0       False   2023-05-21 22:49:29.000000      N/A
* 852   552     fontdrvhost.ex  0xad818761b0c0  5       -       0       False   2023-05-21 22:27:33.000000      N/A
588     520     winlogon.exe    0xad8186f450c0  5       -       1       False   2023-05-21 22:27:25.000000      N/A
* 1016  588     dwm.exe 0xad81876e4340  15      -       1       False   2023-05-21 22:27:38.000000      N/A
* 3556  588     userinit.exe    0xad818c02f340  0       -       1       False   2023-05-21 22:30:28.000000      2023-05-21 22:30:43.000000 
** 3580 3556    explorer.exe    0xad818c047340  76      -       1       False   2023-05-21 22:30:28.000000      N/A
*** 6724        3580    Outline.exe     0xad818e578080  0       -       1       True    2023-05-21 22:36:09.000000      2023-05-21 23:01:24.000000 
**** 4224       6724    Outline.exe     0xad818e88b080  0       -       1       True    2023-05-21 22:36:23.000000      2023-05-21 23:01:24.000000 
**** 4628       6724    tun2socks.exe   0xad818de82340  0       -       1       True    2023-05-21 22:40:10.000000      2023-05-21 23:01:24.000000 
*** 5636        3580    notepad.exe     0xad818db45080  1       -       1       False   2023-05-21 22:46:50.000000      N/A
*** 464 3580    SecurityHealth  0xad818979d080  3       -       1       False   2023-05-21 22:31:59.000000      N/A
*** 5328        3580    msedge.exe      0xad818d0980c0  54      -       1       False   2023-05-21 22:32:02.000000      N/A
**** 4544       5328    msedge.exe      0xad818d75b080  14      -       1       False   2023-05-21 22:32:39.000000      N/A
**** 8896       5328    msedge.exe      0xad8187a39080  18      -       1       False   2023-05-21 22:28:21.000000      N/A
**** 5156       5328    msedge.exe      0xad818c553080  14      -       1       False   2023-05-21 22:28:22.000000      N/A
**** 7964       5328    msedge.exe      0xad818dee5080  19      -       1       False   2023-05-21 22:22:09.000000      N/A
**** 4396       5328    msedge.exe      0xad818d515080  7       -       1       False   2023-05-21 22:32:19.000000      N/A
**** 6544       5328    msedge.exe      0xad818c0ea080  18      -       1       False   2023-05-21 22:22:35.000000      N/A
**** 2388       5328    msedge.exe      0xad818e54c340  18      -       1       False   2023-05-21 22:05:35.000000      N/A
**** 6292       5328    msedge.exe      0xad818d7a1080  20      -       1       False   2023-05-21 22:06:15.000000      N/A
**** 1144       5328    msedge.exe      0xad818d75f080  18      -       1       False   2023-05-21 22:32:38.000000      N/A
**** 5340       5328    msedge.exe      0xad818d7b3080  10      -       1       False   2023-05-21 22:32:39.000000      N/A
*** 3252        3580    vmtoolsd.exe    0xad8189796300  8       -       1       False   2023-05-21 22:31:59.000000      N/A
*** 2228        3580    FTK Imager.exe  0xad818d143080  10      -       1       False   2023-05-21 22:43:56.000000      N/A
*** 8920        3580    FTK Imager.exe  0xad818ef81080  20      -       1       False   2023-05-21 23:02:28.000000      N/A
* 860   588     fontdrvhost.ex  0xad818761f140  5       -       1       False   2023-05-21 22:27:33.000000      N/A
5896    8844    oneetx.exe      0xad8189b41080  5       -       1       True    2023-05-21 22:30:56.000000      N/A
* 7732  5896    rundll32.exe    0xad818d1912c0  1       -       1       True    2023-05-21 22:31:53.000000      N/A
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.pslist
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4       0       System  0xad8185883180  157     -       N/A     False   2023-05-21 22:27:10.000000      N/A     Disabled
108     4       Registry        0xad81858f2080  4       -       N/A     False   2023-05-21 22:26:54.000000      N/A     Disabled
332     4       smss.exe        0xad81860dc040  2       -       N/A     False   2023-05-21 22:27:10.000000      N/A     Disabled
452     444     csrss.exe       0xad81861cd080  12      -       0       False   2023-05-21 22:27:22.000000      N/A     Disabled
528     520     csrss.exe       0xad8186f1b140  14      -       1       False   2023-05-21 22:27:25.000000      N/A     Disabled
552     444     wininit.exe     0xad8186f2b080  1       -       0       False   2023-05-21 22:27:25.000000      N/A     Disabled
588     520     winlogon.exe    0xad8186f450c0  5       -       1       False   2023-05-21 22:27:25.000000      N/A     Disabled
676     552     services.exe    0xad8186f4d080  7       -       0       False   2023-05-21 22:27:29.000000      N/A     Disabled
696     552     lsass.exe       0xad8186fc6080  10      -       0       False   2023-05-21 22:27:29.000000      N/A     Disabled
824     676     svchost.exe     0xad818761d240  22      -       0       False   2023-05-21 22:27:32.000000      N/A     Disabled
852     552     fontdrvhost.ex  0xad818761b0c0  5       -       0       False   2023-05-21 22:27:33.000000      N/A     Disabled
860     588     fontdrvhost.ex  0xad818761f140  5       -       1       False   2023-05-21 22:27:33.000000      N/A     Disabled
952     676     svchost.exe     0xad81876802c0  12      -       0       False   2023-05-21 22:27:36.000000      N/A     Disabled
1016    588     dwm.exe 0xad81876e4340  15      -       1       False   2023-05-21 22:27:38.000000      N/A     Disabled
448     676     svchost.exe     0xad8187721240  54      -       0       False   2023-05-21 22:27:41.000000      N/A     Disabled
752     676     svchost.exe     0xad8187758280  21      -       0       False   2023-05-21 22:27:43.000000      N/A     Disabled
1012    676     svchost.exe     0xad818774c080  19      -       0       False   2023-05-21 22:27:43.000000      N/A     Disabled
1196    676     svchost.exe     0xad81877972c0  34      -       0       False   2023-05-21 22:27:46.000000      N/A     Disabled
1280    4       MemCompression  0xad8187835080  62      -       N/A     False   2023-05-21 22:27:49.000000      N/A     Disabled
1376    676     svchost.exe     0xad81878020c0  15      -       0       False   2023-05-21 22:27:49.000000      N/A     Disabled
1448    676     svchost.exe     0xad818796c2c0  30      -       0       False   2023-05-21 22:27:52.000000      N/A     Disabled
1496    676     svchost.exe     0xad81879752c0  12      -       0       False   2023-05-21 22:27:52.000000      N/A     Disabled
1644    676     svchost.exe     0xad8187a112c0  6       -       0       False   2023-05-21 22:27:58.000000      N/A     Disabled
1652    676     svchost.exe     0xad8187a2d2c0  10      -       0       False   2023-05-21 22:27:58.000000      N/A     Disabled
1840    676     spoolsv.exe     0xad8187acb200  10      -       0       False   2023-05-21 22:28:03.000000      N/A     Disabled
1892    676     svchost.exe     0xad8187b34080  14      -       0       False   2023-05-21 22:28:05.000000      N/A     Disabled
2024    676     svchost.exe     0xad8187b65240  7       -       0       False   2023-05-21 22:28:11.000000      N/A     Disabled
2076    676     svchost.exe     0xad8187b94080  10      -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2144    676     vmtoolsd.exe    0xad81896ab080  11      -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2152    676     vm3dservice.ex  0xad81896ae240  2       -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2200    676     VGAuthService.  0xad81896b3300  2       -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2404    2152    vm3dservice.ex  0xad8186619200  2       -       1       False   2023-05-21 22:28:32.000000      N/A     Disabled
3028    676     dllhost.exe     0xad8185907080  12      -       0       False   2023-05-21 22:29:20.000000      N/A     Disabled
832     676     msdtc.exe       0xad8185861280  9       -       0       False   2023-05-21 22:29:25.000000      N/A     Disabled
1232    676     svchost.exe     0xad8186f4a2c0  7       -       0       False   2023-05-21 22:29:39.000000      N/A     Disabled
1392    448     sihost.exe      0xad8189e94280  11      -       1       False   2023-05-21 22:30:08.000000      N/A     Disabled
1064    676     svchost.exe     0xad8189d7c2c0  15      -       1       False   2023-05-21 22:30:09.000000      N/A     Disabled
1600    448     taskhostw.exe   0xad8189d07300  10      -       1       False   2023-05-21 22:30:09.000000      N/A     Disabled
3204    752     ctfmon.exe      0xad8189c8b280  12      -       1       False   2023-05-21 22:30:11.000000      N/A     Disabled
3556    588     userinit.exe    0xad818c02f340  0       -       1       False   2023-05-21 22:30:28.000000      2023-05-21 22:30:43.000000      Disabled
3580    3556    explorer.exe    0xad818c047340  76      -       1       False   2023-05-21 22:30:28.000000      N/A     Disabled
3944    824     WmiPrvSE.exe    0xad818c054080  13      -       0       False   2023-05-21 22:30:44.000000      N/A     Disabled
3004    676     svchost.exe     0xad818c4212c0  7       -       0       False   2023-05-21 22:30:55.000000      N/A     Disabled
1116    676     svchost.exe     0xad818c426080  6       -       1       False   2023-05-21 22:31:00.000000      N/A     Disabled
3160    824     StartMenuExper  0xad818cad3240  14      -       1       False   2023-05-21 22:31:21.000000      N/A     Disabled
4116    824     RuntimeBroker.  0xad818cd93300  3       -       1       False   2023-05-21 22:31:24.000000      N/A     Disabled
4228    676     SearchIndexer.  0xad818ce06240  15      -       0       False   2023-05-21 22:31:27.000000      N/A     Disabled
4448    824     RuntimeBroker.  0xad818c09a080  9       -       1       False   2023-05-21 22:31:33.000000      N/A     Disabled
464     3580    SecurityHealth  0xad818979d080  3       -       1       False   2023-05-21 22:31:59.000000      N/A     Disabled
3252    3580    vmtoolsd.exe    0xad8189796300  8       -       1       False   2023-05-21 22:31:59.000000      N/A     Disabled
5136    676     SecurityHealth  0xad818d374280  7       -       0       False   2023-05-21 22:32:01.000000      N/A     Disabled
5328    3580    msedge.exe      0xad818d0980c0  54      -       1       False   2023-05-21 22:32:02.000000      N/A     Disabled
4396    5328    msedge.exe      0xad818d515080  7       -       1       False   2023-05-21 22:32:19.000000      N/A     Disabled
1144    5328    msedge.exe      0xad818d75f080  18      -       1       False   2023-05-21 22:32:38.000000      N/A     Disabled
4544    5328    msedge.exe      0xad818d75b080  14      -       1       False   2023-05-21 22:32:39.000000      N/A     Disabled
5340    5328    msedge.exe      0xad818d7b3080  10      -       1       False   2023-05-21 22:32:39.000000      N/A     Disabled
5704    824     RuntimeBroker.  0xad8185962080  5       -       1       False   2023-05-21 22:32:44.000000      N/A     Disabled
1764    824     dllhost.exe     0xad818d176080  7       -       1       False   2023-05-21 22:32:48.000000      N/A     Disabled
1916    824     SearchApp.exe   0xad818d099080  24      -       1       False   2023-05-21 22:33:05.000000      N/A     Disabled
6200    676     SgrmBroker.exe  0xad818d09f080  7       -       0       False   2023-05-21 22:33:42.000000      N/A     Disabled
6696    676     svchost.exe     0xad818c532080  8       -       0       False   2023-05-21 22:34:07.000000      N/A     Disabled
7312    824     ApplicationFra  0xad818e84f300  10      -       1       False   2023-05-21 22:35:44.000000      N/A     Disabled
7772    676     svchost.exe     0xad818e88e140  3       -       0       False   2023-05-21 22:36:03.000000      N/A     Disabled
6724    3580    Outline.exe     0xad818e578080  0       -       1       True    2023-05-21 22:36:09.000000      2023-05-21 23:01:24.000000      Disabled
4224    6724    Outline.exe     0xad818e88b080  0       -       1       True    2023-05-21 22:36:23.000000      2023-05-21 23:01:24.000000      Disabled
7160    824     SearchApp.exe   0xad818ccc4080  57      -       1       False   2023-05-21 22:39:13.000000      N/A     Disabled
4628    6724    tun2socks.exe   0xad818de82340  0       -       1       True    2023-05-21 22:40:10.000000      2023-05-21 23:01:24.000000      Disabled
6048    448     taskhostw.exe   0xad818dc5d080  5       -       1       False   2023-05-21 22:40:20.000000      N/A     Disabled
8264    824     RuntimeBroker.  0xad818eec8080  4       -       1       False   2023-05-21 22:40:33.000000      N/A     Disabled
3608    676     svchost.exe     0xad818d07a080  3       -       0       False   2023-05-21 22:41:28.000000      N/A     Disabled
6644    824     SkypeApp.exe    0xad818d3ac080  49      -       1       False   2023-05-21 22:41:52.000000      N/A     Disabled
5656    824     RuntimeBroker.  0xad81876e8080  0       -       1       False   2023-05-21 21:58:19.000000      2023-05-21 22:02:01.000000      Disabled
8952    824     TextInputHost.  0xad818e6db080  10      -       1       False   2023-05-21 21:59:11.000000      N/A     Disabled
5808    824     HxTsr.exe       0xad818de5d080  0       -       1       False   2023-05-21 21:59:58.000000      2023-05-21 22:07:45.000000      Disabled
2388    5328    msedge.exe      0xad818e54c340  18      -       1       False   2023-05-21 22:05:35.000000      N/A     Disabled
6292    5328    msedge.exe      0xad818d7a1080  20      -       1       False   2023-05-21 22:06:15.000000      N/A     Disabled
3876    448     taskhostw.exe   0xad8189b30080  8       -       1       False   2023-05-21 22:08:02.000000      N/A     Disabled
372     824     SkypeBackgroun  0xad8186f49080  3       -       1       False   2023-05-21 22:10:00.000000      N/A     Disabled
1120    676     MsMpEng.exe     0xad818945c080  12      -       0       False   2023-05-21 22:10:01.000000      N/A     Disabled
6076    824     ShellExperienc  0xad818eb18080  14      -       1       False   2023-05-21 22:11:36.000000      N/A     Disabled
7336    824     RuntimeBroker.  0xad818e8bb080  2       -       1       False   2023-05-21 22:11:39.000000      N/A     Disabled
7964    5328    msedge.exe      0xad818dee5080  19      -       1       False   2023-05-21 22:22:09.000000      N/A     Disabled
6544    5328    msedge.exe      0xad818c0ea080  18      -       1       False   2023-05-21 22:22:35.000000      N/A     Disabled
5964    676     svchost.exe     0xad818ef86080  5       -       0       False   2023-05-21 22:27:56.000000      N/A     Disabled
8896    5328    msedge.exe      0xad8187a39080  18      -       1       False   2023-05-21 22:28:21.000000      N/A     Disabled
5156    5328    msedge.exe      0xad818c553080  14      -       1       False   2023-05-21 22:28:22.000000      N/A     Disabled
5896    8844    oneetx.exe      0xad8189b41080  5       -       1       True    2023-05-21 22:30:56.000000      N/A     Disabled
7732    5896    rundll32.exe    0xad818d1912c0  1       -       1       True    2023-05-21 22:31:53.000000      N/A     Disabled
6324    1496    audiodg.exe     0xad818df2e080  4       -       0       False   2023-05-21 22:42:56.000000      N/A     Disabled
2228    3580    FTK Imager.exe  0xad818d143080  10      -       1       False   2023-05-21 22:43:56.000000      N/A     Disabled
5636    3580    notepad.exe     0xad818db45080  1       -       1       False   2023-05-21 22:46:50.000000      N/A     Disabled
2044    676     svchost.exe     0xad8189b27080  28      -       0       False   2023-05-21 22:49:29.000000      N/A     Disabled
8708    676     svchost.exe     0xad818d431080  5       -       0       False   2023-05-21 22:57:33.000000      N/A     Disabled
5476    676     svchost.exe     0xad818e752080  9       -       0       False   2023-05-21 22:58:08.000000      N/A     Disabled
6596    676     TrustedInstall  0xad818dc88080  4       -       0       False   2023-05-21 22:58:13.000000      N/A     Disabled
2332    824     TiWorker.exe    0xad818e780080  4       -       0       False   2023-05-21 22:58:13.000000      N/A     Disabled
4340    676     VSSVC.exe       0xad818e888080  3       -       0       False   2023-05-21 23:01:06.000000      N/A     Disabled
7540    824     smartscreen.ex  0xad818e893080  14      -       1       False   2023-05-21 23:02:26.000000      N/A     Disabled
8920    3580    FTK Imager.exe  0xad818ef81080  20      -       1       False   2023-05-21 23:02:28.000000      N/A     Disabled
5480    448     oneetx.exe      0xad818d3d6080  6       -       1       True    2023-05-21 23:03:00.000000      N/A     Disabled
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.psscan
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

832     676     msdtc.exe       0xad8185861280  9       -       0       False   2023-05-21 22:29:25.000000      N/A     Disabled
4       0       System  0xad8185883180  157     -       N/A     False   2023-05-21 22:27:10.000000      N/A     Disabled
108     4       Registry        0xad81858f2080  4       -       N/A     False   2023-05-21 22:26:54.000000      N/A     Disabled
3028    676     dllhost.exe     0xad8185907080  12      -       0       False   2023-05-21 22:29:20.000000      N/A     Disabled
5704    824     RuntimeBroker.  0xad8185962080  5       -       1       False   2023-05-21 22:32:44.000000      N/A     Disabled
332     4       smss.exe        0xad81860dc040  2       -       N/A     False   2023-05-21 22:27:10.000000      N/A     Disabled
452     444     csrss.exe       0xad81861cd080  12      -       0       False   2023-05-21 22:27:22.000000      N/A     Disabled
2404    2152    vm3dservice.ex  0xad8186619200  2       -       1       False   2023-05-21 22:28:32.000000      N/A     Disabled
528     520     csrss.exe       0xad8186f1b140  14      -       1       False   2023-05-21 22:27:25.000000      N/A     Disabled
552     444     wininit.exe     0xad8186f2b080  1       -       0       False   2023-05-21 22:27:25.000000      N/A     Disabled
588     520     winlogon.exe    0xad8186f450c0  5       -       1       False   2023-05-21 22:27:25.000000      N/A     Disabled
372     824     SkypeBackgroun  0xad8186f49080  3       -       1       False   2023-05-21 22:10:00.000000      N/A     Disabled
1232    676     svchost.exe     0xad8186f4a2c0  7       -       0       False   2023-05-21 22:29:39.000000      N/A     Disabled
676     552     services.exe    0xad8186f4d080  7       -       0       False   2023-05-21 22:27:29.000000      N/A     Disabled
696     552     lsass.exe       0xad8186fc6080  10      -       0       False   2023-05-21 22:27:29.000000      N/A     Disabled
852     552     fontdrvhost.ex  0xad818761b0c0  5       -       0       False   2023-05-21 22:27:33.000000      N/A     Disabled
824     676     svchost.exe     0xad818761d240  22      -       0       False   2023-05-21 22:27:32.000000      N/A     Disabled
860     588     fontdrvhost.ex  0xad818761f140  5       -       1       False   2023-05-21 22:27:33.000000      N/A     Disabled
952     676     svchost.exe     0xad81876802c0  12      -       0       False   2023-05-21 22:27:36.000000      N/A     Disabled
1016    588     dwm.exe 0xad81876e4340  15      -       1       False   2023-05-21 22:27:38.000000      N/A     Disabled
5656    824     RuntimeBroker.  0xad81876e8080  0       -       1       False   2023-05-21 21:58:19.000000      2023-05-21 22:02:01.000000      Disabled
448     676     svchost.exe     0xad8187721240  54      -       0       False   2023-05-21 22:27:41.000000      N/A     Disabled
1012    676     svchost.exe     0xad818774c080  19      -       0       False   2023-05-21 22:27:43.000000      N/A     Disabled
752     676     svchost.exe     0xad8187758280  21      -       0       False   2023-05-21 22:27:43.000000      N/A     Disabled
1196    676     svchost.exe     0xad81877972c0  34      -       0       False   2023-05-21 22:27:46.000000      N/A     Disabled
1376    676     svchost.exe     0xad81878020c0  15      -       0       False   2023-05-21 22:27:49.000000      N/A     Disabled
1280    4       MemCompression  0xad8187835080  62      -       N/A     False   2023-05-21 22:27:49.000000      N/A     Disabled
1448    676     svchost.exe     0xad818796c2c0  30      -       0       False   2023-05-21 22:27:52.000000      N/A     Disabled
1496    676     svchost.exe     0xad81879752c0  12      -       0       False   2023-05-21 22:27:52.000000      N/A     Disabled
1644    676     svchost.exe     0xad8187a112c0  6       -       0       False   2023-05-21 22:27:58.000000      N/A     Disabled
1652    676     svchost.exe     0xad8187a2d2c0  10      -       0       False   2023-05-21 22:27:58.000000      N/A     Disabled
8896    5328    msedge.exe      0xad8187a39080  18      -       1       False   2023-05-21 22:28:21.000000      N/A     Disabled
1840    676     spoolsv.exe     0xad8187acb200  10      -       0       False   2023-05-21 22:28:03.000000      N/A     Disabled
1892    676     svchost.exe     0xad8187b34080  14      -       0       False   2023-05-21 22:28:05.000000      N/A     Disabled
2024    676     svchost.exe     0xad8187b65240  7       -       0       False   2023-05-21 22:28:11.000000      N/A     Disabled
2076    676     svchost.exe     0xad8187b94080  10      -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
1120    676     MsMpEng.exe     0xad818945c080  12      -       0       False   2023-05-21 22:10:01.000000      N/A     Disabled
2144    676     vmtoolsd.exe    0xad81896ab080  11      -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2152    676     vm3dservice.ex  0xad81896ae240  2       -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
2200    676     VGAuthService.  0xad81896b3300  2       -       0       False   2023-05-21 22:28:19.000000      N/A     Disabled
3252    3580    vmtoolsd.exe    0xad8189796300  8       -       1       False   2023-05-21 22:31:59.000000      N/A     Disabled
464     3580    SecurityHealth  0xad818979d080  3       -       1       False   2023-05-21 22:31:59.000000      N/A     Disabled
2044    676     svchost.exe     0xad8189b27080  28      -       0       False   2023-05-21 22:49:29.000000      N/A     Disabled
3876    448     taskhostw.exe   0xad8189b30080  8       -       1       False   2023-05-21 22:08:02.000000      N/A     Disabled
5896    8844    oneetx.exe      0xad8189b41080  5       -       1       True    2023-05-21 22:30:56.000000      N/A     Disabled
3204    752     ctfmon.exe      0xad8189c8b280  12      -       1       False   2023-05-21 22:30:11.000000      N/A     Disabled
1600    448     taskhostw.exe   0xad8189d07300  10      -       1       False   2023-05-21 22:30:09.000000      N/A     Disabled
1064    676     svchost.exe     0xad8189d7c2c0  15      -       1       False   2023-05-21 22:30:09.000000      N/A     Disabled
1392    448     sihost.exe      0xad8189e94280  11      -       1       False   2023-05-21 22:30:08.000000      N/A     Disabled
3556    588     userinit.exe    0xad818c02f340  0       -       1       False   2023-05-21 22:30:28.000000      2023-05-21 22:30:43.000000      Disabled
3580    3556    explorer.exe    0xad818c047340  76      -       1       False   2023-05-21 22:30:28.000000      N/A     Disabled
3944    824     WmiPrvSE.exe    0xad818c054080  13      -       0       False   2023-05-21 22:30:44.000000      N/A     Disabled
4448    824     RuntimeBroker.  0xad818c09a080  9       -       1       False   2023-05-21 22:31:33.000000      N/A     Disabled
6544    5328    msedge.exe      0xad818c0ea080  18      -       1       False   2023-05-21 22:22:35.000000      N/A     Disabled
3004    676     svchost.exe     0xad818c4212c0  7       -       0       False   2023-05-21 22:30:55.000000      N/A     Disabled
1116    676     svchost.exe     0xad818c426080  6       -       1       False   2023-05-21 22:31:00.000000      N/A     Disabled
6696    676     svchost.exe     0xad818c532080  8       -       0       False   2023-05-21 22:34:07.000000      N/A     Disabled
5156    5328    msedge.exe      0xad818c553080  14      -       1       False   2023-05-21 22:28:22.000000      N/A     Disabled
3160    824     StartMenuExper  0xad818cad3240  14      -       1       False   2023-05-21 22:31:21.000000      N/A     Disabled
7160    824     SearchApp.exe   0xad818ccc4080  57      -       1       False   2023-05-21 22:39:13.000000      N/A     Disabled
4116    824     RuntimeBroker.  0xad818cd93300  3       -       1       False   2023-05-21 22:31:24.000000      N/A     Disabled
4228    676     SearchIndexer.  0xad818ce06240  15      -       0       False   2023-05-21 22:31:27.000000      N/A     Disabled
3608    676     svchost.exe     0xad818d07a080  3       -       0       False   2023-05-21 22:41:28.000000      N/A     Disabled
5328    3580    msedge.exe      0xad818d0980c0  54      -       1       False   2023-05-21 22:32:02.000000      N/A     Disabled
1916    824     SearchApp.exe   0xad818d099080  24      -       1       False   2023-05-21 22:33:05.000000      N/A     Disabled
6200    676     SgrmBroker.exe  0xad818d09f080  7       -       0       False   2023-05-21 22:33:42.000000      N/A     Disabled
2228    3580    FTK Imager.exe  0xad818d143080  10      -       1       False   2023-05-21 22:43:56.000000      N/A     Disabled
1764    824     dllhost.exe     0xad818d176080  7       -       1       False   2023-05-21 22:32:48.000000      N/A     Disabled
7732    5896    rundll32.exe    0xad818d1912c0  1       -       1       True    2023-05-21 22:31:53.000000      N/A     Disabled
5136    676     SecurityHealth  0xad818d374280  7       -       0       False   2023-05-21 22:32:01.000000      N/A     Disabled
6644    824     SkypeApp.exe    0xad818d3ac080  49      -       1       False   2023-05-21 22:41:52.000000      N/A     Disabled
5480    448     oneetx.exe      0xad818d3d6080  6       -       1       True    2023-05-21 23:03:00.000000      N/A     Disabled
8708    676     svchost.exe     0xad818d431080  5       -       0       False   2023-05-21 22:57:33.000000      N/A     Disabled
4396    5328    msedge.exe      0xad818d515080  7       -       1       False   2023-05-21 22:32:19.000000      N/A     Disabled
4544    5328    msedge.exe      0xad818d75b080  14      -       1       False   2023-05-21 22:32:39.000000      N/A     Disabled
1144    5328    msedge.exe      0xad818d75f080  18      -       1       False   2023-05-21 22:32:38.000000      N/A     Disabled
6292    5328    msedge.exe      0xad818d7a1080  20      -       1       False   2023-05-21 22:06:15.000000      N/A     Disabled
5340    5328    msedge.exe      0xad818d7b3080  10      -       1       False   2023-05-21 22:32:39.000000      N/A     Disabled
5636    3580    notepad.exe     0xad818db45080  1       -       1       False   2023-05-21 22:46:50.000000      N/A     Disabled
6048    448     taskhostw.exe   0xad818dc5d080  5       -       1       False   2023-05-21 22:40:20.000000      N/A     Disabled
6596    676     TrustedInstall  0xad818dc88080  4       -       0       False   2023-05-21 22:58:13.000000      N/A     Disabled
5808    824     HxTsr.exe       0xad818de5d080  0       -       1       False   2023-05-21 21:59:58.000000      2023-05-21 22:07:45.000000      Disabled
4628    6724    tun2socks.exe   0xad818de82340  0       -       1       True    2023-05-21 22:40:10.000000      2023-05-21 23:01:24.000000      Disabled
7964    5328    msedge.exe      0xad818dee5080  19      -       1       False   2023-05-21 22:22:09.000000      N/A     Disabled
6324    1496    audiodg.exe     0xad818df2e080  4       -       0       False   2023-05-21 22:42:56.000000      N/A     Disabled
2388    5328    msedge.exe      0xad818e54c340  18      -       1       False   2023-05-21 22:05:35.000000      N/A     Disabled
6724    3580    Outline.exe     0xad818e578080  0       -       1       True    2023-05-21 22:36:09.000000      2023-05-21 23:01:24.000000      Disabled
8952    824     TextInputHost.  0xad818e6db080  10      -       1       False   2023-05-21 21:59:11.000000      N/A     Disabled
5476    676     svchost.exe     0xad818e752080  9       -       0       False   2023-05-21 22:58:08.000000      N/A     Disabled
2332    824     TiWorker.exe    0xad818e780080  4       -       0       False   2023-05-21 22:58:13.000000      N/A     Disabled
7312    824     ApplicationFra  0xad818e84f300  10      -       1       False   2023-05-21 22:35:44.000000      N/A     Disabled
4340    676     VSSVC.exe       0xad818e888080  3       -       0       False   2023-05-21 23:01:06.000000      N/A     Disabled
4224    6724    Outline.exe     0xad818e88b080  0       -       1       True    2023-05-21 22:36:23.000000      2023-05-21 23:01:24.000000      Disabled
7772    676     svchost.exe     0xad818e88e140  3       -       0       False   2023-05-21 22:36:03.000000      N/A     Disabled
7540    824     smartscreen.ex  0xad818e893080  14      -       1       False   2023-05-21 23:02:26.000000      N/A     Disabled
7336    824     RuntimeBroker.  0xad818e8bb080  2       -       1       False   2023-05-21 22:11:39.000000      N/A     Disabled
6076    824     ShellExperienc  0xad818eb18080  14      -       1       False   2023-05-21 22:11:36.000000      N/A     Disabled
8264    824     RuntimeBroker.  0xad818eec8080  4       -       1       False   2023-05-21 22:40:33.000000      N/A     Disabled
8920    3580    FTK Imager.exe  0xad818ef81080  20      -       1       False   2023-05-21 23:02:28.000000      N/A     Disabled
5964    676     svchost.exe     0xad818ef86080  5       -       0       False   2023-05-21 22:27:56.000000      N/A     Disabled
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.netstat
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
Offset  Proto   LocalAddr       LocalPort       ForeignAddr     ForeignPort     State   PID     Owner   Created

0xad818dbc1a60  TCPv4   192.168.190.141 49713   104.119.188.96  443     CLOSE_WAIT      1916    SearchApp.exe   2023-05-21 22:33:11.000000 
0xad818d1bc010  TCPv4   10.0.85.2       55424   52.182.143.208  443     CLOSE_WAIT      6644    SkypeApp.exe    2023-05-21 22:57:59.000000 
0xad818c367b30  TCPv4   192.168.190.141 49710   204.79.197.203  443     CLOSE_WAIT      1916    SearchApp.exe   2023-05-21 22:33:09.000000 
0xad81861e3390  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad81861e3390  TCPv6   ::      135     ::      0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad81861e2730  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad818902a5d0  TCPv4   192.168.190.141 139     0.0.0.0 0       LISTENING       4       System  2023-05-21 22:27:56.000000 
0xad818662ecb0  TCPv4   0.0.0.0 445     0.0.0.0 0       LISTENING       4       System  2023-05-21 22:29:04.000000 
0xad818662ecb0  TCPv6   ::      445     ::      0       LISTENING       4       System  2023-05-21 22:29:04.000000 
0xad81861e2470  TCPv4   0.0.0.0 5040    0.0.0.0 0       LISTENING       1196    svchost.exe     2023-05-21 22:30:31.000000 
0xad818662f390  TCPv4   0.0.0.0 7680    0.0.0.0 0       LISTENING       5476    svchost.exe     2023-05-21 22:58:09.000000 
0xad818662f390  TCPv6   ::      7680    ::      0       LISTENING       5476    svchost.exe     2023-05-21 22:58:09.000000 
0xad81861e34f0  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e34f0  TCPv6   ::      49664   ::      0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e3230  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e2b50  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e2b50  TCPv6   ::      49665   ::      0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e2e10  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e37b0  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e37b0  TCPv6   ::      49666   ::      0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e3bd0  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e3910  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad81861e3910  TCPv6   ::      49667   ::      0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad81861e3e90  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad81861e2310  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad81861e2310  TCPv6   ::      49668   ::      0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad81861e3a70  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad8189a2a910  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a2a910  TCPv6   ::      49669   ::      0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a2a7b0  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a291b0  TCPv4   0.0.0.0 55972   0.0.0.0 0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8189a291b0  TCPv6   ::      55972   ::      0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8189a29470  TCPv4   0.0.0.0 55972   0.0.0.0 0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8187852250  UDPv4   192.168.190.141 137     *       0               4       System  2023-05-21 22:27:56.000000 
0xad81878518f0  UDPv4   192.168.190.141 138     *       0               4       System  2023-05-21 22:27:56.000000 
0xad818da1f010  UDPv4   0.0.0.0 500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1f010  UDPv6   ::      500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da19700  UDPv4   0.0.0.0 500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad8190e12b10  UDPv6   fe80::a406:8c42:43a9:413        1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e161c0  UDPv6   ::1     1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e16e40  UDPv4   192.168.190.141 1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a680  UDPv4   127.0.0.1       1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad818da1d8a0  UDPv4   0.0.0.0 4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1d8a0  UDPv6   ::      4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1ab50  UDPv4   0.0.0.0 4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad8189cea350  UDPv4   0.0.0.0 5050    *       0               1196    svchost.exe     2023-05-21 22:30:27.000000 
0xad8190dd8800  UDPv4   0.0.0.0 5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd8800  UDPv6   ::      5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd8990  UDPv4   0.0.0.0 5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad818dd05370  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818dd07440  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818dd07440  UDPv6   ::      5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818f88cc80  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad818f88cc80  UDPv6   ::      5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad818f894340  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad818971f870  UDPv4   0.0.0.0 56250   *       0               6644    SkypeApp.exe    2023-05-21 22:58:07.000000 
0xad818971f870  UDPv6   ::      56250   *       0               6644    SkypeApp.exe    2023-05-21 22:58:07.000000 
0xad8190e1acc0  UDPv6   fe80::a406:8c42:43a9:413        57093   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e19230  UDPv6   ::1     57094   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a1d0  UDPv4   192.168.190.141 57095   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a360  UDPv4   127.0.0.1       57096   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad81898a6d10  UDPv4   127.0.0.1       57787   *       0               448     svchost.exe     2023-05-21 22:28:54.000000 
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.malfind
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
PID     Process Start VPN       End VPN Tag     Protection      CommitCharge    PrivateMemory   File output     Hexdump Disasm

5896    oneetx.exe      0x400000        0x437fff        VadS    PAGE_EXECUTE_READWRITE  56      1       Disabled
4d 5a 90 00 03 00 00 00 MZ......
04 00 00 00 ff ff 00 00 ........
b8 00 00 00 00 00 00 00 ........
40 00 00 00 00 00 00 00 @.......
00 00 00 00 00 00 00 00 ........
00 00 00 00 00 00 00 00 ........
00 00 00 00 00 00 00 00 ........
00 00 00 00 00 01 00 00 ........
0x400000:       dec     ebp
0x400001:       pop     edx
0x400002:       nop
0x400003:       add     byte ptr [ebx], al
0x400005:       add     byte ptr [eax], al
0x400007:       add     byte ptr [eax + eax], al
0x40000a:       add     byte ptr [eax], al
7540    smartscreen.ex  0x2505c140000   0x2505c15ffff   VadS    PAGE_EXECUTE_READWRITE  1       1       Disabled
48 89 54 24 10 48 89 4c H.T$.H.L
24 08 4c 89 44 24 18 4c $.L.D$.L
89 4c 24 20 48 8b 41 28 .L$.H.A(
48 8b 48 08 48 8b 51 50 H.H.H.QP
48 83 e2 f8 48 8b ca 48 H...H..H
b8 60 00 14 5c 50 02 00 .`..\P..
00 48 2b c8 48 81 f9 70 .H+.H..p
0f 00 00 76 09 48 c7 c1 ...v.H..
0x2505c140000:  mov     qword ptr [rsp + 0x10], rdx
0x2505c140005:  mov     qword ptr [rsp + 8], rcx
0x2505c14000a:  mov     qword ptr [rsp + 0x18], r8
0x2505c14000f:  mov     qword ptr [rsp + 0x20], r9
0x2505c140014:  mov     rax, qword ptr [rcx + 0x28]
0x2505c140018:  mov     rcx, qword ptr [rax + 8]
0x2505c14001c:  mov     rdx, qword ptr [rcx + 0x50]
0x2505c140020:  and     rdx, 0xfffffffffffffff8
0x2505c140024:  mov     rcx, rdx
0x2505c140027:  movabs  rax, 0x2505c140060
0x2505c140031:  sub     rcx, rax
0x2505c140034:  cmp     rcx, 0xf70
0x2505c14003b:  jbe     0x2505c140046
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.cmdline
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
PID     Process Args

4       System  Required memory at 0x20 is inaccessible (swapped)
108     Registry        Required memory at 0x20 is not valid (process exited?)
332     smss.exe        Process 332: Required memory at 0x1fe79bbf9020 is not valid (incomplete layer memory_layer?)
452     csrss.exe       Required memory at 0x26b034033ec is inaccessible (swapped)
528     csrss.exe
552     wininit.exe     Required memory at 0xfb7b6fc020 is inaccessible (swapped)
588     winlogon.exe    Required memory at 0x2e7f9f415b8 is inaccessible (swapped)
676     services.exe    C:\Windows\system32\services.exe
696     lsass.exe       C:\Windows\system32\lsass.exe
824     svchost.exe     C:\Windows\system32\svchost.exe -k DcomLaunch -p
852     fontdrvhost.ex  Required memory at 0x78 is not valid (process exited?)
860     fontdrvhost.ex  Required memory at 0x392a7c5020 is inaccessible (swapped)
952     svchost.exe     C:\Windows\system32\svchost.exe -k RPCSS -p
1016    dwm.exe "dwm.exe"
448     svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p
752     svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p
1012    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
1196    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p
1280    MemCompression  Required memory at 0x20 is not valid (process exited?)
1376    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetwork -p
1448    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p
1496    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
1644    svchost.exe     Required memory at 0x1774abff2a9a is not valid (process exited?)
1652    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNetworkRestricted -p
1840    spoolsv.exe     Required memory at 0x7676786169aa is not valid (process exited?)
1892    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetworkFirewall -p
2024    svchost.exe     Required memory at 0x8b0008c25d59 is not valid (process exited?)
2076    svchost.exe     C:\Windows\System32\svchost.exe -k utcsvc -p
2144    vmtoolsd.exe    "C:\Program Files\VMware\VMware Tools\vmtoolsd.exe"
2152    vm3dservice.ex  Process 2152: Required memory at 0x43118f7020 is not valid (incomplete layer memory_layer?)
2200    VGAuthService.  Required memory at 0x78 is not valid (process exited?)
2404    vm3dservice.ex  Required memory at 0x78 is not valid (process exited?)
3028    dllhost.exe     C:\Windows\system32\dllhost.exe /Processid:{02D4B3F1-FD88-11D1-960D-00805FC79235}
832     msdtc.exe       Required memory at 0x7ffa65a3bf98 is inaccessible (swapped)
1232    svchost.exe     Required memory at 0x4305886c0170 is not valid (process exited?)
1392    sihost.exe      sihost.exe
1064    svchost.exe     C:\Windows\system32\svchost.exe -k UnistackSvcGroup
1600    taskhostw.exe   Required memory at 0x2678c1c218c is inaccessible (swapped)
3204    ctfmon.exe      "ctfmon.exe"
3556    userinit.exe    Required memory at 0x56f2ee020 is not valid (process exited?)
3580    explorer.exe    C:\Windows\Explorer.EXE
3944    WmiPrvSE.exe    C:\Windows\system32\wbem\wmiprvse.exe
3004    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceAndNoImpersonation -p
1116    svchost.exe     C:\Windows\system32\svchost.exe -k ClipboardSvcGroup -p
3160    StartMenuExper  "C:\Windows\SystemApps\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\StartMenuExperienceHost.exe" -ServerName:App.AppXywbrabmsek0gm3tkwpr5kwzbs55tkqay.mca
4116    RuntimeBroker.  Required memory at 0x1ec00d4020 is inaccessible (swapped)
4228    SearchIndexer.  C:\Windows\system32\SearchIndexer.exe /Embedding
4448    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
464     SecurityHealth  Required memory at 0x2758b331c68 is inaccessible (swapped)
3252    vmtoolsd.exe    "C:\Program Files\VMware\VMware Tools\vmtoolsd.exe" -n vmusr
5136    SecurityHealth  Required memory at 0x24b6d731ae8 is inaccessible (swapped)
5328    msedge.exe      "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --no-startup-window --win-session-start /prefetch:5
4396    msedge.exe      Required memory at 0x4a54b6b020 is inaccessible (swapped)
1144    msedge.exe      Required memory at 0x1b19fc04000 is inaccessible (swapped)
4544    msedge.exe      Required memory at 0x24188203878 is inaccessible (swapped)
5340    msedge.exe      Required memory at 0xab9a00f020 is inaccessible (swapped)
5704    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
1764    dllhost.exe
1916    SearchApp.exe   Required memory at 0x24101075 is not valid (process exited?)
6200    SgrmBroker.exe  Required memory at 0x175533810e8 is inaccessible (swapped)
6696    svchost.exe     Required memory at 0x6863013a5db4 is not valid (process exited?)
7312    ApplicationFra  C:\Windows\system32\ApplicationFrameHost.exe -Embedding
7772    svchost.exe     Required memory at 0x1768f108 is not valid (process exited?)
6724    Outline.exe     Required memory at 0xc490020 is not valid (process exited?)
4224    Outline.exe     Required memory at 0xc54e020 is not valid (process exited?)
7160    SearchApp.exe   Required memory at 0x20ec834853b8 is not valid (process exited?)
4628    tun2socks.exe   Required memory at 0x259020 is not valid (process exited?)
6048    taskhostw.exe   Required memory at 0x3634d00020 is inaccessible (swapped)
8264    RuntimeBroker.  Required memory at 0x1b1b2a03398 is inaccessible (swapped)
3608    svchost.exe     Required memory at 0x188722032f8 is inaccessible (swapped)
6644    SkypeApp.exe    Required memory at 0x50b2ed8020 is inaccessible (swapped)
5656    RuntimeBroker.  Required memory at 0xf270200020 is not valid (process exited?)
8952    TextInputHost.  "C:\Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\TextInputHost.exe" -ServerName:InputApp.AppXjd5de1g66v206tj52m9d0dtpppx4cgpn.mca
5808    HxTsr.exe       Required memory at 0xf87f081020 is not valid (process exited?)
2388    msedge.exe      Required memory at 0x431635020 is inaccessible (swapped)
6292    msedge.exe      Required memory at 0x24ae0802ce8 is inaccessible (swapped)
3876    taskhostw.exe   Required memory at 0x2a5ef3f1b78 is inaccessible (swapped)
372     SkypeBackgroun  Required memory at 0xc9657a4020 is inaccessible (swapped)
1120    MsMpEng.exe
6076    ShellExperienc  Process 6076: Required memory at 0x6e00690020 is not valid (incomplete layer memory_layer?)
7336    RuntimeBroker.  Required memory at 0xab50cb4020 is inaccessible (swapped)
7964    msedge.exe      Required memory at 0x23698802ce8 is inaccessible (swapped)
6544    msedge.exe      Required memory at 0xa9e8fc0804d8 is not valid (process exited?)
5964    svchost.exe     Required memory at 0x9e890874c0fc is not valid (process exited?)
8896    msedge.exe      Required memory at 0xf7583f0020 is inaccessible (swapped)
5156    msedge.exe      Required memory at 0x11c9c is not valid (process exited?)
5896    oneetx.exe      Required memory at 0x1dd68d7a248 is not valid (process exited?)
7732    rundll32.exe    Required memory at 0x2fcf020 is inaccessible (swapped)
6324    audiodg.exe     Required memory at 0x266ad241b58 is inaccessible (swapped)
2228    FTK Imager.exe  Required memory at 0x6200c8ae6 is not valid (process exited?)
5636    notepad.exe     Required memory at 0x266cdd71c18 is inaccessible (swapped)
2044    svchost.exe     C:\Windows\system32\svchost.exe -k wsappx -p
8708    svchost.exe     Required memory at 0x2f0328032f8 is inaccessible (swapped)
5476    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p
6596    TrustedInstall  Required memory at 0x1cd22c91ae8 is inaccessible (swapped)
2332    TiWorker.exe    Required memory at 0x1abd3b31ae8 is inaccessible (swapped)
4340    VSSVC.exe       C:\Windows\system32\vssvc.exe
7540    smartscreen.ex  C:\Windows\System32\smartscreen.exe -Embedding
8920    FTK Imager.exe  "C:\Program Files\AccessData\FTK Imager\FTK Imager.exe" 
5480    oneetx.exe      Process 5480: Required memory at 0x30454c4020 is not valid (incomplete layer memory_layer?)
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.netscan             
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
Offset  Proto   LocalAddr       LocalPort       ForeignAddr     ForeignPort     State   PID     Owner   Created

0xad81861e2310  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad81861e2310  TCPv6   ::      49668   ::      0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad81861e2470  TCPv4   0.0.0.0 5040    0.0.0.0 0       LISTENING       1196    svchost.exe     2023-05-21 22:30:31.000000 
0xad81861e2730  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad81861e2b50  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e2b50  TCPv6   ::      49665   ::      0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e2e10  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       552     wininit.exe     2023-05-21 22:27:36.000000 
0xad81861e3230  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e3390  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad81861e3390  TCPv6   ::      135     ::      0       LISTENING       952     svchost.exe     2023-05-21 22:27:36.000000 
0xad81861e34f0  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e34f0  TCPv6   ::      49664   ::      0       LISTENING       696     lsass.exe       2023-05-21 22:27:36.000000 
0xad81861e37b0  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e37b0  TCPv6   ::      49666   ::      0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e3910  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad81861e3910  TCPv6   ::      49667   ::      0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad81861e3a70  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       1840    spoolsv.exe     2023-05-21 22:28:09.000000 
0xad81861e3bd0  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1012    svchost.exe     2023-05-21 22:27:49.000000 
0xad81861e3e90  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       448     svchost.exe     2023-05-21 22:27:58.000000 
0xad818662ecb0  TCPv4   0.0.0.0 445     0.0.0.0 0       LISTENING       4       System  2023-05-21 22:29:04.000000 
0xad818662ecb0  TCPv6   ::      445     ::      0       LISTENING       4       System  2023-05-21 22:29:04.000000 
0xad818662f390  TCPv4   0.0.0.0 7680    0.0.0.0 0       LISTENING       5476    svchost.exe     2023-05-21 22:58:09.000000 
0xad818662f390  TCPv6   ::      7680    ::      0       LISTENING       5476    svchost.exe     2023-05-21 22:58:09.000000 
0xad81878518f0  UDPv4   192.168.190.141 138     *       0               4       System  2023-05-21 22:27:56.000000 
0xad8187852250  UDPv4   192.168.190.141 137     *       0               4       System  2023-05-21 22:27:56.000000 
0xad818902a5d0  TCPv4   192.168.190.141 139     0.0.0.0 0       LISTENING       4       System  2023-05-21 22:27:56.000000 
0xad818971f870  UDPv4   0.0.0.0 56250   *       0               6644    SkypeApp.exe    2023-05-21 22:58:07.000000 
0xad818971f870  UDPv6   ::      56250   *       0               6644    SkypeApp.exe    2023-05-21 22:58:07.000000 
0xad81897eb010  TCPv4   10.0.85.2       55439   20.22.207.36    443     CLOSED  448     svchost.exe     2023-05-21 23:00:40.000000 
0xad81898a6d10  UDPv4   127.0.0.1       57787   *       0               448     svchost.exe     2023-05-21 22:28:54.000000 
0xad81898bc7f0  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 22:57:37.000000 
0xad81898bc7f0  UDPv6   ::      5355    *       0               1448    svchost.exe     2023-05-21 22:57:37.000000 
0xad8189a291b0  TCPv4   0.0.0.0 55972   0.0.0.0 0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8189a291b0  TCPv6   ::      55972   ::      0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8189a29470  TCPv4   0.0.0.0 55972   0.0.0.0 0       LISTENING       5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad8189a2a7b0  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a2a910  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a2a910  TCPv6   ::      49669   ::      0       LISTENING       676     services.exe    2023-05-21 22:29:08.000000 
0xad8189a30a20  TCPv4   192.168.190.141 53660   38.121.43.65    443     CLOSED  4628    tun2socks.exe   2023-05-21 22:00:25.000000 
0xad8189a844e0  UDPv4   10.0.85.2       58844   *       0               5328    msedge.exe      2023-05-21 22:51:53.000000 
0xad8189cea350  UDPv4   0.0.0.0 5050    *       0               1196    svchost.exe     2023-05-21 22:30:27.000000 
0xad818c17ada0  UDPv4   0.0.0.0 52051   *       0               4628    tun2socks.exe   2023-05-21 22:24:14.000000 
0xad818c367b30  TCPv4   192.168.190.141 49710   204.79.197.203  443     CLOSE_WAIT      1916    SearchApp.exe   2023-05-21 22:33:09.000000 
0xad818c3b22e0  UDPv4   0.0.0.0 63218   *       0               1448    svchost.exe     2023-05-21 22:39:15.000000 
0xad818c3b22e0  UDPv6   ::      63218   *       0               1448    svchost.exe     2023-05-21 22:39:15.000000 
0xad818d004ba0  UDPv4   0.0.0.0 63917   *       0               1448    svchost.exe     2023-05-21 23:02:48.000000 
0xad818d004ba0  UDPv6   ::      63917   *       0               1448    svchost.exe     2023-05-21 23:02:48.000000 
0xad818d1bc010  TCPv4   10.0.85.2       55424   52.182.143.208  443     CLOSE_WAIT      6644    SkypeApp.exe    2023-05-21 22:57:59.000000 
0xad818d2f7b00  TCPv4   10.0.85.2       55460   52.159.127.243  443     CLOSED  448     svchost.exe     2023-05-21 23:01:08.000000 
0xad818d5352b0  TCPv4   10.0.85.2       53659   204.79.197.237  443     CLOSED  3580    explorer.exe    2023-05-21 22:00:25.000000 
0xad818da19700  UDPv4   0.0.0.0 500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1ab50  UDPv4   0.0.0.0 4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1d8a0  UDPv4   0.0.0.0 4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1d8a0  UDPv6   ::      4500    *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1dbc0  UDPv4   0.0.0.0 0       *       0               448     svchost.exe     2023-05-21 22:27:57.000000 
0xad818da1dbc0  UDPv6   ::      0       *       0               448     svchost.exe     2023-05-21 22:27:57.000000 
0xad818da1e520  UDPv4   0.0.0.0 0       *       0               448     svchost.exe     2023-05-21 22:27:57.000000 
0xad818da1f010  UDPv4   0.0.0.0 500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da1f010  UDPv6   ::      500     *       0               448     svchost.exe     2023-05-21 22:27:56.000000 
0xad818da202d0  UDPv4   0.0.0.0 0       *       0               5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad818da202d0  UDPv6   ::      0       *       0               5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad818da21bd0  UDPv4   0.0.0.0 0       *       0               5964    svchost.exe     2023-05-21 22:27:57.000000 
0xad818dbc1a60  TCPv4   192.168.190.141 49713   104.119.188.96  443     CLOSE_WAIT      1916    SearchApp.exe   2023-05-21 22:33:11.000000 
0xad818dd05370  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818dd07440  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818dd07440  UDPv6   ::      5353    *       0               5328    msedge.exe      2023-05-21 23:01:32.000000 
0xad818de4aa20  TCPv4   10.0.85.2       55462   77.91.124.20    80      CLOSED  5896    oneetx.exe      2023-05-21 23:01:22.000000 
0xad818df1d920  TCPv4   192.168.190.141 55433   38.121.43.65    443     CLOSED  4628    tun2socks.exe   2023-05-21 23:00:02.000000 
0xad818e3698f0  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e3701a0  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e3701a0  UDPv6   ::      5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e370b00  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e371dc0  UDPv4   0.0.0.0 5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e371dc0  UDPv6   ::      5353    *       0               5328    msedge.exe      2023-05-21 22:05:24.000000 
0xad818e3a1200  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 22:57:37.000000 
0xad818e4a6900  UDPv4   0.0.0.0 0       *       0               5480    oneetx.exe      2023-05-21 22:39:47.000000 
0xad818e4a6900  UDPv6   ::      0       *       0               5480    oneetx.exe      2023-05-21 22:39:47.000000 
0xad818e4a9650  UDPv4   0.0.0.0 0       *       0               5480    oneetx.exe      2023-05-21 22:39:47.000000 
0xad818e77da20  TCPv4   192.168.190.141 52434   204.79.197.200  443     CLOSED  -       -       2023-05-21 23:02:20.000000 
0xad818ef06c70  UDPv6   fe80::a406:8c42:43a9:413        1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef09b50  UDPv6   fe80::4577:874:81a:78cd 1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef0b5e0  UDPv6   ::1     1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef0ec90  UDPv6   fe80::a406:8c42:43a9:413        55910   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef0f140  UDPv6   fe80::4577:874:81a:78cd 55911   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef0f2d0  UDPv6   ::1     55912   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef0fdc0  UDPv4   192.168.190.141 55913   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef10270  UDPv4   10.0.85.2       137     *       0               4       System  2023-05-21 22:40:16.000000 
0xad818ef11530  UDPv4   192.168.190.141 1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef116c0  UDPv4   10.0.85.2       1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef11850  UDPv4   10.0.85.2       138     *       0               4       System  2023-05-21 22:40:16.000000 
0xad818ef119e0  UDPv4   127.0.0.1       1900    *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef13150  UDPv4   10.0.85.2       55914   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef132e0  UDPv4   127.0.0.1       55915   *       0               3004    svchost.exe     2023-05-21 22:40:16.000000 
0xad818ef77b40  TCPv4   192.168.190.141 55176   192.168.190.2   53      CLOSED  1448    svchost.exe     2023-05-21 23:01:39.000000 
0xad818f88cc80  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad818f88cc80  UDPv6   ::      5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad818f894340  UDPv4   0.0.0.0 5355    *       0               1448    svchost.exe     2023-05-21 23:01:26.000000 
0xad8190dd8800  UDPv4   0.0.0.0 5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd8800  UDPv6   ::      5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd8990  UDPv4   0.0.0.0 5353    *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd97a0  UDPv4   0.0.0.0 0       *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190dd97a0  UDPv6   ::      0       *       0               1448    svchost.exe     2023-05-21 23:01:25.000000 
0xad8190e12b10  UDPv6   fe80::a406:8c42:43a9:413        1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e161c0  UDPv6   ::1     1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e16e40  UDPv4   192.168.190.141 1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e19230  UDPv6   ::1     57094   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a1d0  UDPv4   192.168.190.141 57095   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a360  UDPv4   127.0.0.1       57096   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1a680  UDPv4   127.0.0.1       1900    *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e1acc0  UDPv6   fe80::a406:8c42:43a9:413        57093   *       0               3004    svchost.exe     2023-05-21 23:01:29.000000 
0xad8190e59a60  UDPv4   0.0.0.0 55536   *       0               4628    tun2socks.exe   2023-05-21 23:00:47.000000 
0xad8190e59d80  UDPv4   0.0.0.0 56228   *       0               4628    tun2socks.exe   2023-05-21 23:00:38.000000 
0xad8190e5b040  UDPv4   0.0.0.0 49734   *       0               4628    tun2socks.exe   2023-05-21 23:00:41.000000 
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f MemoryDump.mem windows.dumpfiles --pid 5896
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
Cache   FileObject      FileName        Result

ImageSectionObject      0xad818e37b8e0  AcLayers.dll    file.0xad818e37b8e0.0xad818ea09d00.ImageSectionObject.AcLayers.dll.img
ImageSectionObject      0xad818da36c30  oneetx.exe      file.0xad818da36c30.0xad818ca48660.ImageSectionObject.oneetx.exe.img
ImageSectionObject      0xad818e48a450  sfc.dll Error dumping file
DataSectionObject       0xad81876b7860  R000000000006.clb       Error dumping file
DataSectionObject       0xad8187a70b60  cversions.2.db  file.0xad8187a70b60.0xad8187ba3070.DataSectionObject.cversions.2.db.dat
DataSectionObject       0xad8187a70b60  cversions.2.db  file.0xad8187a70b60.0xad8187ba3070.DataSectionObject.cversions.2.db.dat
DataSectionObject       0xad8187a70b60  cversions.2.db  file.0xad8187a70b60.0xad8187ba3070.DataSectionObject.cversions.2.db.dat
ImageSectionObject      0xad8189ce9740  profapi.dll     file.0xad8189ce9740.0xad818c027ba0.ImageSectionObject.profapi.dll.img
ImageSectionObject      0xad818d44ca70  IPHLPAPI.DLL    file.0xad818d44ca70.0xad818d33fcd0.ImageSectionObject.IPHLPAPI.DLL.img
ImageSectionObject      0xad818f88a770  OnDemandConnRouteHelper.dll     file.0xad818f88a770.0xad818e0c8d30.ImageSectionObject.OnDemandConnRouteHelper.dll.img
ImageSectionObject      0xad818c3c0a90  winhttp.dll     file.0xad818c3c0a90.0xad818ce43a20.ImageSectionObject.winhttp.dll.img
ImageSectionObject      0xad818d43cee0  HarddiskVolume31.1.mum  Error dumping file
ImageSectionObject      0xad818ef21130  edputil.dll     Error dumping file
ImageSectionObject      0xad818e4849b0  srvcli.dll      Error dumping file
ImageSectionObject      0xad818ef239d0  netutils.dll    Error dumping file
ImageSectionObject      0xad818e384bc0  mpr.dll Error dumping file
ImageSectionObject      0xad81861b3ce0  msvcrt.dll      file.0xad81861b3ce0.0xad81863d0d60.ImageSectionObject.msvcrt.dll.img
ImageSectionObject      0xad81898a1150  HarddiskVolume3㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀 file.0xad81898a1150.0xad8189706730.ImageSectionObject.HarddiskVolume3㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀㙎倀.img
ImageSectionObject      0xad818d43f780  uxtheme.dll     file.0xad818d43f780.0xad818cf17a20.ImageSectionObject.uxtheme.dll.img
ImageSectionObject      0xad81861b20c0  msvcp_win.dll   file.0xad81861b20c0.0xad818618f010.ImageSectionObject.msvcp_win.dll.img
ImageSectionObject      0xad81861b39c0  bcryptprimitives.dll    file.0xad81861b39c0.0xad81863d1d60.ImageSectionObject.bcryptprimitives.dll.img
ImageSectionObject      0xad81861b36a0  nsi.dll file.0xad81861b36a0.0xad81863d2d60.ImageSectionObject.nsi.dll.img
ImageSectionObject      0xad81861b3380  clbcatq.dll     file.0xad81861b3380.0xad818618e270.ImageSectionObject.clbcatq.dll.img
ImageSectionObject      0xad81861b3830  advapi32.dll    file.0xad81861b3830.0xad818618e010.ImageSectionObject.advapi32.dll.img
ImageSectionObject      0xad81861a8570  ws2_32.dll      file.0xad81861a8570.0xad818618dc30.ImageSectionObject.ws2_32.dll.img
ImageSectionObject      0xad81861a9510  user32.dll      file.0xad81861a9510.0xad81861917b0.ImageSectionObject.user32.dll.img
ImageSectionObject      0xad81861a99c0  shlwapi.dll     file.0xad81861a99c0.0xad8186195750.ImageSectionObject.shlwapi.dll.img
ImageSectionObject      0xad81861a9b50  KernelBase.dll  file.0xad81861a9b50.0xad818618d010.ImageSectionObject.KernelBase.dll.img
ImageSectionObject      0xad81861a8ed0  setupapi.dll    Error dumping file
ImageSectionObject      0xad81861a9e70  sechost.dll     file.0xad81861a9e70.0xad8186195c10.ImageSectionObject.sechost.dll.img
ImageSectionObject      0xad81861a96a0  gdi32full.dll   file.0xad81861a96a0.0xad8186191c70.ImageSectionObject.gdi32full.dll.img
ImageSectionObject      0xad81861a91f0  ucrtbase.dll    file.0xad81861a91f0.0xad81863d4d60.ImageSectionObject.ucrtbase.dll.img
ImageSectionObject      0xad81861a8700  imm32.dll       file.0xad81861a8700.0xad8186191a10.ImageSectionObject.imm32.dll.img
ImageSectionObject      0xad81863b6250  win32u.dll      file.0xad81863b6250.0xad81863d6d60.ImageSectionObject.win32u.dll.img
ImageSectionObject      0xad81861a9ce0  combase.dll     file.0xad81861a9ce0.0xad8186191050.ImageSectionObject.combase.dll.img
ImageSectionObject      0xad81861a9380  cfgmgr32.dll    file.0xad81861a9380.0xad8186191550.ImageSectionObject.cfgmgr32.dll.img
ImageSectionObject      0xad81863b6890  bcrypt.dll      file.0xad81863b6890.0xad8186128be0.ImageSectionObject.bcrypt.dll.img
ImageSectionObject      0xad8186134250  wow64cpu.dll    file.0xad8186134250.0xad818618a720.ImageSectionObject.wow64cpu.dll.img
ImageSectionObject      0xad81863b7b50  rpcrt4.dll      file.0xad81863b7b50.0xad818619cd30.ImageSectionObject.rpcrt4.dll.img
ImageSectionObject      0xad818604f700  wow64.dll       file.0xad818604f700.0xad81862c0740.ImageSectionObject.wow64.dll.img
ImageSectionObject      0xad8186134700  HarddiskVolume3蕵遡驐鹇鵉顐鑕陌陇顀騻鰺鸽齃G    file.0xad8186134700.0xad818618bc70.ImageSectionObject.HarddiskVolume3蕵遡驐鹇鵉顐鑕陌陇顀騻鰺鸽齃G.img
DataSectionObject       0xad81860a4780  ntdll.dll       Error dumping file
ImageSectionObject      0xad81860a4780  ntdll.dll       file.0xad81860a4780.0xad81894692b0.ImageSectionObject.ntdll.dll.img
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ ProgramExecutableAnalyzer.py file.0xad818da36c30.0xad818ca48660.ImageSectionObject.oneetx.exe.img     

ProgramExecutableAnalyzer  Copyright (C) 2023  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.


EntropyAnalysis  Copyright (C) 2023  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.

Cannot check the siganture on Linux or from URL or STDIN

Data name                 Position             Data hexadecimal                         Data                 Information                    

*************************************************************** DOS Headers ***************************************************************

Magic                     00000000-00000002    4d5a                                     MZ                   Mark Zbikowski magic (MZ) 
Bytes on last page        00000002-00000004    9000                                     ..                   Bytes in last page: 144 
Pages in file             00000004-00000006    0300                                     ..                   3 pages in file. 
Relocations               00000006-00000008    0000                                     ..                   0 relocations. 
Size of header            00000008-0000000a    0400                                     ..                   MSDOS header file 4 
Initial SS value          0000000e-00000010    0000                                     ..                   Stack segment module: 0 
Initial SP value          00000010-00000012    b800                                     ..                   SP register: 184 
Initial IP value          00000014-00000016    0000                                     ..                   IP register: 0 
Initial CS value          00000016-00000018    0000                                     ..                   CS relative position: 0 
Address of relocation     00000018-0000001a    4000                                     @.                   Offset relocation table: 64 
Overlay number            0000001a-0000001c    0000                                     ..                   Main executable 
Address PE magic bytes    0000003c-00000040    80000000                                 ....                 PE offset: 128 

************************************************************** Rich Headers ***************************************************************

Checksum                  00000083-00000087    00030000                                 ....                 768 

*************************************************************** NT Headers ****************************************************************

PE magic bytes            00000080-00000084    50450000                                 PE..                 Program Executable magic (PE) 

************************************************************** File Headers ***************************************************************

Machine                   00000084-00000086    4c01                                     L.                   Intel I386/I486/I586 
Number of sections        00000086-00000088    0300                                     ..                   3 sections 
DateTimeStamp             00000088-0000008c    3656b8b9                                 6V..                 Wed Sep 26 08:14:14 2068 
Size Optional Header      00000094-00000096    e000                                     ..                   Optional headers size: 224 
Characteristics           00000096-00000098    0201                                     ..                   Image only - can be run 
Characteristics           00000096-00000098    0201                                     ..                   32 bit word architecture 
Characteristics           00000096-00000098    0201                                     ..                   No debug informations 


************************************************************ Optional Headers *************************************************************

Magic                     00000098-0000009a    0b01                                     ..                   PE32 magic 
MajorVersion              0000009a-0000009b    30                                       0                    Major linker version: 48 
MinorVersion              0000009b-0000009c    00                                       .                    Minor linker version: 0 
SizeOfCode                0000009c-000000a0    00040f00                                 ....                 .text section size: 984064 
SizeInitData              000000a0-000000a4    00060000                                 ....                 .data section size: 1536 
SizeUnInitData            000000a4-000000a8    00000000                                 ....                 .bss section size: 0 
AddressEntryPoint         000000a8-000000ac    de230f00                                 .#..                 _start position: 992222 
BaseOfCode                000000ac-000000b0    00200000                                 . ..                 .text position: 8192 
BaseOfData                000000b0-000000b4    00400f00                                 .@..                 .data position: 999424 
ImageBase                 000000b4-000000b8    00004000                                 ..@.                 Loaded position: (4194304) 
SectionAlignment          000000b8-000000bc    00200000                                 . ..                 Section alignment: 8192 
FileAlignment             000000bc-000000c0    00020000                                 ....                 File alignment: 512 
MajorOsVersion            000000c0-000000c2    0400                                     ..                   Major OS version: 4 
MinorOsVersion            000000c2-000000c4    0000                                     ..                   Minor OS version: 0 
MajorImageVersion         000000c4-000000c6    0000                                     ..                   Maj Image version: 0 
MinorImageVersion         000000c6-000000c8    0000                                     ..                   Min Image version: 0 
MajorSubsystemVersion     000000c8-000000ca    0400                                     ..                   Maj SubSystem version: 4 
MinorSubsystemVersion     000000ca-000000cc    0000                                     ..                   Min SubSystem version: 0 
Win32VersionValue         000000cc-000000d0    00000000                                 ....                 Win32 version: 0 
SizeOfImage               000000d0-000000d4    00800f00                                 ....                 Image (memory) size: 1015808 
SizeOfHeaders             000000d4-000000d8    00020000                                 ....                 Headers size: 512 
CheckSum                  000000d8-000000dc    00000000                                 ....                 Checksum: 0 
Subsystem                 000000dc-000000de    0200                                     ..                   Windows GUI subsystem 
DllCharacteristics        000000de-000000e0    4085                                     @.                   DLL can be relocated 
DllCharacteristics        000000de-000000e0    4085                                     @.                   NX compatible 
DllCharacteristics        000000de-000000e0    4085                                     @.                   Isolation aware 
DllCharacteristics        000000de-000000e0    4085                                     @.                   No structured exception 
DllCharacteristics        000000de-000000e0    4085                                     @.                   Terminal Server aware 
SizeOfStackReserve        000000e0-000000e4    00001000                                 ....                 1048576 bytes reserved (stack) 
SizeOfStackCommit         000000e4-000000e8    00100000                                 ....                 Stack commit size: 4096 
SizeOfHeapReserve         000000e8-000000ec    00001000                                 ....                 1048576 bytes reserved (heap) 
SizeOfHeapCommit          000000f0-000000f4    00100000                                 ....                 Heap commit size: 4096 

************************************************************ Data Directories *************************************************************

ExportSymbolsTable        000000f8-00000100    0000000000000000                         ........             Size: 0 ; RVA: 0 
ImportSymbolsTable        00000100-00000108    90230f004b000000                         .#..K...             Size: 75 ; RVA: 992144 
ResourceTable             00000108-00000110    00400f009a030000                         .@......             Size: 922 ; RVA: 999424 
ExceptionTable            00000110-00000118    0000000000000000                         ........             Size: 0 ; RVA: 0 
CertificateTable          00000118-00000120    0000000000000000                         ........             Size: 0 ; RVA: 0 
BaseRelocationTable       00000120-00000128    00600f000c000000                         .`......             Size: 12 ; RVA: 1007616 
DebuggingInformation      00000128-00000130    0000000000000000                         ........             Size: 0 ; RVA: 0 
ArchitectureData          00000130-00000138    0000000000000000                         ........             Size: 0 ; RVA: 0 
GlobalPointerRegister     00000138-00000140    0000000000000000                         ........             Size: 0 ; RVA: 0 
ThreadStorageTable        00000140-00000148    0000000000000000                         ........             Size: 0 ; RVA: 0 
LoadConfigurationTable    00000148-00000150    0000000000000000                         ........             Size: 0 ; RVA: 0 
BoundImportTable          00000150-00000158    0000000000000000                         ........             Size: 0 ; RVA: 0 
ImportAddressTable        00000158-00000160    0020000008000000                         . ......             Size: 8 ; RVA: 8192 
DelayImportDescriptor     00000160-00000168    0000000000000000                         ........             Size: 0 ; RVA: 0 
CLR_Header                00000168-00000170    0820000048000000                         . ..H...             Size: 72 ; RVA: 8200 
Reserved                  00000170-00000178    0000000000000000                         ........             Size: 0 ; RVA: 0 

**************************************************************** Sections *****************************************************************

Section .text             00000180-00000184    e4030f00                                 ....                 Physical address: 984036 
Section .text             00000184-00000188    00200000                                 . ..                 Virtual address: 8192 
Section .text             00000188-0000018c    00040f00                                 ....                 Size of data: 984064 
Section .text             0000018c-00000190    00020000                                 ....                 Data address: 512 
Section .text             0000019c-000001a0    20000060                                  ..`                 Executable code 
Section .text             0000019c-000001a0    20000060                                  ..`                 Executed as code 
Section .text             0000019c-000001a0    20000060                                  ..`                 Read permissions 
Entry point section       0000019c-000001a0    20000060                                  ..`                 .text 
Section .rsrc             000001a8-000001ac    9a030000                                 ....                 Physical address: 922 
Section .rsrc             000001ac-000001b0    00400f00                                 .@..                 Virtual address: 999424 
Section .rsrc             000001b0-000001b4    00040000                                 ....                 Size of data: 1024 
Section .rsrc             000001b4-000001b8    00060f00                                 ....                 Data address: 984576 
Section .rsrc             000001c4-000001c8    40000040                                 @..@                 Initialized data 
Section .rsrc             000001c4-000001c8    40000040                                 @..@                 Read permissions 
Section .reloc            000001d0-000001d4    0c000000                                 ....                 Physical address: 12 
Section .reloc            000001d4-000001d8    00600f00                                 .`..                 Virtual address: 1007616 
Section .reloc            000001d8-000001dc    00020000                                 ....                 Size of data: 512 
Section .reloc            000001dc-000001e0    000a0f00                                 ....                 Data address: 985600 
Section .reloc            000001ec-000001f0    40000042                                 @..B                 Initialized data 
Section .reloc            000001ec-000001f0    40000042                                 @..B                 Discarded as needed 
Section .reloc            000001ec-000001f0    40000042                                 @..B                 Read permissions 

**************************************************************** Resources ****************************************************************

Characteristics           000f0600-000f0604    00000000                                 ....                 0 
Timestamp                 000f0604-000f0608    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000f0608-000f060a    0000                                     ..                   0 
Minor version             000f060a-000f060c    0000                                     ..                   0 
Entry Version             000f0610-000f0618    1000000018000080                         ........             16 
Characteristics           000f0618-000f061c    00000000                                 ....                 0 
Timestamp                 000f061c-000f0620    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000f0620-000f0622    0000                                     ..                   0 
Minor version             000f0622-000f0624    0000                                     ..                   0 
Entry Cursor              000f0628-000f0630    0100000030000080                         ....0...             1 
Characteristics           000f0630-000f0634    00000000                                 ....                 0 
Timestamp                 000f0634-000f0638    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000f0638-000f063a    0000                                     ..                   0 
Minor version             000f063a-000f063c    0000                                     ..                   0 
Entry b'0000'             000f0640-000f0648    0000000048000000                         ....H...             0 
Entry Size                000f0648-000f0658    58400f00420300000000000000000000         X@..B...........     834 

****************************************************** Version start - In resources *******************************************************

Version key               000f065e-000f067c    56535f56455253494f4e5f494e464f           VS_VERSION_INFO      
Structure version         000f0684-000f0688    00000100                                 ....                 1.0 
File version              000f0688-000f0690    0e00050001001600                         ........             1441793.327694 
Product version           000f0690-000f0698    0e00050001001600                         ........             1441793.327694 
Flags                     000f0698-000f06a0    3f00000000000000                         ?.......             Flags:  
Version OS                000f06a0-000f06a4    04000000                                 ....                 Designed for: 32-bit Windows 
File type                 000f06a4-000f06a8    01000000                                 ....                 File type: Application 
Creation datetime         000f06ac-000f06b4    0000000000000000                         ........             Thu Jan  1 01:00:00 1970 
Version child key         000f06ba-000f06d1    56617246696c65496e666f                   VarFileInfo          
Attribute name            000f06db-000f06f1    5472616e736c6174696f6e                   Translation          
Attribute value           000f06f4-000f06f8    0000b004                                 ....                 Unknown language ; Unicode 
Version child length      000f06f4-000f06f6    a202                                     ..                   674 
Version child value length 000f06f6-000f06f8    0000                                     ..                   0 
Version child type        000f06f8-000f06fa    0100                                     ..                   1 
Version child key         000f06fa-000f0717    537472696e6746696c65496e666f             StringFileInfo       
Language                  000f071e-000f072e    30003000300030003000340042003000         0.0.0.0.0.4.B.0.     Invalid ; Unicode 
Attribute name            000f0736-000f0747    436f6d6d656e7473                         Comments             
Attribute value           000f0749-000f075b    507320352047616d65                       Ps 5 Game            
Attribute name            000f0762-000f0779    436f6d70616e794e616d65                   CompanyName          
Attribute name            000f0787-000f07a6    46696c654465736372697074696f6e           FileDescription      
Attribute value           000f07aa-000f07c4    4d69646e696768742053756e73               Midnight Suns        
Attribute name            000f07cb-000f07e2    46696c6556657273696f6e                   FileVersion          
Attribute value           000f07e6-000f07f8    352e31342e32322e31                       5.14.22.1            
Attribute name            000f07ff-000f0818    496e7465726e616c4e616d65                 InternalName         
Attribute value           000f081a-000f0836    5069706572617a696e652e657865             Piperazine.exe       
Attribute name            000f083f-000f085c    4c6567616c436f70797269676874             LegalCopyright       
Attribute value           000f085e-000f0876    4d617276656c20436f72702e                 Marvel Corp.         
Attribute name            000f087f-000f089e    4c6567616c54726164656d61726b73           LegalTrademarks      
Attribute name            000f08ac-000f08cd    4f726967696e616c46696c656e616d65         OriginalFilename     
Attribute value           000f08cf-000f08eb    5069706572617a696e652e657865             Piperazine.exe       
Attribute name            000f08f4-000f090b    50726f647563744e616d65                   ProductName          
Attribute value           000f090f-000f0921    4d617276656c206d64                       Marvel md            
Attribute name            000f0928-000f0945    50726f6475637456657273696f6e             ProductVersion       
Attribute value           000f0947-000f0959    352e31342e32322e31                       5.14.22.1            
Attribute name            000f0960-000f0981    417373656d626c792056657273696f6e         Assembly Version     
Attribute value           000f0983-000f0996    3133312e33322e352e33                     131.32.5.3           

******************************************************* Version end - In resources ********************************************************


*********************************************************** Functions imported ************************************************************

DateTimeStamp             000f0594-000f0598    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
zsh: terminated  ProgramExecutableAnalyzer.py 
                                                                                                                                                                                                                                            
￢ﾔﾌ￢ﾔﾀ￢ﾔﾀ(kali￣ﾉ﾿kali)-[~/Downloads]
￢ﾔﾔ￢ﾔﾀ$ vol -f MemoryDump.mem windows.filescan                                                                                   
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                        
Offset  Name    Size

0xad81858763e0  \Windows\Registration\R000000000006.clb 216
0xad8185f9d0b0  \Windows\System32\drivers\rdbss.sys     216
0xad8185f9d500  ￪ﾼﾀ￧ﾑﾎ￦ﾙﾦ￦ﾘﾈ￠ﾦﾓ￫ﾺﾅ￯﾿﾿ￜﾂￅﾘￄﾀ￩ﾜﾒ       216
0xad8185f9d950  \Windows\System32\drivers\npsvctrig.sys 216
0xad8185f9dda0  \Windows\System32\drivers\gpuenergydrv.sys      216
0xad8185f9e4d0  ￪ﾅﾰ￡ﾆﾔ￫ﾺﾅ￯﾿﾿  216
0xad8185f9ec00          216
0xad8185f9f1c0  ￪ﾏﾐ￡ﾆﾔ￫ﾺﾅ￯﾿﾿￪ﾅﾰ￡ﾆﾔ￫ﾺﾅ￯﾿﾿    216
0xad8185f9f330  \Windows\System32\drivers\csc.sys       216
0xad8185f9f8f0  \Windows\System32\drivers\nsiproxy.sys  216
0xad8185f9fa60  ￣ﾂﾸ￨ﾴﾵ￪ﾶﾁ￯﾿﾿ 216
0xad8185f9fbd0  \Windows\System32\drivers\mssmbios.sys  216
0xad8185fa0300  ￤ﾀﾀￛﾀ￪ﾭﾁ￮ﾂﾩ￣ﾲﾾ 216
0xad8185fa08c0  \Windows\System32\drivers\dfsc.sys      216
0xad818604f0c0  \Windows\System32\coml2.dll     216
0xad818604f3e0  \Windows\System32\rpcrt4.dll    216
0xad818604f570  \Windows\System32\normaliz.dll  216
0xad818604f700  \Windows\System32\wow64.dll     216
0xad818604f890  \Windows\System32\comdlg32.dll  216
0xad81860501f0  \Windows\System32\user32.dll    216
0xad81860506a0  \ProtectedPrefix\NetWorkService 216
0xad81860509c0  \Windows\System32\ole32.dll     216
0xad8186050b50  \Windows        216
0xad8186050ce0  \Windows\System32\config\SYSTEM.LOG2    216
0xad8186069390          216
0xad818606a080  \$Directory     216
0xad818606a1f0  \Windows\System32\drivers\dxgkrnl.sys   216
0xad818606a4d0  \Windows\System32\DriverStore\FileRepository\basicdisplay.inf_amd64_fc93ae411c02f280\BasicDisplay.sys   216
0xad818606a640  \Windows\System32\DriverStore\FileRepository\basicrender.inf_amd64_ed345fdc37d65139\BasicRender.sys     216
0xad818606aa90  \Windows\System32\drivers\cimfs.sys     216
0xad818606ad70  \Windows\System32\drivers\tdx.sys       216
0xad818606aee0          216
0xad818606b330          216
0xad818606b4a0  \Windows\System32\drivers\vmrawdsk.sys  216
0xad818606b610  \Windows\System32\drivers\watchdog.sys  216
0xad818606bd40  \$Directory     216
0xad818606c300  ￬ﾒﾄ￣ﾂﾬ￪ﾳﾞￇﾕ￬ﾒﾄ￣ﾂﾬ￪ﾳﾞￇﾕ￮ﾳﾵ￤ﾯﾊ￨ﾭﾶￇﾙ￬ﾒﾄ￣ﾂﾬ￪ﾳﾞￇﾕ￭ﾀﾀ   216
0xad818606c470  \Windows\System32\drivers\netbt.sys     216
0xad818606c750  \Windows\System32\drivers\afunix.sys    216
0xad818606cba0  \Windows\System32\drivers\afd.sys       216
0xad818606e390  \$Extend\$RmMetadata\$TxfLog\$TxfLogContainer00000000000000000002       216
0xad818606e7e0  \$Directory     216
0xad818606e950  TxfLog  216
0xad818606eda0  \$Extend\$RmMetadata\$Txf:$I30:$INDEX_ALLOCATION        216
0xad818606f080  \$Secure:$SII:$INDEX_ALLOCATION 216
0xad818606f1f0  \$BitMap        216
0xad818606f360  \$Extend\$RmMetadata\$TxfLog\$TxfLogContainer00000000000000000001       216
0xad818606f4d0  \$Extend:$I30:$INDEX_ALLOCATION 216
0xad818606f640  \$Mft   216
0xad818606f7b0  \$Extend\$Deleted:$I30:$INDEX_ALLOCATION        216
0xad818606fc00  \$Mft::$BITMAP  216
0xad818606fd70  \$Secure:$SDS:$DATA     216
0xad8186070330  \$Extend\$UsnJrnl:$J:$DATA      216
0xad81860704a0  \$Directory     216
0xad8186070780  \$Extend\$RmMetadata\$Repair    216
0xad81860708f0  \:$I30:$INDEX_ALLOCATION        216
0xad8186070eb0  \Device\HarddiskVolume3\$Extend\$RmMetadata\$TxfLog\$TxfLog     216
0xad8186071190  KtmLog  216
0xad8186071300  \$Directory     216
0xad8186071470  \Windows\System32\drivers\en-US\ntfs.sys.mui    216
0xad81860715e0  \$Directory     216
0xad8186071750  \Device\HarddiskVolume3\$Extend\$RmMetadata\$TxfLog\$TxfLog     216
0xad81860718c0  \$Extend\$RmMetadata\$TxfLog\$Tops:$T:$DATA     216
0xad8186071a30  \$Extend\$Reparse:$R:$INDEX_ALLOCATION  216
0xad8186071d10  \:$I30:$INDEX_ALLOCATION        216
0xad8186071e80  \$Extend\$RmMetadata\$TxfLog\$Tops      216
0xad81860a20b0  \$Directory     216
0xad81860a2ac0  \Windows\System32\drivers\cdrom.sys     216
0xad81860a2da0  \Windows\System32\drivers\filecrypt.sys 216
0xad81860a31f0  \Windows\System32\drivers\dumpfve.sys   216
0xad81860a3920  \$Directory     216
0xad81860a3a90  \Windows\SysWOW64\ntdll.dll     216
0xad81860a3ee0  \Windows\System32\vertdll.dll   216
0xad81860a4330  \$Directory     216
0xad81860a4610  \Windows\System32\drivers\Dumpstorport.sys      216
0xad81860a4780  \Windows\System32\ntdll.dll     216
0xad81860a48f0  \Windows\System32\drivers\stornvme.sys  216
0xad81860a4d40  \Windows\System32\drivers\crashdmp.sys  216
0xad81860a5a30  \Windows\System32\drivers\null.sys      216
0xad81860a5e80  \Windows\System32\drivers\tbs.sys       216
0xad81860d13a0  \$Directory     216
0xad81860d1960  \Windows\System32\drivers\serial.sys    216
0xad81860d1db0  \Windows\System32\drivers\kdnic.sys     216
0xad81860d2090  \Windows\System32\drivers\kbdclass.sys  216
0xad81860d2370  \Windows\System32\drivers\vmmouse.sys   216
0xad81860d24e0  \Windows\System32\DriverStore\FileRepository\umbus.inf_amd64_b78a9c5b6fd62c27\umbus.sys 216
0xad81860d27c0  ￯﾿ﾽ￫ﾤﾂ￢ﾀﾁ￯ﾬﾍ￧ﾴﾈ￥ﾼﾁ￪ﾈﾂￆ﾿￧ﾱﾐ￣ﾴﾁ￯ﾀﾁ￡ﾄﾼ}=￯ﾴﾄ￧ﾽﾜ￦ﾸﾢ￬ﾑﾏ￤ﾩﾤ￫ﾳﾜ￠ﾬﾔ￬ﾬﾗ￮ﾀﾁￋﾼ￪ﾴﾠ￡ﾓﾻ￡ﾇ﾿￤ﾘﾨ￥ﾡﾻ￡ﾌﾀ￧ﾐﾰ￧ﾽﾟ￬ﾌﾜ￤ﾢﾈ  216
0xad81860d2aa0  \Windows\System32\drivers\serenum.sys   216
0xad81860d31d0  ￊﾏ￣ﾲﾡ￯ﾐﾁ￧ﾼﾀ￦ﾼﾇ        216
0xad81860d3340  \Windows\System32\drivers\vm3dmp_loader.sys     216
0xad81860d3900  \$Directory     216
0xad81860d3be0  ￫ﾳﾐￍﾼ￯ﾲﾁ￧ﾐﾳ￫ﾨﾀ￣ﾲﾷ￣ﾞﾌ￦ﾼﾀ￢ﾀﾈ￮ﾦﾖ￥ﾥﾺ￠ﾩ﾿￡ﾝﾸ￨ﾀﾁￇﾧ￬ﾨﾢ￢ﾀﾈ￣ﾤﾀ￦ﾬﾀￄﾇ_￭ﾀﾥￗﾼￅ﾿ￄﾕￆ﾿￠ﾳﾻ￝ﾻￄﾝ?￣ﾀﾇￅﾼ￡ﾜﾰ￩ﾔﾬ        216
0xad81860d41a0          216
0xad81860d4480  \Windows\System32\drivers\e1i65x64.sys  216
0xad81860d45f0  ￧ﾥﾷ￧ﾴﾍ￭ﾜﾀ￣ﾤﾁ￦ﾹﾈ￧ﾨﾁ￪ﾔﾁ￮ﾀﾀￊﾼ￫ﾲﾀ￫ﾴﾅ￣ﾼﾀ￦ﾘﾀ￠﾿ﾽ￣ﾳﾀ￯ﾼﾁ￯﾿ﾽ￤ﾺﾌ￬ﾅﾲ￈ﾼￆ﾿￧ﾷﾆ￧ﾠﾀ￯ﾼﾢ￯ﾭﾭ￮ﾀﾅ￯ﾮﾭ￧ﾴﾈ￣ﾼﾁ￭ﾘﾀ￯ﾾﾸ￬ﾀﾁￋﾳ￙ﾺￓﾽ        216
0xad81860d4e90  \Windows\System32\drivers\usbehci.sys   216
0xad81860d52e0  \Windows\System32\drivers\USBXHCI.SYS   216
0xad81860d58a0  \Windows\System32\drivers\Ucx01000.sys  216
0xad81860d5b80  ￅﾽ?￯﾿ﾽￆﾼ￠ﾯ﾿￪ﾃﾶ￯ﾽﾉ￠ﾴﾋￗ﾿￡ﾶﾢ￯﾿ﾽ￩ﾀﾃ￧ﾬﾏ￬ﾀﾊ<ￗﾽ￨ﾑﾵ￤ﾀﾏ￯ﾮﾝ￣ﾰﾪ￢ﾣﾝ￧ﾥﾔ}￧ﾮﾤ￭ﾀﾀ￠ﾢﾄ￫ﾹﾠ￧ﾘﾀ￣ﾏﾹ￯ﾳﾵ￪ﾀﾀ￡ﾂﾧ￠ﾮﾺￃﾽ￯ﾳﾀ￯﾿ﾽ￯ﾨﾃ   216
0xad81860d6140  ￡ﾻ﾿￨ﾓﾘ￦ﾀﾇￇ﾿￫ﾴﾞ￤ﾀﾈ￯ﾬﾹ￬ﾜﾈ￠ﾼﾇ￧ﾼﾐ￥ﾷﾦ￤ﾓﾾ￯ﾴﾁ￫ﾤﾋ￧ﾐﾀ￮ﾰﾄ￣ﾜﾀ￧ﾀﾀ￯ﾭﾢ￪ﾀﾂ<￡ﾗﾽ￠ﾧﾽ￧ﾲﾠ￨ﾼﾕ￯ﾀﾁO￯ﾴﾍ￬ﾀﾉ￯ﾾﾢ￯ﾼﾋ￫ﾴﾝ￬ﾀﾄ    216
0xad81860d62b0  ￋ﾿￯ﾾﾡ￬ﾼﾁ￤ﾀﾎ￯﾿ﾛ￣ﾠﾁ￫ﾬﾭ￯ﾼﾀ￭ﾘﾄ￡ﾬﾠￓﾻ￯ﾽﾘ￩ﾀﾀ￯ﾭﾢ￧ﾠﾏￃ﾿￤ﾃﾝ￠ﾬﾹ￣ﾫﾺ￩ﾦﾘ￪ﾔﾩ￯ﾾﾨ￭ﾀﾀ￣﾿ﾼ￯ﾾﾸ￯﾿ﾽ￦ﾝﾀ￧ﾨﾺ￯﾿ﾽￃ﾿ￓﾻ￯﾿ﾸ￯ﾴﾀ￦ﾤﾠￇﾻ￯﾿ﾡ￠ﾸﾈ  216
0xad81860d6b50  ￧ﾼﾀ      ￫ﾤﾠ￯﾿ﾽ￡ﾥﾝ￠ﾡﾻ￤ﾗﾀ￣ﾰﾁ￧ﾼﾀ￯ﾘﾂ￣ﾰﾑ￯ﾐﾁ￧ﾼﾀ￣ﾱﾰ￧ﾼﾁ￤ﾘﾂￓﾯ        216
0xad81860d6cc0  \Windows\System32\drivers\CmBatt.sys    216
0xad81860d73f0  \Windows\System32\drivers\intelppm.sys  216
0xad81860d7c90  \Windows\System32\DriverStore\FileRepository\swenum.inf_amd64_16a14542b63c02af\swenum.sys       216
0xad81860d8530  \Windows\System32\drivers\vmgencounter.sys      216
0xad81860d86a0  \Windows\System32\drivers\battc.sys     216
0xad81860d8810  \Windows\System32\drivers\NdisVirtualBus.sys    216
0xad81860d8980  ￦ﾜﾁe￬ﾽﾰￋﾐ￤ﾲﾀ￣ﾠﾃ￣ﾉﾢ￠ﾠﾸ￦ﾕﾥ￣ﾌﾶ￣ﾔﾭ￣ﾀﾴ￢ﾝﾢￕﾓ￢ﾲﾀ￦ﾘﾆ￦ﾕﾫ￧ﾥﾸ￧ﾌﾲ￪ﾳﾠ￨ﾀﾁￄﾈ￧ﾙﾱ￤ﾰﾔ￧ﾈﾋ￦ﾍﾬ￧ﾝﾰ￦ﾵﾪ￦ﾉﾭ￦ﾉﾴe￮ﾩﾱￆﾼ￤ﾲﾀ￦ﾘﾆ￪ﾺﾎ  216
0xad8186134250  \Windows\System32\wow64cpu.dll  216
0xad81861343e0  \Windows\System32\gdi32.dll     216
0xad8186134570  \Windows\System32\imm32.dll     216
0xad8186134700  ￨ﾕﾵ￩ﾁﾡ￩ﾩﾐ￩ﾹﾇ￩ﾵﾉ￩ﾡﾐ￩ﾑﾕ￩ﾙﾌ￩ﾙﾇ￩ﾡﾀ￩ﾨﾻ￩ﾰﾺ￩ﾸﾽ￩ﾽﾃG   216
0xad8186134890  \Windows\System32\advapi32.dll  216
0xad8186134a20  ￧ﾆﾜ￦ﾶﾝ￦ﾚﾘ￥ﾺﾑ￥ﾞﾌ￥ﾊﾋ￤ﾾﾐ￤ﾺﾖ￤ﾢﾛ￤ﾢﾣ    216
0xad8186134bb0  \Windows\System32\msvcrt.dll    216
0xad8186134d40  \Windows\System32\shell32.dll   216
0xad8186134ed0  \Windows\System32\SHCore.dll    216
0xad81861351f0  \Windows\System32\GdiPlus.dll   216
0xad8186135510  \Windows\System32\nsi.dll       216
0xad81861356a0  \Windows\System32\msctf.dll     216
0xad81861359c0  \Windows\System32\difxapi.dll   216
0xad8186135ce0  \Windows\System32\oleaut32.dll  216
0xad8186135e70  \Windows\System32\shlwapi.dll   216
0xad81861a8570  \Windows\SysWOW64\ws2_32.dll    216
0xad81861a8700  \Windows\SysWOW64\imm32.dll     216
0xad81861a8890  \Windows\SysWOW64\crypt32.dll   216
0xad81861a8bb0  \Windows\SysWOW64\wintrust.dll  216
0xad81861a8d40  \Windows\SysWOW64\normaliz.dll  216
0xad81861a8ed0  \Windows\SysWOW64\setupapi.dll  216
0xad81861a91f0  \Windows\SysWOW64\ucrtbase.dll  216
0xad81861a9380  \Windows\SysWOW64\cfgmgr32.dll  216
0xad81861a9510  \Windows\SysWOW64\user32.dll    216
0xad81861a96a0  \Windows\SysWOW64\gdi32full.dll 216
0xad81861a99c0  \Windows\SysWOW64\shlwapi.dll   216
0xad81861a9b50  \Windows\SysWOW64\KernelBase.dll        216
0xad81861a9ce0  \Windows\SysWOW64\combase.dll   216
0xad81861a9e70  \Windows\SysWOW64\sechost.dll   216
0xad81861aaad0  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTEventlog-Security.etl      216
0xad81861ab4e0  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTDefenderApiLogger.etl      216
0xad81861ab7c0  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTDefenderAuditLogger.etl    216
0xad81861abaa0  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTDiagLog.etl        216
0xad81861ad310  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTEventLog-System.etl        216
0xad81861ad480  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTEventLog-Application.etl   216
0xad81861ad5f0  \Windows\System32\WDI\LogFiles\WdiContextLog.etl.002    216
0xad81861ad760  \Windows\System32\LogFiles\WMI\NtfsLog.etl      216
0xad81861adbb0  ￩ﾢﾩ￥ﾴﾁ￪ﾖﾨ￡ﾄﾅ￩ﾧﾴ￫ﾨﾄ￩ﾠﾄ￧ﾤﾋ￫ﾤﾆￂﾸ￨ﾅﾁ￯﾿ﾽ￬ﾴﾊ￣ﾆﾸￅﾾ￢ﾥﾵￂﾲ￯﾿ﾽ￩ﾔﾀ￢ﾖﾒ￠ﾭﾉ       216
0xad81861ae170  ￡ﾴﾀ\￮ﾪﾑA￥ﾰﾭ￪ﾤﾀ￤ﾊﾰ￣ﾴﾀX￨ﾀﾠ￤ﾈﾀ￡ﾦﾞ￡ﾐﾐC￫ﾱﾍ￣ﾤﾀ￮ﾹﾆ￣ﾤﾁ￮ﾽﾖ￦ﾀﾁￂﾸ￤ﾸﾥￇﾮ￬ﾅﾹￂﾧ￥ﾢﾖ￭ﾄﾀ￪ﾘﾣ￨ﾤﾀ￤ﾈﾏ￪ﾃﾁX￫ﾠﾄ￢ﾤﾉ￪ﾘﾢ￩ﾤﾀX￠ﾺﾙ￡ﾾﾵￂﾦ￥ﾢﾩ￣ﾀﾀ  216
0xad81861ae450  \Windows\System32\LogFiles\WMI\Microsoft-Windows-Rdp-Graphics-RdpIdd-Trace.etl  216
0xad81861aea10  \$Directory     216
0xad81861aeb80  \$Directory     216
0xad81861aecf0  ￢ﾴﾀX￡ﾥﾨ￦ﾀﾊi￥ﾠﾽ￥ﾨﾀX￥ﾾﾙ￨ﾉﾩ￤ﾅﾂ-￥ﾡﾍ￨ﾰﾀ￡ﾍﾹX￥ﾡﾝ￧ﾰﾀX￥ﾧﾅi￥ﾡﾭ￪ﾐﾀￔﾹ￦ﾥﾘ￧ﾴﾀX￥ﾣﾄ￧ﾄﾀ￦ﾢﾺ￨ﾴﾀX￫ﾛﾴ￫ﾦﾅ￫ﾘﾃh￥ﾢﾝ￡ﾨﾀ   216
0xad81861af420  \$Directory     216
0xad81861af9e0  \Windows\System32\LogFiles\WMI\RadioMgr.etl     216
0xad81861afb50  \Windows\System32\LogFiles\WMI\LwtNetLog.etl    216
0xad81861afcc0  \$Directory     216
0xad81861b0560  \$Secure:$SDH:$INDEX_ALLOCATION 216
0xad81861b1dd0  \$Directory     216
0xad81861b20c0  \Windows\SysWOW64\msvcp_win.dll 216
0xad81861b2250  \ProtectedPrefix        216
0xad81861b23e0  \ProtectedPrefix\Administrators 216
0xad81861b2570  \ProtectedPrefix        216
0xad81861b2700  ￣ﾔﾀ￠ﾨﾋ￥ﾔﾂ￢ﾖﾒ￦ﾥﾅ￤ﾁﾪ￩ﾢﾐ￯ﾄﾀ￫ﾽﾭ￯﾿ﾽ￨ﾄﾶ￢ﾄﾀￃﾘ￣ﾝﾭ￪ﾑﾍ￫ﾪﾆ￯ﾼﾣ￡ﾈﾀ￯ﾠﾕￃﾸ￣ﾢﾡ￥ﾔﾀ￯ﾮﾧ￥ﾄﾀ￡ﾤ﾿ 216
0xad81861b2890  ￯﾿ﾽ￧ﾬﾂￅﾐ￑ﾽ￧ﾣﾭ￪ﾄﾆ￩ﾧﾆ￯ﾄﾀ￡ﾒﾁￔﾀ￈ﾸￃﾽ￡ﾌﾕ￈ﾟ￠ﾭﾹￂﾽ?￮ﾧﾮ￨ﾆﾥ￠ﾨﾞￄﾟￂ﾿￣ﾼﾦ￭ﾔﾏￔﾸ￮ﾢﾦ￯﾿ﾽ      216
0xad81861b2a20  \Windows\SysWOW64\difxapi.dll   216
0xad81861b2bb0  \Windows\SysWOW64\msctf.dll     216
0xad81861b2d40  \ProtectedPrefix\LocalService   216
0xad81861b2ed0  \ProtectedPrefix\NetWorkService 216
0xad81861b31f0  \Windows\SysWOW64\comctl32.dll  216
0xad81861b3380  \Windows\SysWOW64\clbcatq.dll   216
0xad81861b36a0  \Windows\SysWOW64\nsi.dll       216
0xad81861b3830  \Windows\SysWOW64\advapi32.dll  216
0xad81861b39c0  \Windows\SysWOW64\bcryptprimitives.dll  216
0xad81861b3ce0  \Windows\SysWOW64\msvcrt.dll    216
0xad81861b60c0  \Program Files\WindowsApps\microsoft.windowscommunicationsapps_16005.11629.20316.0_x64__8wekyb3d8bbwe\HxOutlook.exe     216
0xad81861b6250  ￪ﾪﾭ￯ﾦﾪ￬ﾨﾀX￥ﾠﾂ￢ﾘﾀ￢ﾖﾒ￣ﾱﾪ￣ﾨﾁX￤ﾈﾀ￢ﾖﾒ￩ﾣﾜ￣ﾠﾀ8￯﾿ﾽ￩ﾤﾀ￐ﾁX￧ﾲﾼ￣ﾐﾀ￈ﾼ￧ﾣﾚ￮ﾸﾀ￢ﾖﾒ￫ﾪﾪ￥ﾕﾖ￡ﾡﾞ￫ﾸﾀￃﾜ￣ﾢﾘ￬ﾠﾀ￢ﾖﾒ￤ﾘﾁ    216
0xad81861b6570  ￤ﾄﾄ￫ﾰﾽ￩ﾔﾀ￨ﾺﾑ￤ﾴﾀ\￩ﾙﾹ￥ﾱﾝ￥ﾴﾀ￨ﾺﾛ￦ﾴﾀ\￯ﾢﾽ￥ﾡﾽ￦ﾸﾀ￡ﾨﾹ￯ﾢﾈ￥ﾠﾅ￤ﾨﾀ￦ﾡﾁ￩ﾦﾦX￨ﾬﾅￗﾸ       216
0xad81861b6700  \Windows\System32\config\DEFAULT.LOG2   216
0xad81861b6890  \Windows\System32\en-US\csrss.exe.mui   216
0xad81861b6bb0  \Windows\System32\win32k.sys    216
0xad81861b6d40  ￭ﾔﾊ￥ﾡﾍ￧ﾀﾀ￠ﾱﾙ￨ﾷﾞ￥ﾴﾀX￩ﾥﾔ￮ﾈﾈ￧ﾱﾭ￯﾿ﾽ￨ﾷﾧ￧ﾴﾀX￡ﾥﾸ￥ﾜﾐ￪ﾢﾌ￢ﾂﾵ(￥ﾢﾍ￫ﾘﾀX￥ﾣﾭ￡ﾲﾝ￧ﾴﾁ￫ﾗﾼ￪ﾴﾀX    216
0xad81861b6ed0  ￣ﾨﾢ￥ﾀﾢT   216
0xad81861b71f0  \Windows\System32\config\DEFAULT        216
0xad81861b7380  ￅﾂ￤ﾖﾕ￈ﾌ￮ﾌﾡￅﾁ￪ﾃﾥ        216
￤ﾅﾁ￤ﾄﾅ￯ﾨﾊ￬ﾈﾥ￡ﾴﾀ\￥ﾪﾡ10  216￥ﾲﾭ￤ﾀﾀ￤ﾄﾅ￩ﾵﾐￂﾸ￥ﾲﾽ￬ﾔﾀ￢ﾛﾳ￬ﾴﾀ\￞ﾹￃﾃ￥ﾳﾝ￪ﾤﾀ￬ﾋﾡ￮ﾴﾀ\￥ﾣﾝ￯ﾴﾀ\￢ﾓﾡￃﾂ
0xad81861b76a0  \$Directory     216
0xad81861b7830  ￦ﾰﾀ￬ﾤﾄ￦ﾶﾜ￨ﾄﾀ￨ﾈﾵ￤ﾷﾡnￏﾙ￢ﾫﾝ  216
0xad81861b79c0  \Windows\System32\config\DEFAULT.LOG1   216
0xad81861b7b50  ￥ﾳﾽ￢ﾔﾀ￥ﾕﾕ￩ﾕﾕX￈ﾍ￠ﾯﾻ￥ﾡﾉ￡ﾴﾀ\￥ﾡﾭ￢ﾴﾀ\￥ﾢﾑ￣ﾴﾀ\￥ﾢﾵ￤ﾴﾀX￡ﾠﾰ￯﾿ﾽX￥ﾡﾝ￥ﾀﾀX￥ﾣﾽ￦ﾴﾀￄﾜ￥ﾕﾕￕﾕ￮ﾀﾡr￥ﾱﾽ        216
0xad81861b7ce0  \Windows\System32\config\SOFTWARE       216
0xad81861b7e70  ￦ﾰﾀￊﾘ￩ﾠﾑ￤ﾴﾅￂﾼ￡ﾣﾽ￥ﾴﾁX￪ﾁﾾ￪ﾠﾠ￫ﾢﾂ￯ﾄﾀ￧ﾌﾹ￦ﾴﾀￂﾼ￧ﾠﾥ￧ﾴﾁX￫ﾠﾦ￥ﾤﾀ￨ﾼﾆ￨ﾴﾀￂﾼ￩ﾺﾑ￥ﾢﾝ￡ﾠﾀￂﾸ￧ﾭﾽ￠ﾪﾭ￪ﾂﾂ￥ﾢﾠ      216
0xad81861de0d0  \Windows\System32\win32kbase.sys        216
0xad81861de580          216
0xad81861de710  \$Directory     216
0xad81861de8a0  \CMApi  216
0xad81861debc0  \EFI\Microsoft\Boot\BCD.LOG     216
0xad81861deee0  \pagefile.sys   216
0xad81861df200  \Windows\bootstat.dat   216
0xad81861df390  \DumpStack.log.tmp      216
0xad81861df520          216
0xad81861df840  ￦ﾕﾴd￤ﾌﾀ￤ﾵﾉ￤ﾽﾟ￦ﾕﾰ￦ﾅﾲ￦ﾥﾴ￦ﾝﾮ￧ﾥﾓ￧ﾑﾳ￦ﾵﾥ￤ﾌﾮ￦ﾕﾲ￧ﾑﾡ￦ﾽﾩ￤ﾍﾮ￦ﾅﾬ￧ﾍﾳ￦ﾅﾎ￦ﾕﾭ       216
0xad81861df9d0  \$Directory     216
0xad81861dfb60  \Windows\System32\csrss.exe     216
0xad81861dfcf0  \Windows\System32       216
0xad81861dfe80  \swapfile.sys   216
0xad81861e01a0  ￦ﾥﾲ￦ﾝﾮs   216
0xad81861e0330  \Windows\System32\winsrv.dll    216
0xad81861e04c0  ￦ﾍﾯ￧ﾍﾥ￢ﾁﾳ￧ﾑﾓ￧ﾑﾡ￧ﾍﾵ￥ﾍﾼ￥ﾍﾙ￤ﾕﾔ￥ﾽﾍ￥ﾉﾐ￤ﾍﾏ￥ﾍﾅ￥ﾽﾓ￤ﾹﾉ￤ﾽﾆ￤ﾵﾒ￥ﾑﾁ￤ﾽﾉ￧ﾱﾎ￦ﾕﾐ￦ﾭﾡ￦ﾽﾗ￦ﾭﾲ￦ﾹﾩ￥ﾍﾧ￧ﾑﾥ￦ﾥﾓ￦ﾕﾺ       216
0xad81861e0b00          216
0xad81861e0c90  \Windows\System32\locale.nls    216
0xad81861e1140  \Windows\System32       216
0xad81861e12d0  \Windows\System32\wlanapi.dll   216
0xad81861e15f0  ￤ﾹﾏ￤ﾽﾼ￦ﾡﾴ￧ﾉﾥ￧ﾉﾔ￦ﾹﾡ￦ﾙﾳ￧ﾉﾥ￦ﾽﾃ￦ﾹﾵt￥ﾀﾀ￦ﾝﾡ￤ﾙﾥ￧ﾕﾡ￧ﾑﾬs        216
0xad81861e1780  \Windows\System32\profapi.dll   216
0xad81861e1910  \Windows\System32\en-GB\user32.dll.mui  216
0xad81861e1aa0  \Windows\System32\en-GB\winsrv.dll.mui  216
0xad81861e1c30  \Windows\System32\drivers\dxgmms2.sys   216
0xad81861e4230  \SystemRoot\System32\Config\TxR\{53b39e3d-18c4-11ea-a811-000d3aa4692b}.TxR      216
0xad81861e4db0  \Windows\System32\config\TxR\{53b39e3e-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000001.regtrans-ms 216
0xad81861e5370  \Windows\System32\config\TxR\{53b39e3d-18c4-11ea-a811-000d3aa4692b}.TxR.0.regtrans-ms   216
0xad81861e5650  \Windows\System32\config\TxR\{53b39e3d-18c4-11ea-a811-000d3aa4692b}.TxR.1.regtrans-ms   216
0xad81861e57c0  \Windows\System32\config\TxR\{53b39e3d-18c4-11ea-a811-000d3aa4692b}.TxR.2.regtrans-ms   216
0xad81861e5930  \Windows\System32\drivers\monitor.sys   216
0xad81861e61d0  \Windows\System32\config\TxR\{53b39e3d-18c4-11ea-a811-000d3aa4692b}.TxR.blf     216
0xad81861e6340  \$Directory     216
0xad81861e6790  \SystemRoot\System32\Config\TxR\{53b39e3e-18c4-11ea-a811-000d3aa4692b}.TM       216
0xad81861e6a70  \SystemRoot\System32\Config\TxR\{53b39e3e-18c4-11ea-a811-000d3aa4692b}.TM       216
0xad81861e6be0  \Windows\System32\config\TxR\{53b39e3e-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000002.regtrans-ms 216
0xad81861e6d50  \Windows\System32\config\TxR\{53b39e3e-18c4-11ea-a811-000d3aa4692b}.TM.blf      216
0xad8186319700  \Windows\System32\combase.dll   216
0xad8186319890  \Windows\System32\imagehlp.dll  216
0xad818631a1f0  \Windows\System32\sechost.dll   216
0xad818631a9c0  \Windows\System32\ws2_32.dll    216
0xad81863383a0  ￣ﾤﾸ￦ﾌﾶ￦ﾙﾡ￦ﾌﾵￄﾴ￦ﾌﾷ￦ﾕﾈ￨ﾀﾅￄﾈ￧ﾩﾥ￠ﾸﾥ￣ﾈﾃ￦ﾙﾦ￢ﾸﾲ￣ﾐﾈ￣ﾘﾳ￦ﾅﾡ￣ﾠﾳ￣ﾉﾦ￭ﾔﾣ￢ﾎﾀ￤ﾇﾔ￨ﾀﾃ￭ﾄﾣ￢ﾆﾀ￤ﾇﾐ￨ﾀﾃLￕﾳ￧ﾜﾸ￦ﾩﾤ￧ﾉﾹ￥ﾡﾜ￨ﾀﾃ    216
0xad8186338680  ￤ﾲﾀ￬ﾤﾄ￬ﾽﾝￆﾾ￣ﾔﾈ￯﾿ﾽ￣ﾠﾵ￫ﾵﾻ￣ﾕﾝ￧ﾋﾁ￨ﾀﾅ￣ﾌﾲ￦ﾈﾴ￣ﾼﾔ￤ﾱﾓ￦ﾄﾃ￣ﾈﾰ￠ﾡﾣ￢ﾵﾡ￦ﾙﾢ￣ﾑﾡ￣ﾌﾭ￮ﾰﾱ￠ﾢﾀ￣ﾀﾁ￡ﾍﾦ￣ﾤﾸ￣ﾐﾭ￣ﾐﾵ￑ﾢ￣ﾑﾦ￣ﾌﾹ￯﾿ﾽￏﾏ￤ﾲﾀ￦ﾘﾂ￦ﾕﾡ￦ﾈﾈ￦ﾌﾲ￢ﾴﾴ￣ﾤﾸ￣ﾼﾀ       216
0xad81863387f0  \Windows\System32\drivers\ksthunk.sys   216
0xad8186339370  \Windows\System32\drivers\HdAudio.sys   216
0xad8186339d80  \Windows\System32\drivers\USBHUB3.SYS   216
0xad818633a4b0  \Windows\System32\drivers\usbccgp.sys   216
0xad818633a790  \Windows\System32\drivers\hidusb.sys    216
0xad818633aa70  \Windows\System32\drivers\hidclass.sys  216
0xad818633b5f0  \Windows\System32\drivers\vmusbmouse.sys        216
0xad818633cb80  \Windows\System32\drivers\hidparse.sys  216
0xad818633db50  \Windows\System32\drivers\mouhid.sys    216
0xad81863b60c0  \Windows\System32\bcrypt.dll    216
0xad81863b6250  \Windows\SysWOW64\win32u.dll    216
0xad81863b6570  \Windows\System32\KernelBase.dll        216
0xad81863b6890  \Windows\SysWOW64\bcrypt.dll    216
0xad81863b6a20  \Windows\SysWOW64\coml2.dll     216
0xad81863b6d40  \Windows\System32\crypt32.dll   216
0xad81863b71f0  \Windows\System32\Wldap32.dll   216
0xad81863b7220  ￧ﾉﾸ￨ﾘﾻ￪ﾶﾁ￯﾿﾿￧ﾉﾸ￨ﾘﾻ￪ﾶﾁ￯﾿﾿  0
0xad81863b76a0  \Windows\System32\bcryptprimitives.dll  216
0xad81863b7830  \Windows\System32\comctl32.dll  216
0xad81863b7b50  \Windows\SysWOW64\rpcrt4.dll    216
0xad81865fea20  \Windows\System32\kernel32.dll  216
0xad81865ffb50  \Windows\System32\clbcatq.dll   216
0xad81867f2260  \Windows\System32\wininitext.dll        216
0xad81867f2580          216
0xad81867f2710  \CMApi  216
0xad81867f2a30  \Windows\System32\cdd.dll       216
0xad81867f2bc0  \Windows\System32       216
0xad81867f2ee0  \Windows\System32\csrss.exe     216
0xad81867f39d0  \Windows\System32\sxssrv.dll    216
0xad81867f3b60  \Windows\System32\umpdc.dll     216
0xad81867f3cf0  \Windows\System32       216
0xad81867f3e80  \Windows\System32\wininit.exe   216
0xad81867f44c0  \Endpoint       216
0xad81867f4970  \Windows\System32\winlogon.exe  216
0xad81867f4b00  \Windows\System32\userenv.dll   216
0xad81867f4c90  \Windows\System32\powrprof.dll  216
0xad81867f4e20  \Sessions\1\AppContainerNamedObjects    216
0xad81867f5140  \Windows\System32\sspicli.dll   216
0xad81867f5460  \Windows\System32\ndfapi.dll    216
0xad81867f5780  \Windows\System32\KBDUK.DLL     216
0xad81867f5910  ￄﾁ       216
0xad81867f5aa0  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\yoga.dll    216
0xad81867f5c30  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8186f930d0  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad8186f93580  \InitShutdown   216
0xad8186f93a30  \$Directory     216
0xad8186f93bc0  \$Directory     216
0xad8186f93ee0  ￫ﾹﾘ￢ﾐﾁ￩ﾨﾨ￥ﾤﾀn￦ﾠﾳ￥ﾨﾀ￈ﾮ￦ﾡﾆ￥ﾬﾀ￢ﾨﾇ￣ﾹﾜ￭ﾔﾅ￩ﾨﾫ￥ﾴﾀￆﾾ￢ﾲﾉ￡ﾁﾁ￥ﾁﾀ￦ﾩﾞ￡ﾀﾀ￡ﾽﾸ￢ﾵﾙ￦ﾩﾠ  216
0xad8186f94200  \Windows\System32\en-US\combase.dll.mui 216
0xad8186f94390  \Windows\System32\sxs.dll       216
0xad8186f94840  \$Directory     216
0xad8186f949d0  \$Directory     216
0xad8186f94cf0  \Windows\System32\en-GB\user32.dll.mui  216
0xad8186f951a0  \Windows\System32\PeerDistCleaner.dll   216
0xad8186f954c0  \Windows\System32\CatRoot\{F750E6C3-38EE-11D1-85E5-00C04FC295EE}\Microsoft-Windows-Client-Desktop-Required-Package0512~31bf3856ad364e35~amd64~~10.0.19041.2006.cat      216
0xad8186f95970  \InitShutdown   216
0xad8186f95b00  \InitShutdown   216
0xad8186f95e20  \Windows\System32\mfsvr.dll     216
0xad8186f962d0  \Windows\System32\lsass.exe     216
0xad8186f96780  \Windows\System32       216
0xad8186f96910  \Windows\System32\cryptdll.dll  216
0xad8186fc80d0  \$Directory     216
0xad8186fc83f0  \Windows\System32\mswsock.dll   216
0xad8186fc8a30  \Windows\System32\en-GB\lsasrv.dll.mui  216
0xad8186fc8bc0  h￦ﾨﾒ￮ﾈﾀ￡ﾥﾘ￪ﾜﾍ￦ﾨﾓ        216
0xad8186fc8d50  \Windows\System32\dpapi.dll     216
0xad8186fc8ee0          216
0xad8186fc9200  \Windows\System32       216
0xad8186fc9520  \CMApi  216
0xad8186fc99d0  \Windows\System32\netprovfw.dll 216
0xad8186fc9b60  \Windows\System32\wldp.dll      216
0xad8186fca330  \Windows\System32\cryptbase.dll 216
0xad8186fca4c0  \Windows\System32\kerberos.dll  216
0xad8186fca650  \Windows\System32\msv1_0.dll    216
0xad8186fca7e0  \Windows\System32\NtlmShared.dll        216
0xad8186fca970  \Windows\debug\PASSWD.LOG       216
0xad8186fcab00  \Windows\System32\cryptsp.dll   216
0xad8186fcac90  \Windows\System32\negoexts.dll  216
0xad8186fcae20  \Windows\System32\KerbClientShared.dll  216
0xad8186fcb140  \Windows\System32\msprivs.dll   216
0xad8186fcb460  \Windows\System32\netutils.dll  216
0xad8186fcb5f0  \Windows\System32\TSpkg.dll     216
0xad8186fcb780  \Windows\System32\logoncli.dll  216
0xad8186fcb910  \Windows\System32\dnsapi.dll    216
0xad8186fcbaa0  \Windows\System32\netlogon.dll  216
0xad8186fcbc30  \Windows\System32\gmsaclient.dll        216
0xad8186fcbdc0  \Windows\System32\IPHLPAPI.DLL  216
0xad8186fd8270  \Windows\System32\cloudAP.dll   216
0xad8186fd8400  \Windows\System32\msvcp110_win.dll      216
0xad8186fd8590  \$Directory     216
0xad8186fd8720  \$Directory     216
0xad8186fd8a40  \Windows\System32\wkscli.dll    216
0xad8186fd8bd0  \Windows\System32\wdigest.dll   216
0xad8186fd8d60  \Windows\System32\MapConfiguration.dll  216
0xad8186fd8ef0  \Windows\System32\efslsaext.dll 216
0xad8186fd9080  \Windows\System32\schannel.dll  216
0xad8186fd9210  \Windows\System32\dpapisrv.dll  216
0xad8186fd93a0  \Windows\System32\rsaenh.dll    216
0xad8186fd9850  \Windows\System32\smartscreen.exe       216
0xad8186fd99e0  \Windows\ServiceState   216
0xad8186fd9b70  \ntsvcs 216
0xad8186fd9d00  \ntsvcs 216
0xad8186fd9e90  \Windows\System32\C_28591.NLS   216
0xad8186fda1b0  \ntsvcs 216
0xad8186fda340  \Windows\System32\sspisrv.dll   216
0xad8186fda660  \$Directory     216
0xad8186fda7f0  \Windows\System32\scesrv.dll    216
0xad8186fda980  \Windows\System32\aadcloudap.dll        216
0xad8186fdab10  \lsass  216
0xad8186fdaca0  \Dev\Query      216
0xad8186fdae30  \Windows\System32\MicrosoftAccountCloudAP.dll   216
0xad8186fdb150  \Windows\System32\pku2u.dll     216
0xad8186fdb2e0  \scerpc 216
0xad8186fdb600  \Windows\System32\ntmarta.dll   216
0xad8186fdb790  \Windows\System32\profext.dll   216
0xad8186fdbc40  \Windows\System32\FirewallAPI.dll       216
0xad8186fdbdd0  \Windows\System32\svchost.exe   216
0xad8186fdc0f0  \Windows\System32\kdcpw.dll     216
0xad8186fdc280  \Windows\System32\umpnpmgr.dll  216
0xad8186fdc410  \Windows\System32\scecli.dll    216
0xad8186fdc5a0  \Windows\System32\en-GB\services.exe.mui        216
0xad8186fdc730  \Windows\System32\authz.dll     216
0xad8186fdca50  \Windows\System32\umpo.dll      216
0xad8186fdcbe0  \scerpc 216
0xad8186fdd3b0  \scerpc 216
0xad8186fdd860  \Windows\System32\fwbase.dll    216
0xad8186fdd9f0  \Windows\System32\slc.dll       216
0xad8186fddd10  \Windows\System32\WUDFPlatform.dll      216
0xad8186fde350  \Windows\System32       216
0xad8186fde4e0  \Windows\System32\sppc.dll      216
0xad8186fde670  \Endpoint       216
0xad8186fde800  \Endpoint       216
0xad8186fde990  \Windows\System32\fontdrvhost.exe       216
0xad8186fdeb20  \Windows\System32       216
0xad8186fdecb0  \Sessions\1\AppContainerNamedObjects\S-1-15-2-95739096-486727260-2033287795-3853587803-1685597119-444378811-2746676523  216
0xad8186fdee40  \Windows\System32\fontdrvhost.exe       216
0xad8186fdf160  \Windows\System32\umpoext.dll   216
0xad8186fdf2f0  \Sessions\0\AppContainerNamedObjects\S-1-15-2-95739096-486727260-2033287795-3853587803-1685597119-444378811-2746676523  216
0xad8186fdf480  \Windows\System32\dxgi.dll      216
0xad8186fdfac0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT      216
0xad8186fdfde0  \Windows\System32\tdh.dll       216
0xad818762c0e0  \Windows\System32\windows.storage.dll   216
0xad818762c400  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT.LOG1 216
0xad818762c720  \$Directory     216
0xad818762c8b0  \CMNotify       216
0xad818762ca40  \$Directory     216
0xad818762cbd0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM.blf 216
0xad818762cd60  \Windows\Fonts\vgasys.fon       216
0xad818762d210  \Windows\System32       216
0xad818762d530  \$Directory     216
0xad818762d6c0  \Windows\System32\hid.dll       216
0xad818762d850  \CMNotify       216
0xad818762d9e0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000001.regtrans-ms    216
0xad818762db70  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818762de90  \Windows\System32\SleepStudy\UserNotPresentSession.etl  216
0xad818762e1b0  \CMApi  216
0xad818762e340  \Device\HarddiskVolume3\Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM      216
0xad818762e4d0  \Windows\System32\gpapi.dll     216
0xad818762e660  \Windows\System32\rpcss.dll     216
0xad818762e7f0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT.LOG2 216
0xad818762eb10  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000002.regtrans-ms    216
0xad818762ee30  \CMNotify       216
0xad818762f470  \Endpoint       216
0xad818762fab0  \Endpoint       216
0xad818762fc40  \Device\HarddiskVolume3\Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM      216
0xad818762fdd0  \Windows\System32       216
0xad81876300f0  \$Directory     216
0xad8187630410  \epmapper       216
0xad81876305a0  \Winsock2\CatalogChangeListener-3b8-0   216
0xad81876308c0  \epmapper       216
0xad8187630a50  \Endpoint       216
0xad8187630be0  \Windows\System32\en-US\mswsock.dll.mui 216
0xad8187630d70  \Windows\Fonts\micross.ttf      216
0xad8187631220  \Endpoint       216
0xad81876313b0  \Windows\System32\notepad.exe   216
0xad8187631860  \epmapper       216
0xad81876319f0  \Windows\System32\wiatrace.dll  216
0xad8187631b80  \Windows\System32\RpcEpMap.dll  216
0xad8187631d10  \Windows\System32\RpcRtRemote.dll       216
0xad8187631ea0  \Winsock2\CatalogChangeListener-2b8-0   216
0xad81876321c0  \Endpoint       216
0xad8187632350  \Windows\System32\svchost.exe   216
0xad81876324e0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\ThumbCacheToDele 216
0xad8187632670  \Endpoint       216
0xad8187632800  \Endpoint       216
0xad8187632990  \Winsock2\CatalogChangeListener-228-0   216
0xad8187632b20  \Windows\System32\dwmapi.dll    216
0xad8187632cb0  \Endpoint       216
0xad8187632e40  \Windows\System32\kernel.appcore.dll    216
0xad8187633160  \Windows\System32\lsm.dll       216
0xad81876332f0  \Endpoint       216
0xad8187633480  \Endpoint       216
0xad8187633610  \Endpoint       216
0xad81876337a0  \Endpoint       216
0xad8187633930  \Windows\Fonts\marlett.ttf      216
0xad8187633ac0  \Windows\System32\psmsrv.dll    216
0xad8187633c50  \Endpoint       216
0xad818768a500  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.0.regtrans-ms      216
0xad818768a7e0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.1.regtrans-ms      216
0xad818768aac0  \Device\HarddiskVolume3\Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR     216
0xad818768b080  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.blf        216
0xad818768b7b0  \Windows\ServiceProfiles\NetworkService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.2.regtrans-ms      216
0xad8187691c50  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.blf  216
0xad8187692940  $       216
0xad8187692ab0  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.1.regtrans-ms        216
0xad8187693d60  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e87-18c4-11ea-a811-000d3aa4692b}.TxR.0.regtrans-ms        216
0xad8187693ed0  \$PrepareToShrinkFileSize       216
0xad8187694bc0  \Windows\System32\drivers\cldflt.sys    216
0xad8187695460  \Windows\System32\drivers\wcifs.sys     216
0xad81876965a0  \Windows\System32\drivers\luafv.sys     216
0xad81876969f0  \$Directory     216
0xad81876976e0  \Windows\System32\drivers\storqosflt.sys        216
0xad81876979c0  \Windows\System32\drivers\bindflt.sys   216
0xad81876b2270  \Windows\System32\apphelp.dll   216
0xad81876b2590  \Windows\System32\rmclient.dll  216
0xad81876b2720  \Windows\System32\sysntfy.dll   216
0xad81876b2a40  \Windows\System32\dwminit.dll   216
0xad81876b2bd0  \LSM_API_service        216
0xad81876b2d60  \Windows\System32\ResourcePolicyClient.dll      216
0xad81876b3080  \LSM_API_service        216
0xad81876b3210  \Windows\System32\wshhyperv.dll 216
0xad81876b33a0  \Windows\System32\UXInit.dll    216
0xad81876b3530  \Windows\System32\uxtheme.dll   216
0xad81876b36c0  \Windows\System32\dwm.exe       216
0xad81876b3850  \LSM_API_service        216
0xad81876b39e0  \Windows\SystemResources\SndVolSSO.dll.mun      216
0xad81876b3b70  \Windows\System32\wer.dll       216
0xad81876b3d00  \Winsock2\CatalogChangeListener-338-0   216
0xad81876b3e90  \CMNotify       216
0xad81876b41b0  \Windows\Resources\Themes\aero\aero.msstyles    216
0xad81876b4340  \Windows\System32\PsmServiceExtHost.dll 216
0xad81876b44d0  \Windows\System32\bisrv.dll     216
0xad81876b4660  \Endpoint       216
0xad81876b52e0  \Windows\System32\dwmcore.dll   216
0xad81876b5600  \Windows\System32\dcomp.dll     216
0xad81876b5790  \Windows\System32       216
0xad81876b5920  \Windows\System32\xmllite.dll   216
0xad81876b5ab0  \Windows\System32\uDWM.dll      216
0xad81876b5c40  \Windows\System32\CoreUIComponents.dll  216
0xad81876b5dd0  \$Directory     216
0xad81876b60f0  \Windows\System32\embeddedmodesvcapi.dll        216
0xad81876b6280  \Windows\Registration\R000000000006.clb 216
0xad81876b6410  \$Directory     216
0xad81876b65a0  \Windows\System32\dwmredir.dll  216
0xad81876b68c0  \Windows\System32\SystemEventsBrokerServer.dll  216
0xad81876b6a50  \Windows\System32\d3d11.dll     216
0xad81876b6be0  \Windows\System32\dsreg.dll     216
0xad81876b6d70  \Windows\System32\BrokerLib.dll 216
0xad81876b7090  \Windows\System32\ResourcePolicyServer.dll      216
0xad81876b7220  \Windows\System32\d2d1.dll      216
0xad81876b73b0  \Windows\System32\wtsapi32.dll  216
0xad81876b76d0  \Windows\System32\CoreMessaging.dll     216
0xad81876b7860  \Windows\Registration\R000000000006.clb 216
0xad81876b79f0  \Windows\System32\D3DCompiler_47.dll    216
0xad81876b7d10  \Windows\System32\WinTypes.dll  216
0xad81876b7ea0  \Windows\System32\en-GB\dwm.exe.mui     216
0xad81876b81c0  \Windows\System32\dab.dll       216
0xad81876b8350  \Windows\System32\dabapi.dll    216
0xad81876b84e0  \$Directory     216
0xad81876b8800  \Windows\System32\samlib.dll    216
0xad81876b8990  \Windows\System32\svchost.exe   216
0xad81876b8b20  \CMNotify       216
0xad81876b8cb0  \Windows\System32\config\BBI    216
0xad81876b8e40  \Windows\System32\gpsvc.dll     216
0xad81876b9160  \Windows\System32       216
0xad81876b92f0  \CMNotify       216
0xad81876b9480  \Windows\System32\config\BBI.LOG1       216
0xad81876b9610  \Windows\System32\config\BBI.LOG2       216
0xad81876b97a0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad81876b9930  \CMNotify       216
0xad81876b9ac0  \CMNotify       216
0xad81876b9c50  \Windows\ServiceProfiles\LocalService\NTUSER.DAT        216
0xad81876b9de0  \Windows\System32\propsys.dll   216
0xad818774e0e0  \Windows\System32\TimeBrokerServer.dll  216
0xad818774e270  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818774e400  \$Directory     216
0xad818774e590  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818774e720  \Windows\System32\ncbservice.dll        216
0xad818774e8b0  \Windows\Registration\R000000000006.clb 216
0xad818774ea40  \Windows\System32\modernexecserver.dll  216
0xad818774ebd0  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000001.regtrans-ms      216
0xad818774ed60  \Device\HarddiskVolume3\Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM        216
0xad818774f080  \Windows\System32       216
0xad818774f210  \Device\HarddiskVolume3\Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM        216
0xad818774f530  \Windows\System32\svchost.exe   216
0xad818774f850  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000002.regtrans-ms      216
0xad818774f9e0  \Windows\System32\taskschd.dll  216
0xad818774fb70  \Windows\System32\lmhsvc.dll    216
0xad818774fd00  \Windows\System32\usermgrcli.dll        216
0xad818774fe90  \Windows\System32\dsrole.dll    216
0xad8187750340  \Windows\System32       216
0xad81877504d0  \Windows\ServiceProfiles\LocalService\NTUSER.DAT.LOG2   216
0xad8187750660  \Windows\ServiceProfiles\LocalService\NTUSER.DAT.LOG1   216
0xad8187750980  \Windows\System32\SystemEventsBrokerClient.dll  216
0xad8187750b10  \Windows\System32\nlaapi.dll    216
0xad8187750e30  \Windows\System32\svchost.exe   216
0xad8187751150  \Windows\ServiceProfiles\LocalService\NTUSER.DAT{53b39e88-18c4-11ea-a811-000d3aa4692b}.TM.blf   216
0xad81877512e0  \$Directory     216
0xad8187751470  \CMNotify       216
0xad8187751790  \CMNotify       216
0xad8187751920  \CMNotify       216
0xad8187751ab0  \CMNotify       216
0xad8187751c40  \CMNotify       216
0xad8187751dd0  \CMNotify       216
0xad81877520f0  \CMNotify       216
0xad8187752280  \CMNotify       216
0xad8187752410  \CMNotify       216
0xad81877525a0  \CMNotify       216
0xad8187752730  \Windows\System32\schedsvc.dll  216
0xad81877528c0  \CMNotify       216
0xad8187752a50  \CMNotify       216
0xad8187752be0  \CMNotify       216
0xad8187752d70  \CMNotify       216
0xad8187753090  \CMNotify       216
0xad8187753220  \CMNotify       216
0xad81877533b0  \CMNotify       216
0xad8187753540  \CMNotify       216
0xad81877536d0  \CMNotify       216
0xad8187753860  \CMNotify       216
0xad81877539f0  \Windows\System32\httpprxc.dll  216
0xad8187753b80  \CMNotify       216
0xad8187753d10  \CMNotify       216
0xad8187753ea0  \CMNotify       216
0xad81877541c0  \CMNotify       216
0xad8187754350  \CMNotify       216
0xad81877544e0  \CMNotify       216
0xad8187754800  \Windows\System32\dbghelp.dll   216
0xad8187754b20  \CMNotify       216
0xad8187754cb0  \$Directory     216
0xad8187754e40  \CMApi  216
0xad8187755160  \CMNotify       216
0xad81877552f0  \$Directory     216
0xad81877557a0  \CMNotify       216
0xad8187755ac0  \Windows\System32\winevt\Logs\Microsoft-Windows-MUI%4Operational.evtx   216
0xad8187755de0          216
0xad81877f80e0  \Windows\SysWOW64\directmanipulation.dll        216
0xad81877f8270  \$Directory     216
0xad81877f8590  \Windows\Microsoft.NET\assembly\GAC_MSIL\System.Core\v4.0_4.0.0.0__b77a5c561934e089\System.Core.dll     216
0xad81877f8bd0  \Windows\System32\PortableDeviceApi.dll 216
0xad81877f8d60  \Windows\System32\sysmain.dll   216
0xad81877f9080  ￯ﾌﾕ￤ﾥﾽ￤ﾠﾌ￨ﾺﾋ￈ﾀ        216
0xad81877f9210  \Windows\System32\svchost.exe   216
0xad81877f93a0  ￯﾿ﾁ￫ﾄﾕ￤ﾥﾲ￨ﾐﾌ￧ﾗﾀ￤ﾠﾵ￧ﾾﾃP￨ﾭﾈ￭ﾂﾇ      216
0xad81877f96c0  ￨ﾺﾠ￡ﾅﾄ￫ﾺﾅ￯﾿﾿￫ﾨﾨ￡ﾊﾊ￫ﾺﾅ￯﾿﾿￨ﾺﾰ￡ﾅﾄ￫ﾺﾅ￯﾿﾿￫ﾩﾀ￡ﾊﾊ￫ﾺﾅ￯﾿﾿      216
0xad81877f9850  \Windows\System32\profsvc.dll   216
0xad81877f99e0  \Windows\System32\SearchFilterHost.exe  216
0xad81877f9b70  \Windows\System32\ubpm.dll      216
0xad81877f9d00  \Windows\Registration\R000000000006.clb 216
0xad81877f9e90  \Windows\Microsoft.NET\Framework\v4.0.30319\diasymreader.dll    216
0xad81877fa340  \Windows\System32\cryptngc.dll  216
0xad81877fa4d0  \Windows\System32\bi.dll        216
0xad81877fa660  \CMApi  216
0xad81877fa7f0  \Windows\System32\BCP47Langs.dll        216
0xad81877fa980  \Windows\System32\wevtsvc.dll   216
0xad81877fab10  \Windows\System32       216
0xad81877faca0  \Endpoint       216
0xad81877fae30  \Windows\Registration\R000000000006.clb 216
0xad81877fb150  \Windows\System32\netprofm.dll  216
0xad81877fb2e0  \Windows\System32\winevt\Logs\Windows PowerShell.evtx   216
0xad81877fb470  \Windows\System32\AudioSes.dll  216
0xad81877fb790  \Windows\System32\wmiclnt.dll   216
0xad81877fbdd0  \Windows\System32\BCP47mrm.dll  216
0xad81877fc410  \Windows\System32\themeservice.dll      216
0xad81877fc5a0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad81877fc730  \Windows\System32\usermgr.dll   216
0xad81877fc8c0  \Windows\System32\wevtapi.dll   216
0xad81877fcbe0  \Windows\SysWOW64\MsSpellCheckingFacility.dll   216
0xad81877fcd70  \Windows\System32\profsvcext.dll        216
0xad81877fd090  \$Directory     216
0xad81877fd220  \Windows\System32\en-US\d2d1.dll.mui    216
0xad81877fd540  \$Directory     216
0xad81877fd860  \Windows\System32\es.dll        216
0xad81877fdd10  s       216
0xad81877fe1c0  \Windows\Microsoft.NET\Framework\v4.0.30319\clrjit.dll  216
0xad81877fe4e0  \CMApi  216
0xad81877fe670  \Windows\System32\nsisvc.dll    216
0xad81877fe990  \eventlog       216
0xad81877feb20  \Winsock2\CatalogChangeListener-3f4-0   216
0xad81877fecb0  \Endpoint       216
0xad81877fee40  \eventlog       216
0xad81877ff2f0  \CMApi  216
0xad81877ff480  \$Directory     216
0xad81877ff610  \Windows\System32\AudioEndpointBuilder.dll      216
0xad81877ff7a0  \eventlog       216
0xad81877ff930  \Windows\System32\FntCache.dll  216
0xad81877ffac0  \Windows\System32       216
0xad81877ffc50  \Endpoint       216
0xad81877ffde0  \Windows\System32\dhcpcore.dll  216
0xad818782f8e0  \$PrepareToShrinkFileSize       216
0xad81878302f0  \$PrepareToShrinkFileSize       216
0xad8187846100  \Endpoint       216
0xad8187846290  \Endpoint       216
0xad8187846420  \$Directory     216
0xad81878465b0  \Windows\System32\policymanager.dll     216
0xad8187846740  \Windows\System32\taskcomp.dll  216
0xad81878468d0  \Windows\System32\Sens.dll      216
0xad8187846bf0  \Windows\System32\dwmghost.dll  216
0xad8187846d80  \Windows\System32\AppXDeploymentClient.dll      216
0xad81878470a0  \atsvc  216
0xad81878473c0  \$Directory     216
0xad8187847550  \Windows\System32\globinputhost.dll     216
0xad8187847a00  \atsvc  216
0xad8187847b90  \Windows\Tasks  216
0xad8187847d20  \atsvc  216
0xad8187847eb0  \Windows\System32\wincorlib.dll 216
0xad81878481d0  \Windows\System32\MMDevAPI.dll  216
0xad81878484f0  \$Directory     216
0xad8187848680  \Windows\System32\audiosrv.dll  216
0xad8187848810  \$Directory     216
0xad81878489a0  \Windows\System32\d3d10warp.dll 216
0xad8187848b30  \Windows\System32\dhcpcore6.dll 216
0xad8187848cc0  \Windows\System32\FontProvider.dll      216
0xad8187848e50  \Windows\System32\en-US\AudioEndpointBuilder.dll.mui    216
0xad8187849170  \Windows\System32\svchost.exe   216
0xad8187849300  \Windows\System32       216
0xad8187849490  \Windows\System32       216
0xad81878497b0  \Windows\System32\capauthz.dll  216
0xad8187849940  \emicintopo     216
0xad8187849ad0  \CMNotify       216
0xad8187849c60  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad8187849df0  \Windows\Fonts  216
0xad818784a2a0  \Windows\System32\svchost.exe   216
0xad818784a5c0  \Windows\ServiceProfiles\LocalService\AppData\Local\FontCache\~FontCache-FontFace.dat   216
0xad818784a750  \Windows\System32\UserMgrProxy.dll      216
0xad818784a8e0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818784aa70  ￭ﾎﾄ￯﾿ﾭ￐ﾀ￈ﾁ   216
0xad818784ac00  \Windows\System32\nlasvc.dll    216
0xad818784ad90  \Windows\System32\winevt\Logs\System.evtx       216
0xad818784b0b0  \Windows\System32\CSystemEventsBrokerClient.dll 216
0xad818784b240  \Windows\System32\vm3dum64_loader.dll   216
0xad818784b3d0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818784b6f0  \CMNotify       216
0xad818784b880  \$Directory     216
0xad818784ba10  \Endpoint       216
0xad818784bba0          216
0xad818784bd30  \elineouttopo   216
0xad818784c1e0  \CMApi  216
0xad818784c370  \Windows\System32\winnsi.dll    216
0xad818784c500  ￃﾼ       216
0xad818784c690  \SwDevice       216
0xad818784c820  \CMNotify       216
0xad818784c9b0  \SwDevice       216
0xad818784cb40  \Windows\System32\WPTaskScheduler.dll   216
0xad818784ccd0  \Windows\System32       216
0xad818784ce60  ￨ﾤﾁ￣ﾌﾖ￣ﾯﾒ￠﾿ﾁ￬ﾊﾔ￥ﾚﾉ￥ﾼﾐ￬ﾚﾋ￥ﾭﾞ￮ﾖﾋ￬ﾉﾝ
                                    ￯ﾾﾃ￠ﾼﾇ￤ﾆﾇ￢ﾝﾹ￯ﾼﾀ￫ﾴﾤ￣ﾒﾴ￦ﾹﾑ￮ﾾﾃ￧ﾐﾃ￨ﾌﾎￏﾯ￨ﾔﾏ￧ﾦﾣ'￤ﾾﾍ￮ﾬﾄ￫ﾦﾫ216
0xad818784d180  \Windows\System32\dhcpcsvc.dll  216
0xad818784d310  \elineouttopo   216
0xad818784d4a0  \$PrepareToShrinkFileSize       216
0xad818784d630  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818784d950  \Dev\Query      216
0xad818784dae0  \Windows\System32\ncsi.dll      216
0xad818784dc70  \Windows\System32\svchost.exe   216
0xad818784de00  ￢ﾳﾠ￤ﾹﾝ￧﾿ﾺ   216
0xad818784e120  \emicintopo     216
0xad818784e2b0  \Windows\System32\dnsrslvr.dll  216
0xad818784e440  \CMNotify       216
0xad818784e5d0  \CMNotify       216
0xad818784e760  \Dev\Query      216
0xad818784e8f0  \Windows\System32\dhcpcsvc6.dll 216
0xad818784ea80  \SwDevice       216
0xad818784eda0  \Windows\System32\en-US\MMDevAPI.dll.mui        216
0xad818784f0c0  \Windows\System32\avrt.dll      216
0xad818784f3e0  \CMNotify       216
0xad818784f570  \Windows\System32\MrmCoreR.dll  216
0xad818784f890  \Windows\System32\winevt\Logs\Security.evtx     216
0xad818784fa20  \Winsock2\CatalogChangeListener-1c0-0   216
0xad8187850380  \Windows\System32\netprofmsvc.dll       216
0xad8187850510  \Windows\System32\ninput.dll    216
0xad8187850830  \Windows\System32\ssdpapi.dll   216
0xad81878509c0  \Windows\System32\winevt\Logs\Internet Explorer.evtx    216
0xad8187850b50  \Windows\System32\tbs.dll       216
0xad8187850ce0  \Windows\System32\winevt\Logs\Key Management Service.evtx       216
0xad8187850e70  \Windows\System32\netjoin.dll   216
0xad81878517d0  \Windows\System32\winevt\Logs\Microsoft-Windows-AppModel-Runtime%4Admin.evtx    216
0xad8187851af0  ￯ﾢﾋ￯ﾾﾅ￪ﾹﾹ￧ﾇﾩ￢ﾊﾈ￨ﾬﾀ￮ﾣﾎ￨ﾨﾮ￪ﾛﾫ￯ﾾﾋ￨ﾭﾕ￥ﾇﾬ￥ﾙﾑ￤ﾖﾍ￬ﾛ﾿￯ﾽﾅ￥ﾀﾀ￧ﾗ﾿￨ﾴﾌ￯ﾡﾅ￧ﾗ﾿￥ﾀﾈ   216
0xad8187852130  \Windows\System32\AudioSrvPolicyManager.dll     216
0xad8187852450  \Windows\System32\winevt\Logs\HardwareEvents.evtx       216
0xad81878525e0  \Windows\System32\ISM.dll       216
0xad8187852900  \Endpoint       216
0xad8187852a90  \Endpoint       216
0xad8187852db0  ￪ﾟﾠ￤ﾹﾐ￧﾿ﾺ   216
0xad81878533f0  \Windows\System32\winevt\Logs\Setup.evtx        216
0xad81878538a0  ￪ﾙﾐ￤ﾻﾊ￧﾿ﾺ   216
0xad8187853a30  \Windows\System32\en-US\taskhostw.exe.mui       216
0xad8187853ee0  \Windows\System32\winevt\Logs\Microsoft-Windows-User Device Registration%4Admin.evtx    216
0xad8187854200  ￦ﾬﾰ￤ﾹﾃ￧﾿ﾺ  216
0xad8187854390  ￥ﾳﾀ￬ﾸﾵ￣ﾍﾦￓ﾿￯ﾾﾠ￤ﾀﾅ￯ﾼﾴ￢ﾀﾀￗ﾿￯ﾽﾠ￡ﾼﾈ￯ﾌﾇ￯ﾼﾀ￯ﾼﾁ￬ﾨﾄ￠﾿﾿￯ﾡﾣ￡ﾤﾑￜﾀ￈ﾸ￥ﾩﾣ￦ﾼﾨ￢ﾟﾸ￣ﾡﾥ￯ﾱﾚ￯ﾰﾧ￤ﾀﾂ 216
0xad8187854520  \Windows\System32\svchost.exe   216
0xad81878546b0  \Windows\System32       216
0xad8187854840  ￋ﾿￧ﾇﾰ￩ﾕﾅ￦ﾁﾅￗ﾿ￗﾽ￯ﾼﾉ￢ﾀﾁ￡ﾣ﾿￢ﾓﾽ￥ﾻﾮ￫ﾭﾑ￢ﾣ﾿￦ﾁﾞￇﾽￕﾅ?￦ﾁﾢ￡ﾥﾁ￠ﾠﾀￂﾸ￢ﾡﾷ￦ﾉﾈ￤ﾴﾀ￠ﾸﾨ￠ﾡﾤ￦ﾰﾖ  216
0xad8187854e80  ￬ﾼﾠ￤ﾹﾟ￧﾿ﾺ  216
0xad81878551a0  ￯ﾶﾠ￤ﾺﾍ￧﾿ﾺ   216
0xad8187855330  ￪ﾁﾡ<￬ﾡﾴ￣ﾤﾧ￯ﾴﾀ￐ﾧ￥ﾷﾚ￫ﾧﾚￕﾢ18￯﾿ﾽ￢ﾁﾝz￡ﾸﾰ￯ﾼﾃ￦ﾀﾝ￤ﾶﾓ￥ﾧﾺ￯﾿ﾽￔﾀￄﾶA￣ﾴﾞ￦ﾓﾾ￠ﾳ﾿￡ﾹﾢ￪ﾼﾁ￘ﾻ￤ﾇ﾿￯ﾽﾀ   216
0xad8187855970  \Windows\Registration\R000000000006.clb 216
0xad8187855e20  \Windows\System32\winevt\Logs\Microsoft-Windows-WinINet-Config%4ProxyConfigChanged.evtx 216
0xad81879e8250  \$NonCachedIo   216
0xad81879e97e0  \$PrepareToShrinkFileSize       216
0xad81879ea360  \Windows\System32\drivers\lltdio.sys    216
0xad81879ec5e0  \Windows\System32\drivers\rspndr.sys    216
0xad81879ed160  ￤ﾡﾮ￦ﾸﾣh￯﾿ﾽ￦ﾄﾥ￢ﾍﾈￇﾉ￪ﾴﾁ￩ﾮﾲ￡ﾨﾯ￨ﾃﾀ￯ﾽﾕ￯ﾴﾁ￨ﾀﾂ￢ﾗ﾿￯ﾼﾡ￯ﾴﾇ￤ﾀﾀￛ﾿￯ﾷﾽ  216
0xad81879ee580  \Windows\System32\drivers\http.sys      216
0xad81879f03b0  \Windows\System32\drivers\msquic.sys    216
0xad81879f1ab0  \Windows\System32\drivers\bowser.sys    216
0xad81879f2070  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿    216
0xad81879f27a0  \Windows\System32\drivers\mrxsmb.sys    216
0xad81879f5430  \Windows\System32\drivers\mrxsmb20.sys  216
0xad8187a62100  \Windows\System32\WindowManagementAPI.dll       216
0xad8187a62290  \emicintopo     216
0xad8187a62420  \CMNotify       216
0xad8187a625b0  \elineoutwave   216
0xad8187a62740  \Windows\System32\en-GB\shell32.dll.mui 216
0xad8187a628d0  \CMNotify       216
0xad8187a62bf0  \Sessions\1\AppContainerNamedObjects\S-1-15-2-2246530975-808720366-1776470054-230329187-4153223113-3550430174-4193313734        216
0xad8187a62d80  \Windows\System32\twinapi.appcore.dll   216
0xad8187a630a0  \Windows\System32\en-US\AudioSrv.dll.mui        216
0xad8187a633c0  \Windows\System32\InputHost.dll 216
0xad8187a63550  \CMNotify       216
0xad8187a636e0  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\SearchApp.exe        216
0xad8187a63870  \elineouttopo   216
0xad8187a63a00  \Windows\System32\winhttp.dll   216
0xad8187a63b90  \CMNotify       216
0xad8187a63d20  \Windows\System32\winevt\Logs\Microsoft-Windows-Windows Firewall With Advanced Security%4Firewall.evtx  216
0xad8187a63eb0  \emicinwave     216
0xad8187a641d0  \Windows\System32\TextInputFramework.dll        216
0xad8187a64360  \Windows\System32\FWPUCLNT.DLL  216
0xad8187a644f0  \CMNotify       216
0xad8187a64810  \Windows\System32\en-GB\netprofmsvc.dll.mui     216
0xad8187a649a0  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-LocalSessionManager%4Admin.evtx        216
0xad8187a64cc0  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-Boot%4Operational.evtx   216
0xad8187a64e50  \Windows\System32\en-GB\StartTileData.dll.mui   216
0xad8187a65170  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-LocalSessionManager%4Operational.evtx  216
0xad8187a65300  \Windows\System32\HrtfApo.dll   216
0xad8187a65490  \Windows\System32\urlmon.dll    216
0xad8187a657b0  \Windows\System32\lfsvc.dll     216
0xad8187a65940  \Windows\System32\drivers\etc   216
0xad8187a662a0  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ 216
0xad8187a66750  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\resources.pri     216
0xad8187a668e0  \Windows\System32       216
0xad8187a66a70  \$Directory     216
0xad8187a673d0  \Windows\System32\nrpsrv.dll    216
0xad8187a676f0  \Windows\servicing\Packages\Microsoft-Windows-Printing-XpsDocumentWriter-Opt-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum      216
0xad8187a67880  \Windows\System32\spoolsv.exe   216
0xad8187a67ba0  \Windows\System32\Windows.Media.Devices.dll     216
0xad8187a67d30  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c     216
0xad8187a681e0  \Windows\System32\winevt\Logs\Microsoft-Windows-SmartCard-TPM-VCard-Module%4Operational.evtx    216
0xad8187a68370  ￯ﾪﾨ￩﾿ﾢ￮ﾴﾛ￯ﾽﾘ￯﾿﾿￦ﾭﾮ ￤ﾜﾢ￯ﾙﾍ￬ﾌﾰￇﾘ       216
0xad8187a68820  \Windows\System32\WindowsCodecs.dll     216
0xad8187a689b0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8187a68b40  \Windows\System32\winevt\Logs\Microsoft-Windows-HotspotAuth%4Operational.evtx   216
0xad8187a68e60  \Windows\System32\shsvcs.dll    216
0xad8187a69180  \Windows\System32       216
0xad8187a69310  \Windows\Registration\R000000000006.clb 216
0xad8187a694a0  \Windows\System32\wkssvc.dll    216
0xad8187a69630  ￣ﾬﾀ￪ﾱﾬ￫ﾽﾬ￥ﾐﾃ￣ﾠﾛ      216
0xad8187a697c0  ￣ﾠﾯ￦ﾴﾂ￪ﾳ﾿￣ﾀﾃ￣ﾛ﾿ￂ﾿￢ﾱﾸￎﾭ￢ﾰﾰ  216
0xad8187a69ae0  \Windows\System32\CompPkgSup.dll        216
0xad8187a6a440  \Windows\System32\winevt\Logs\Microsoft-Windows-NetworkProfile%4Operational.evtx        216
0xad8187a6a5d0  ￬ﾸﾁￅ﾿￩ﾂﾝￎﾬ￩ﾁﾫￅ﾿￦ﾁﾘ￦ﾁﾕ￧ﾭﾚ￡ﾍﾸ￧ﾽﾔ￣ﾤﾓ￮ﾠﾂ￡ﾦﾻￅ﾿￧ﾦﾄ￩ﾩﾪ￪ﾱﾼ￨ﾀﾃ￫ﾽﾼ￯﾿ﾽￂﾸ￫ﾾﾾ￥ﾤﾀ 216
0xad8187a6a8f0  \Windows\System32\svchost.exe   216
0xad8187a6aa80  \Windows\System32\StateRepository.Core.dll      216
0xad8187a6ada0  \Windows\System32\fveapi.dll    216
0xad8187a6b250  \Windows\System32\Windows.Devices.Radios.dll    216
0xad8187a6b3e0  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ 216
0xad8187a6b570  \Windows\System32\winevt\Logs\Microsoft-Windows-NCSI%4Operational.evtx  216
0xad8187a6b700  \Endpoint       216
0xad8187a6bed0  \Endpoint       216
0xad8187a6c1f0  \Endpoint       216
0xad8187a6c380  \Endpoint       216
0xad8187a6c510  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-WHEA%4Operational.evtx   216
0xad8187a6c6a0  \Windows\Fonts\consola.ttf      216
0xad8187a6c830  \Windows\System32\en-GB\svchost.exe.mui 216
0xad8187a6c9c0  \Windows\System32\OnDemandConnRouteHelper.dll   216
0xad8187a6ce70  \Windows\System32\dsparse.dll   216
0xad8187a6d190  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-ShimEngine%4Operational.evtx     216
0xad8187a6d640  \spoolss        216
0xad8187a6d7d0  \Windows\System32\Windows.StateRepository.dll   216
0xad8187a6dc80  \spoolss        216
0xad8187a6de10  \Winsock2\CatalogChangeListener-730-0   216
0xad8187a6e2c0  \Windows\System32\svchost.exe   216
0xad8187a6e450  \Windows\System32       216
0xad8187a6e770  \spoolss        216
0xad8187a6ec20  \Windows\System32\crypttpmeksvc.dll     216
0xad8187a6f580  \Windows\System32       216
0xad8187a6f710  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\SkypeApp.exe        216
0xad8187a6f8a0  \Windows\System32\en-US\bfe.dll.mui     216
0xad8187a6fa30  \Windows\System32\winevt\Logs\Microsoft-Windows-Wcmsvc%4Operational.evtx        216
0xad8187a6fbc0  \wkssvc 216
0xad8187a6fee0  \Windows\System32\npmproxy.dll  216
0xad8187a70b60  \ProgramData\Microsoft\Windows\Caches\cversions.2.db    216
0xad8187a70cf0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Nurturing\campaign_history-journal 216
0xad8187a711a0  ￥ﾪﾀ      216
0xad8187a71330  \Windows\Registration\R000000000006.clb 216
0xad8187a714c0  \Windows\System32\computenetwork.dll    216
0xad8187a71650  \Windows\Registration\R000000000006.clb 216
0xad8187a71970  \Windows\System32\diagtrack.dll 216
0xad8187a71b00  \$Directory     216
0xad8187a71e20  \$Directory     216
0xad8187bcc100  \Windows\System32\wfapigp.dll   216
0xad8187bcc290  \Dev\Query      216
0xad8187bcc420  \Dev\Query      216
0xad8187bcc5b0  \Dev\Query      216
0xad8187bcc740  \Program Files\AccessData\FTK Imager\adefs.dll  216
0xad8187bcc8d0  ￧﾿ﾀￃﾟ￬ﾱﾓ
                     ￬ﾀﾀ￠ﾽﾑ￡ﾵﾓ￭ﾁﾌ￣ﾱﾐ   216
0xad8187bcca60  \Dev\Query      216
0xad8187bccbf0  \Dev\Query      216
0xad8187bccd80  \Windows\System32\cabinet.dll   216
0xad8187bcd230  ￩ﾺﾞￂ﾿￯ﾠﾙ￦ﾨﾀ￪ﾕﾐ￡ﾌﾃ￪ﾰﾕ￮ﾜﾃ￯ﾬﾔ    216
0xad8187bcd3c0  \Dev\Query      216
0xad8187bcd550  \CMNotify       216
0xad8187bcd6e0  \Windows\System32\winevt\Logs\Microsoft-Windows-Storage-Storport%4Health.evtx   216
0xad8187bcda00  ￦ﾬﾂￎﾬ￫﾿ﾒ￫ﾤﾘ￯ﾤﾀￔﾸ￣﾿ﾢ￤ﾔﾅￂﾹ 216
0xad8187bcdb90  \Dev\Query      216
0xad8187bcdd20  \Windows\SysWOW64\Windows.UI.dll        216
0xad8187bcdeb0  \Dev\Query      216
0xad8187bce1d0  \Dev\Query      216
0xad8187bce360  \Windows\System32\Dism\DismCorePS.dll   216
0xad8187bce4f0  \Windows\System32\storewuauth.dll       216
0xad8187bce680  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_RemoteDesktop 216
0xad8187bce810  \Dev\Query      216
0xad8187bce9a0  \Dev\Query      216
0xad8187bceb30  \Dev\Query      216
0xad8187bcecc0  \Dev\Query      216
0xad8187bcee50  \Dev\Query      216
0xad8187bcf490  \Windows\System32\MPSSVC.dll    216
0xad8187bcf7b0  \Windows\System32\wcmcsp.dll    216
0xad8187bcfc60  \Windows\System32\ProximityCommonPal.dll        216
0xad8187bd0140  ￆﾘ￨ﾞﾽ￪ﾶﾁ￯﾿﾿ￆﾘ￨ﾞﾽ￪ﾶﾁ￯﾿﾿    0
0xad8187bd02a0  \Windows\System32\LanguageOverlayUtil.dll       216
0xad8187bd0430  \Windows\System32\UIAnimation.dll       216
0xad8187bd05c0  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\resources.pri       216
0xad8187bd08e0  \Program Files\VMware\VMware Tools\icudt44l.dat 216
0xad8187bd0c00  \Program Files\AccessData\FTK Imager\adshattrdefs.dll   216
0xad8187bd0d90  \Windows\System32\en-GB\propsys.dll.mui 216
0xad8187bd10b0  \Windows\System32\winevt\Logs\Microsoft-Windows-Ntfs%4Operational.evtx  216
0xad8187bd1240  \Windows\System32\es.dll        216
0xad8187bd13d0  \Windows\System32\cmintegrator.dll      216
0xad8187bd1560  \Windows\System32\ProximityCommon.dll   216
0xad8187bd16f0  \Windows\Registration\R000000000006.clb 216
0xad8187bd1880  \Windows\System32\wbem\en-US\wmiutils.dll.mui   216
0xad8187bd1a10  \$Directory     216
0xad8187bd1ba0  \Windows\System32\winevt\Logs\Microsoft-Windows-Ntfs%4WHC.evtx  216
0xad8187bd1d30  \Windows\System32\en-GB\propsys.dll.mui 216
0xad8187bd1ec0  \ProgramData\Microsoft\Windows\Caches\{DDF571F2-BE98-426D-8288-1A9A39C3FDA2}.2.ver0x0000000000000001.db 216
0xad8187bd2500  ￥ﾔﾂ￥ﾲﾮb￩ﾰﾉ￤ﾚﾁ￯ﾾﾙ￣ﾫﾞￏﾾ￡ﾫﾹ￯ﾾﾰ￤ﾔﾝ￪ﾹﾒ￦ﾉﾙ￩ﾨﾀￅﾻￓﾹ￯ﾠﾠ￣ﾋ﾿￠ﾯﾴ6￪ﾹﾯ￦ﾉﾚ￩ﾬﾀￅ﾿@￯ﾯﾷ￢ﾨﾂￚﾀ￧ﾶﾐ￯ﾁﾰ￯ﾽﾺ￦ﾰﾅ￦ﾞﾮb￤ﾺﾒￔﾺ￤ﾠﾭ￧ﾽﾡ￯ﾽﾃ￦ﾤﾀ￦ﾂﾮb￤ﾆﾔ￤ﾍﾈ￠ﾩﾣ￧ﾍﾭ￡ﾫﾨ￣ﾕﾁ      216
0xad8187bd2690  \Windows\System32\Dism\DismProv.dll     216
0xad8187bd2820  \CMApi  216
0xad8187bd2b40  \Windows\System32\winevt\Logs\Microsoft-Windows-VolumeSnapshot-Driver%4Operational.evtx 216
0xad8187bd2cd0  \Windows\System32\DispBroker.Desktop.dll        216
0xad8187bd2e60  \CMNotify       216
0xad8187bd3180  \Windows\System32\ProximityServicePal.dll       216
0xad8187bd3310  \Dev\Query      216
0xad8187bd3630  \Windows\System32\winevt\Logs\Microsoft-Windows-CodeIntegrity%4Operational.evtx 216
0xad8187bd3ae0  \Windows\System32\Dism\LogProvider.dll  216
0xad8187bd3c70  \Windows\System32\Dism\FolderProvider.dll       216
0xad8187bd3e00  \$Directory     216
0xad8187bd4120  \Windows\System32\winevt\Logs\Microsoft-Windows-StorageSpaces-Driver%4Operational.evtx  216
0xad8187bd4440  \Windows\System32\winevt\Logs\Microsoft-Windows-Partition%4Diagnostic.evtx      216
0xad8187bd4760  \$Directory     216
0xad8187bd48f0  \Program Files\AccessData\FTK Imager\ADIsoDLL.dll       216
0xad8187bd4a80  \CMApi  216
0xad8187bd5250  \Windows\System32\appinfoext.dll        216
0xad8187bd53e0  \Windows\System32\Windows.UI.Xaml.dll   216
0xad8187bd5700  \$Directory     216
0xad8187bd5890  \Program Files\VMware\VMware Tools\vmtoolsd.exe 216
0xad8187bd5bb0  \Windows\System32\wbem\WMIsvc.dll       216
0xad8187bd5d40  \$Directory     216
0xad8187bd5ed0  \Windows\System32\cryptsvc.dll  216
0xad8187bd61f0  \trkwks 216
0xad8187bd6380  \$Extend\$ObjId 216
0xad8187bd6510  \trkwks 216
0xad8187bd66a0  \CMNotify       216
0xad8187bd6830  \Windows\System32\trkwks.dll    216
0xad8187bd69c0  \System Volume Information\tracking.log 216
0xad8187bd6b50          216
0xad8187bd6ce0  \$Directory     216
0xad8187bd6e70  \Windows\System32\en-GB\svchost.exe.mui 216
0xad8187bd7320  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-StoreMgr%4Operational.evtx       216
0xad8187bd74b0          216
0xad8187bd7640  \$Directory     216
0xad8187bd7960  \trkwks 216
0xad8187bd7af0  \Windows\System32\svchost.exe   216
0xad8187bd7e10  \$Directory     216
0xad8187bd8130  \$Directory     216
0xad8187bd82c0  \Windows\System32\vm3dservice.exe       216
0xad8187bd85e0  \Program Files\VMware\VMware Tools\VMware VGAuth\VGAuthService.exe      216
0xad8187bd8900  \Program Files\VMware\VMware Tools\VMware VGAuth\libssl-1_1-x64.dll     216
0xad8187bd8a90  \$Directory     216
0xad8187bd8db0  \Windows\System32\wbemcomn.dll  216
0xad8187bd90d0  \Program Files\VMware\VMware Tools\intl.dll     216
0xad8187bd9260  \Program Files\VMware\VMware Tools\VMware VGAuth\glib-2.0.dll   216
0xad8187bd93f0  \$Directory     216
0xad8187bd9580  \Windows\System32\vm3dservice.exe       216
0xad8187bd9710  \Windows\System32\CoreShellExtFramework.dll     216
0xad8187bd98a0  \Users\Tammam\AppData\Local\Microsoft\GameDVR\KnownGameList.bin 216
0xad8187bd9a30  \Windows\System32\vcruntime140.dll      216
0xad8187bd9bc0  \CMNotify       216
0xad8187bd9d50  \Windows\System32\en-GB\explorerframe.dll.mui   216
0xad8187bd9ee0  \Windows\System32\netapi32.dll  216
0xad8187bda200  \$Directory     216
0xad8187bda520  \Windows\System32       216
0xad8187bda840  \Windows\System32\cryptcatsvc.dll       216
0xad8187bda9d0  \$Extend\$ObjId:$O:$INDEX_ALLOCATION    216
0xad8187bdab60  \Windows\System32\updatepolicy.dll      216
0xad8187bdacf0  \Windows\System32\winmm.dll     216
0xad8187bdae80  \Windows\System32\coloradapterclient.dll        216
0xad8187bdb1a0  ￧ﾠﾥ￦ﾹﾨ    216
0xad8187bdb330  \Windows\System32       216
0xad8187bdb4c0  \Program Files\VMware\VMware Tools\gmodule-2.0.dll      216
0xad8187bdb970  \Windows\System32\version.dll   216
0xad8187bdbb00  \Program Files\VMware\VMware Tools\plugins\common\hgfsUsability.dll     216
0xad8187bdbc90  \Windows\Media\Windows User Account Control.wav 216
0xad8187bdbe20  \Windows\Registration\R000000000006.clb 216
0xad8189030500  \$Directory     216
0xad8189030670  \$Directory     216
0xad81890307e0  \$Directory     216
0xad8189030950  \$Directory     216
0xad8189031080  \$Directory     216
0xad81890317b0  \Windows\bootstat.dat   216
0xad8189031920  \Windows\System32\drivers\tap0901.sys   216
0xad81890328f0  ￦ﾱﾵ￢ﾀﾵￄﾦ￣ﾃﾑf￯﾿﾿G￫ﾬﾃ￦ﾴﾈ￤ﾼﾄ￯ﾠﾁￃ﾿￯ﾼﾈ￯ﾼﾋ￦ﾧﾢ￦ﾐﾉ￠ﾯ﾿￣ﾓ﾿￯ﾴﾁ￯ﾼﾖ￯ﾼﾗ￯ﾤﾣ￯ﾼﾯ￠ﾼﾋ  216
0xad8189032d40  ￠ﾰﾊ￠ﾯﾽￃ﾿￡ﾰﾼￃﾆ￠ﾬﾽￇ﾿ 216
0xad8189033750  \Windows\System32\DriverStore\FileRepository\compositebus.inf_amd64_7500cffa210c6946\CompositeBus.sys   216
0xad8189033e80  \Windows\System32\smss.exe      216
0xad81891ee660  \$MftMirr       216
0xad81891ef910  \$Extend\$RmMetadata\$TxfLog\$TxfLog.blf        216
0xad81891efd60  \$LogFile       216
0xad81891efed0  \Device\HarddiskVolume3\$Extend\$RmMetadata\$TxfLog\$TxfLog     216
0xad818942a3e0  \Windows\System32\ole32.dll     216
0xad8189604ae0  \Windows\System32\drivers\vmmemctl.sys  216
0xad8189605380  \Windows\System32\drivers\Ndu.sys       216
0xad8189605d90  \Windows\System32\drivers\srvnet.sys    216
0xad8189607600  \Windows\System32\drivers\mmcss.sys     216
0xad81896095a0  \Windows\System32\drivers\tcpipreg.sys  216
0xad818960a850  \Windows\System32\drivers\PEAuth.sys    216
0xad8189616eb0  \Windows\System32\drivers\srv2.sys      216
0xad81896185b0  \$PrepareToShrinkFileSize       216
0xad818961a100  \Windows\System32\drivers\condrv.sys    216
0xad818961d1e0  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTWFP-IPsec Diagnostics.etl  216
0xad818971b100  \Program Files\VMware\VMware Tools\vmtools.dll  216
0xad818971b130  ￫ﾆﾈ￨ﾥﾱ￪ﾶﾁ￯﾿﾿￫ﾆﾈ￨ﾥﾱ￪ﾶﾁ￯﾿﾿  0
0xad818971b290  \CMApi  216
0xad818971b5b0  \CMApi  216
0xad818971b740  \Windows\SysWOW64\twinapi.appcore.dll   216
0xad818971ba60  \Windows\System32\wbem\wbemprox.dll     216
0xad818971bbf0  \Windows\System32\secur32.dll   216
0xad818971bd80  \Windows\System32\spinf.dll     216
0xad818971c230  \Dev\Query      216
0xad818971c3c0  \Dev\Query      216
0xad818971c550  \Windows\System32\FirewallAPI.dll       216
0xad818971c6e0  \Windows\System32\webauthn.dll  216
0xad818971c870  \Windows\System32\dbgcore.dll   216
0xad818971ca00  \MmThread       216
0xad818971cd20  \Program Files\VMware\VMware Tools\glib-2.0.dll 216
0xad818971ceb0  ￤ﾜﾐ￦ﾡﾺ￧﾿ﾺ  216
0xad818971d360  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\ActivationStore.dat.LOG1 216
0xad818971d4f0  \Windows\System32\wdi.dll       216
0xad818971d680  \Windows\System32\iertutil.dll  216
0xad818971d9a0  ￢ﾂﾄ       216
0xad818971db30  \Endpoint       216
0xad818971dcc0  \Dev\Query      216
0xad818971e170  \Windows\System32\perftrack.dll 216
0xad818971e490  \MmThread       216
0xad818971e620  \Windows\System32\fwpolicyiomgr.dll     216
0xad818971e7b0  \Windows\System32\en-GB\FirewallAPI.dll.mui     216
0xad818971e940  \MmThread       216
0xad818971ead0  \Windows\System32\srvsvc.dll    216
0xad818971edf0  \Windows\System32\conhost.exe   216
0xad818971f110  \MmThread       216
0xad818971f2a0  \Windows\System32\CatRoot       216
0xad818971f430  \Windows\System32\srvcli.dll    216
0xad818971f5c0  \Program Files\Windows Defender\MpClient.dll    216
0xad818971f750  \Windows\System32\vssapi.dll    216
0xad818971fa70  \Windows\System32\en-GB\StartTileData.dll.mui   216
0xad818971fc00  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\RtmMvrUap.dll       216
0xad818971fd90  \Windows\System32\imageres.dll  216
0xad81897200b0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8189720240  \Program Files\VMware\VMware Tools\pcre.dll     216
0xad81897203d0  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad8189720560  \Windows\System32\samcli.dll    216
0xad81897206f0  \Program Files\VMware\VMware Tools\VMware VGAuth\intl.dll       216
0xad8189720880  \Program Files\VMware\VMware Tools\VMware VGAuth\pcre.dll       216
0xad8189720a10  \Windows\System32\actxprxy.dll  216
0xad8189720ba0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\ActivationStore.dat.LOG2 216
0xad8189720d30  \Windows\System32\wsock32.dll   216
0xad8189721370  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad8189721820  \Windows\System32\winbio.dll    216
0xad8189722310  \Windows\System32\wpnservice.dll        216
0xad8189722630  \Windows\System32\vsstrace.dll  216
0xad8189722950  \Windows\System32\winevt\Logs\Microsoft-Windows-Dhcp-Client%4Admin.evtx 216
0xad8189722ae0  \Windows\System32\wuaueng.dll   216
0xad8189722c70  \Windows\System32\wbem\MOF      216
0xad8189722e00  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad8189723120  \Windows\System32\pnpts.dll     216
0xad81897232b0  \CMApi  216
0xad8189723440  \Windows\System32\winevt\Logs\Microsoft-Windows-StateRepository%4Restricted.evtx        216
0xad8189723760  \Windows\System32\winevt\Logs\Microsoft-Windows-WebAuthN%4Operational.evtx      216
0xad81897238f0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8189723a80  \Windows\SysWOW64\TextShaping.dll       216
0xad81897240c0  \ProgramData\Microsoft\Windows\wfp\wfpdiag.etl  216
0xad81897243e0          216
0xad8189724570  \Windows\SystemResources\imageres.dll.mun       216
0xad8189724a20  \Windows\System32       216
0xad8189724d40  \Windows\System32\DispBroker.dll        216
0xad8189724ed0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad8189725830  \Windows\System32\winevt\Logs\Microsoft-Windows-Containers-Wcifs%4Operational.evtx      216
0xad81897259c0  \Windows\System32\srumsvc.dll   216
0xad8189725b50          216
0xad8189725ce0  \Windows\System32\iphlpsvc.dll  216
0xad8189725e70  \Windows\System32\esent.dll     216
0xad8189726190  \Users\Tammam\AppData\Local\Packages\Microsoft.SkypeApp_kzf8qxf38zg5c\LocalState\DiagOutputDir\SkypeApp0.txt    216
0xad81897264b0  \Windows\System32\pcasvc.dll    216
0xad81897267d0  \Windows\System32\WinMetadata\Windows.System.winmd      216
0xad8189726e10  ￧ﾥﾥ￧ﾡﾅW.￦ﾕﾒ￥ﾍﾧ￧ﾑﾥ￦ﾅﾖ￧ﾕﾬ￤ﾕﾥ￥ﾝﾸ    216
0xad81897272c0  \Windows\System32\stdole2.tlb   216
0xad81897275e0  \Windows\System32\svchost.exe   216
0xad8189727900  \Windows\ServiceProfiles\NetworkService\AppData\Local\Microsoft\Windows\DeliveryOptimization\State\dosvcState.dat       216
0xad8189727a90  \Windows\System32\msvcp140.dll  216
0xad8189727c20  \$Directory     216
0xad8189727db0  \Windows\System32\NetSetupApi.dll       216
0xad81897280d0  ￥ﾫﾁ￡ﾠﾱ￭ﾘﾌￄﾇ\￡ﾘﾃ￦ﾧﾻ￭ﾘﾫ￫ﾖﾪ￫ﾅﾤ￨ﾸﾖ￪ﾬﾆ￦ﾛﾥ￧ﾖﾬ￮ﾇﾋ￣ﾙﾪ￪ﾸﾚ￩ﾋﾖ￧ﾋﾥ￩ﾨﾰ￧ﾚﾭ￬ﾆﾃ￣ﾅﾚ￠ﾰﾘ￟ﾖ￫ﾢﾡ￐ﾩￆﾠ￩ﾄﾀ￧ﾼﾉJ     216
0xad8189728580  \Windows\System32\wpncore.dll   216
0xad8189728710  ￈ﾇￋﾈ￈ﾔￋﾊ￉ﾛￋﾎ￉ﾨ￉ﾵￋﾇￋﾑￋﾞￋﾫￋﾰ￯ﾼﾀ  216
0xad81897288a0  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBClient%4Operational.evtx     216
0xad8189728a30  \Windows\System32\winevt\Logs\Microsoft-Windows-Dhcpv6-Client%4Admin.evtx       216
0xad8189728d50  \Windows\System32\winevt\Logs\Microsoft-Windows-SmbClient%4Security.evtx        216
0xad8189729390  \Windows\System32\Windows.Gaming.Input.dll      216
0xad8189729840  ￢ﾡﾡ￦ﾄﾀￇﾅ<ￇ﾿￢ﾀﾅ￩ﾁﾀ￡ﾇﾼ=￣ﾌﾐ￨ﾟﾉ￢ﾅﾗ￠ﾧ﾿￡ﾛ﾿￯ﾭﾟ￩ﾀﾅ<ￎﾴ6ￏ﾿￢ﾠﾅ￡ﾁﾀ￯ﾭﾔ￣ﾴﾁ￬ﾘﾀ￤ﾐﾁ￯ﾼﾀ￯ﾼﾁ￯ﾀﾇ￧ﾬﾠ        216
0xad81897299d0          216
0xad8189729b60  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8189729cf0  \Windows\ServiceProfiles\NetworkService\AppData\Local\Microsoft\Windows\DeliveryOptimization\Logs\dosvc.20230521_225808_827.etl 216
0xad8189729e80  \Windows\System32\en-US\dosvc.dll.mui   216
0xad818972a1a0  \Windows\Registration\R000000000006.clb 216
0xad818972a330  \Endpoint       216
0xad818972a4c0  \Endpoint       216
0xad818972a650  \$Directory     216
0xad818972a7e0  \Windows\System32\en-GB\windows.ui.xaml.dll.mui 216
0xad818972a970  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818972ae20  \$Directory     216
0xad81897ce290  \Windows\Temp\vmware-vmsvc-SYSTEM.log   216
0xad81897ce5b0  \ProgramData\VMware\VMware VGAuth\logfile.txt.0 216
0xad81897ce740  \Windows\System32\vsocklib.dll  216
0xad81897cf6e0  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat      216
0xad81897cfb90  \Windows\System32\en-GB\user32.dll.mui  216
0xad81897cfd20  \Windows\System32\winsqlite3.dll        216
0xad81897d0200  ￉ﾘ￨ﾥﾽ￪ﾶﾁ￯﾿﾿￉ﾘ￨ﾥﾽ￪ﾶﾁ￯﾿﾿    0
0xad81897d0360  \CMNotify       216
0xad81897d0680  \$Directory     216
0xad81897d09a0  \CMNotify       216
0xad81897d0b30  \Windows\System32\Windows.Graphics.dll  216
0xad81897d1300  \CMNotify       216
0xad81897d1490  \CMNotify       216
0xad81897d17b0  \Windows\System32\httpprxm.dll  216
0xad81897d1df0  \Windows\System32\wdscore.dll   216
0xad81897d2430  \Windows\System32\Windows.StateRepositoryCore.dll       216
0xad81897d2750  \ProgramData\Microsoft\Windows Defender\Support\MPLog-20230521-000512.log       216
0xad81897d28e0  \$Directory     216
0xad81897d2a70  \$Directory     216
0xad81897d2c00  \CMNotify       216
0xad81897d3240  \Windows\System32\sscoreext.dll 216
0xad81897d33d0  \Windows\System32\en-US\ole32.dll.mui   216
0xad81897d3880  \Windows\System32\en-US\ESENT.dll.mui   216
0xad81897d3a10  \Windows\SysWOW64\apphelp.dll   216
0xad81897d3ba0  \Windows\System32\OneCoreUAPCommonProxyStub.dll 216
0xad81897d3d30  \CMNotify       216
0xad81897d3ec0  \Windows\System32\aepic.dll     216
0xad81897d4370  \Program Files\VMware\VMware Tools\guestStoreClient.dll 216
0xad81897d4cd0  \Program Files\VMware\VMware Tools\hgfs.dll     216
0xad81897d54a0  \Windows\SysWOW64\FWPUCLNT.DLL  216
0xad81897d5630  \$Directory     216
0xad81897d57c0  \Windows\System32\sscore.dll    216
0xad81897d5950  \Windows\System32\Windows.UI.Immersive.dll      216
0xad81897d5c70  \$Directory     216
0xad81897d62b0  \$Directory     216
0xad81897d6760  \$Directory     216
0xad81897d68f0  \Windows\System32\adhsvc.dll    216
0xad81897d6a80  \Windows\System32\mpr.dll       216
0xad81897d6c10  \Windows\System32\wbem\wbemcore.dll     216
0xad81897d6da0  \$Directory     216
0xad81897d70c0  \$Directory     216
0xad81897d7570  \Program Files\VMware\VMware Tools\plugins\common\hgfsServer.dll        216
0xad81897d7a20  \Windows\System32\winevt\Logs\Microsoft-Windows-ReadyBoost%4Operational.evtx    216
0xad81897d7bb0  \Windows\System32\wbem\fastprox.dll     216
0xad81897d7d40  \ProgramData\Microsoft\Windows Defender\Scans\History\CacheManager\BA807B41-EA86-4B66-A021-E9DE7700A076-0.bin   216
0xad81897d7ed0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad81897d8830  \Program Files\VMware\VMware Tools\plugins\common\vix.dll       216
0xad81897d8ce0  \Windows\System32\wbem\esscli.dll       216
0xad81897d8e70  \$Directory     216
0xad81897d94b0  \Windows\System32\eeprov.dll    216
0xad81897d9960  \Program Files\VMware\VMware Tools\plugins\vmsvc\appInfo.dll    216
0xad81897d9e10  \$Directory     216
0xad81897da130  \Windows\SysWOW64\schannel.dll  216
0xad81897da770  \Program Files\VMware\VMware Tools\plugins\vmsvc\autoLogon.dll  216
0xad81897da900  \$Directory     216
0xad81897db8a0  \Windows\System32\mi.dll        216
0xad81897dba30  \Windows\System32\catroot2\{127D0A1D-4EF2-11D1-8608-00C04FC295EE}\catdb 216
0xad81897dbbc0  \Windows\System32\miutils.dll   216
0xad81897dbd50  \Windows\System32\vfuprov.dll   216
0xad81897dc200  \$Directory     216
0xad81897dc6b0  ￡ﾱﾆ￥ﾀﾂ￡ﾱﾆ￥ﾀﾂ￡ﾭﾅ￥ﾀﾀ￡ﾱﾆ￥ﾀﾁ￡ﾱﾆ￥ﾀﾂ￡ﾱﾆ￥ﾀﾂ￡ﾵﾇ￥ﾀﾂ￡ﾭﾅ￥ﾀﾁ￡ﾱﾆ￥ﾀﾁ￡ﾭﾅ￥ﾀﾁ￡ﾱﾆ￥ﾀﾁ￡ﾱﾆ￥ﾀﾂ￡ﾱﾆ￥ﾀﾂ￡ﾱﾆ￥ﾀﾁ￡ﾱﾆ￥ﾀﾁ￡ﾱﾆ￥ﾀﾂ￡ﾭﾅ￥ﾀﾁ     216
0xad81897dc9d0  \Windows\System32\vcruntime140_1.dll    216
0xad81897dd970  \$Directory     216
0xad8189836d70          216
0xad818983a410  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTDiagtrack-Listener.etl     216
0xad818983bb10  \Windows\System32\drivers\vmhgfs.sys    216
0xad81898a1150  ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ        216
0xad81898a12e0  \Windows\System32\wwapi.dll     216
0xad81898a1470  \Windows\System32\catroot2\edb.log      216
0xad81898a1600  \Windows\SystemResources\imageres.dll.mun       216
0xad81898a1790  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_WindowsAlarms_8wekyb3d8bbwe!App       216
0xad81898a1920  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-wal    216
0xad81898a1ab0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e\comctl32.dll      216
0xad81898a1c40  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db        216
0xad81898a1dd0  ￩ﾤﾰ ￢ﾅﾈ&￩ﾧﾀ ￢ﾅﾉ&￯﾿ﾽ￢ﾅﾓ&￯﾿ﾽ￢ﾅﾔ&￯﾿ﾽ￢ﾅﾕ&￯ﾾﾨ￯﾿﾿￦ﾭﾮ ￨ﾃﾆ￥ﾴﾸ￨ﾭﾯￇﾙ 216
0xad81898a2280  ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ￥ﾀﾀ￣ﾙﾎ      216
0xad81898a2410  \Users\Public\Desktop\AccessData FTK Imager.lnk 216
0xad81898a25a0  \Program Files\VMware\VMware Tools\plugins\vmsvc\bitMapper.dll  216
0xad81898a28c0  \Windows\System32\en-US\ESENT.dll.mui   216
0xad81898a2a50  \$Directory     216
0xad81898a2be0  \Windows\System32\catroot2\edb.log      216
0xad81898a2d70  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd     216
0xad81898a3090  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-wal 216
0xad81898a3540  \Users\Tammam\Desktop\desktop.ini       216
0xad81898a36d0  ￣ﾙﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ￥ﾀﾀ￣ﾝﾎ      216
0xad81898a39f0  \Program Files\VMware\VMware Tools\plugins\vmsvc\autoUpgrade.dll        216
0xad81898a3d10  \Windows\System32\en-GB\propsys.dll.mui 216
0xad81898a4350  \Windows\System32\resutils.dll  216
0xad81898a44e0  GN6seZV+c=!10.0.19041.1#￯﾿ﾸ￯﾿﾿￥ﾘﾠ5￯ﾾﾠ￯﾿﾿￦ﾭﾮ ￯﾿ﾽ￯ﾇﾍ￬ﾌﾯￇﾘ 216
0xad81898a4670  \Windows\System32\catroot2\{127D0A1D-4EF2-11D1-8608-00C04FC295EE}\catdb.jfm     216
0xad81898a4800  \Windows\System32\wbem\wmiutils.dll     216
0xad81898a4b20  \Program Files\VMware\VMware Tools\plugins\vmsvc\deployPkgPlugin.dll    216
0xad81898a4cb0  \$Recycle.Bin\S-1-5-21-840593280-79856485-2990465700-1000\desktop.ini   216
0xad81898a4e40  \Windows\System32\dmcmnutils.dll        216
0xad81898a5480  \Endpoint       216
0xad81898a57a0  \Windows\System32\wpnsruprov.dll        216
0xad81898a5930  \Users\Tammam\OneDrive\desktop.ini      216
0xad81898a5ac0  \Program Files\VMware\VMware Tools\deployPkg.dll        216
0xad81898a5de0  \Windows\System32\Dism\en-US\VhdProvider.dll.mui        216
0xad81898a6100  \Windows\System32\en-US\wldap32.dll.mui 216
0xad81898a6290  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\ThumbCacheToDelet        216
0xad81898a6420  \Windows\SysWOW64\version.dll   216
0xad81898a65b0  \Windows\System32\catroot2\{F750E6C3-38EE-11D1-85E5-00C04FC295EE}\catdb.jfm     216
0xad81898a68d0  \Windows\System32\catroot2\{127D0A1D-4EF2-11D1-8608-00C04FC295EE}\catdb.jfm     216
0xad81898a6a60  \Windows\System32\en-US\iphlpsvc.dll.mui        216
0xad81898a6bf0  \Users\Tammam\Desktop   216
0xad81898a70a0  \Windows\System32\dosvc.dll     216
0xad81898a7230  \Windows\Fonts\segmdl2.ttf      216
0xad81898a73c0  \Windows\System32\appsruprov.dll        216
0xad81898a76e0  \Program Files\WindowsApps\Microsoft.WindowsStore_11910.1002.5.0_x64__8wekyb3d8bbwe\resources.pri       216
0xad81898a7d20  \Windows\System32\catroot2\{127D0A1D-4EF2-11D1-8608-00C04FC295EE}\catdb 216
0xad81898a7eb0  \Windows\System32\ncuprov.dll   216
0xad81898a81d0  \Windows\System32\catroot2\{F750E6C3-38EE-11D1-85E5-00C04FC295EE}\catdb.jfm     216
0xad81898a8360  \Windows\Fonts\segoeui.ttf      216
0xad81898a84f0  \Windows\Fonts\tahoma.ttf       216
0xad81898a8680  \Windows\System32\CertEnroll.dll        216
0xad81898a8810  \Windows\System32\catroot2\{F750E6C3-38EE-11D1-85E5-00C04FC295EE}\catdb 216
0xad81898a8b30  \$Directory     216
0xad81898a8e50  \ProgramData\Microsoft\Diagnosis\EventStore.db-wal      216
0xad81898a9300  \CMApi  216
0xad81898a9490  \Windows\System32\DXCore.dll    216
0xad81898a9620  \Windows\System32\vm3dum64_10.dll       216
0xad81898a97b0  \ProgramData\Microsoft\Diagnosis\EventStore.db-shm      216
0xad81898a9940  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDelet 216
0xad81898a9ad0  \Windows\System32\clusapi.dll   216
0xad81898aa110  \ProgramData\Microsoft\Diagnosis\EventStore.db  216
0xad81898aa430  \Windows\System32\energyprov.dll        216
0xad81898aa750  \$ConvertToNonresident  216
0xad81898aa8e0  ￃﾰ       216
0xad81898aaa70  \Windows\System32\certca.dll    216
0xad81898aac00  \Program Files\AccessData\FTK Imager\adencrypt.dll      216
0xad81898aad90  \Windows\System32\fltLib.dll    216
0xad81898ab0b0  \Windows\System32\srumapi.dll   216
0xad81898ab240  \Windows\System32\FlightSettings.dll    216
0xad81898ab560  \Windows\System32\winevt\Logs\Microsoft-Windows-Windows Firewall With Advanced Security%4ConnectionSecurity.evtx        216
0xad81898ab6f0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDelet 216
0xad81898ab880  \Windows\SysWOW64\ole32.dll     216
0xad81898ac370  \$Directory     216
0xad81898ac500  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad81898ac690  \Windows\System32\en-GB\notepad.exe.mui 216
0xad81898ac820  \Windows\System32\winevt\Logs\Microsoft-Windows-Windows Firewall With Advanced Security%4FirewallDiagnostics.evtx       216
0xad81898acb40  \Program Files\AccessData\FTK Imager\FTK Imager.exe     216
0xad81898accd0  \vgauth-service 216
0xad81898ad180  \Windows\WindowsShell.Manifest  216
0xad81898ad4a0  \Windows\Registration\R000000000006.clb 216
0xad81898ad630  ￐ﾙ￣ﾭﾁ￧ﾛﾊ￨ﾏﾶￋﾀ￣ﾢﾀ￧ﾔﾀ￨ﾷﾟ  216
0xad81898ad950  \Program Files\AccessData\FTK Imager\adtz_globals.dll   216
0xad81898adae0  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBServer%4Security.evtx        216
0xad81898adc70  \Users\Tammam\AppData\Local\Microsoft\Windows\Caches\cversions.1.db     216
0xad81898ade00  \$Directory     216
0xad81898ae5d0  \Windows\System32\wbem\repdrvfs.dll     216
0xad81898ae8f0  \Program Files\VMware\VMware Tools\plugins\vmsvc\guestInfo.dll  216
0xad81898aea80  \Windows\System32\cryptnet.dll  216
0xad81898aec10  \Program Files\AccessData\FTK Imager\adfs_globals.dll   216
0xad81898aeda0          216
0xad81898af0c0  \Program Files\AccessData\FTK Imager\adfbfs_globals.dll 216
0xad81898af3e0  \CMNotify       216
0xad81898af700  \Windows\System32\Windows.System.Profile.RetailInfo.dll 216
0xad81898af890  \srvsvc 216
0xad81898afa20  \CMNotify       216
0xad81898afd40  \Windows\Registration\R000000000006.clb 216
0xad81898b01f0  \Program Files\AccessData\FTK Imager\boost_thread-vc140-mt-1_59.dll     216
0xad81898b0380  ￬ﾈﾀ
                  ￧ﾖﾋ￨ﾯﾤ￡ﾁﾅ￣ﾃ﾿￨﾿ﾨ￯ﾻﾨ￥ﾧ﾿￦ﾫﾃ￦ﾠﾌ￪ﾚﾈ￧ﾔﾫ￭ﾇﾨ￨ﾌﾀ￮ﾑﾥ￨ﾬﾀ￠ﾡﾅ￣ﾃ﾿￥ﾏﾨ￯ﾻﾨ￥ﾧ﾿￦ﾖﾃￃﾼ￤ﾶﾋ       216
0xad81898b06a0  \CMNotify       216
0xad81898b0830  \CMNotify       216
0xad81898b09c0  \Program Files\AccessData\FTK Imager\boost_filesystem-vc140-mt-1_59.dll 216
0xad81898b0b50  \Program Files\VMware\VMware Tools\plugins\vmsvc\hwUpgradeHelper.dll    216
0xad81898b0ce0  \Windows\System32\wbem\Repository\MAPPING1.MAP  216
0xad81898b1190  \Windows\System32\wbem\Repository\MAPPING3.MAP  216
0xad81898b1320  \Program Files\AccessData\FTK Imager\libvshadow.dll     216
0xad81898b14b0  \Windows\System32\wbem\Repository\OBJECTS.DATA  216
0xad81898b1640  \Windows\System32\Windows.UI.Xaml.Resources.19h1.dll    216
0xad81898b17d0  \Windows\System32\NetworkUXBroker.dll   216
0xad81898b1af0  \Windows\SysWOW64\msvcp110_win.dll      216
0xad81898b1e10  \$Directory     216
0xad81898b2130  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBServer%4Connectivity.evtx    216
0xad81898b22c0  \Program Files\AccessData\FTK Imager\ad_globals.dll     216
0xad81898b2770  \ProgramData\Microsoft\Diagnosis\ScenariosSqlStore\EventStore.db-shm    216
0xad81898b2900  \CMNotify       216
0xad81898b2a90  \Program Files\VMware\VMware Tools\plugins\vmsvc\timeSync.dll   216
0xad81898b2c20  \Windows\System32\DWrite.dll    216
0xad81898b2db0  \Windows\System32\wbem\Repository\INDEX.BTR     216
0xad81898b30d0  \Windows\System32\netmsg.dll    216
0xad81898b33f0  \Program Files\AccessData\FTK Imager\icuuc57.dll        216
0xad81898b3580  \Windows\System32\en-US\netmsg.dll.mui  216
0xad81898b3710  \ProgramData\Microsoft\Diagnosis\ScenariosSqlStore\EventStore.db        216
0xad81898b38a0  \ProgramData\Microsoft\Diagnosis\ScenariosSqlStore\EventStore.db-wal    216
0xad81898b3a30  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBServer%4Audit.evtx   216
0xad81898b3bc0  \Windows\System32\wbem\Repository\MAPPING2.MAP  216
0xad81898b3d50  \Program Files\VMware\VMware Tools\plugins\vmsvc\vmbackup.dll   216
0xad81898b3ee0  \Windows\Registration\R000000000006.clb 216
0xad81898b4200  \ProgramData\Microsoft\Diagnosis\TenantStorage\P-ARIA\EventStore.db-shm 216
0xad81898b4390  \Program Files\VMware\VMware Tools\plugins\vmsvc\powerOps.dll   216
0xad81898b4520  \Program Files\Windows Defender\EppManifest.dll 216
0xad81898b46b0  \Endpoint       216
0xad81898b4840  \CMNotify       216
0xad81898b4cf0  \Endpoint       216
0xad81898b4e80  \Winsock2\CatalogChangeListener-2a4-0   216
0xad81898b51a0  \Endpoint       216
0xad81898b54c0  \CMApi  216
0xad81898b57e0  \Endpoint       216
0xad81898b5970  \Program Files\VMware\VMware Tools\plugins\vmsvc\resolutionSet.dll      216
0xad81898b5c90  \Windows\System32\windowsperformancerecordercontrol.dll 216
0xad81898b6140  \Windows\System32\Windows.Globalization.dll     216
0xad81898b62d0  \ProgramData\Microsoft\Diagnosis\TenantStorage\P-ARIA\EventStore.db     216
0xad81898b6460  \$Directory     216
0xad81898b65f0  \Windows\System32\winevt\Logs\Microsoft-Windows-TaskScheduler%4Maintenance.evtx 216
0xad81898b6780  \$Directory     216
0xad81898b6910  \$Directory     216
0xad81898b6aa0  \$Directory     216
0xad81898b6c30  \$Directory     216
0xad81898b6dc0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.Search_1.14.7.19041_neutral_neutral_cw5n1h2txyewy\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep   216
0xad81898b70e0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad81898b7270  \$Directory     216
0xad81898b7590  \Windows\System32\wbem\wmiprov.dll      216
0xad81898b7a40  \ProgramData\Microsoft\Diagnosis\Sideload       216
0xad81898b7bd0  \Windows\System32\dllhost.exe   216
0xad81898b7d60  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\metadata\000006.log        216
0xad81898b7ef0  \Windows\System32\comsvcs.dll   216
0xad81898b8850  \$Directory     216
0xad81898b89e0  ￅﾁ￨ﾥﾈ￬ﾂﾃ￤ﾐﾀ￢ﾦﾈ￨ﾵﾈ￠ﾴﾍ￯ﾾ﾿￠﾿﾿￨ﾒﾾ￦ﾠﾏￄﾀ￯ﾂﾃ￨ﾬﾀ￯ﾒﾓ￯ﾂﾓ￣ﾤﾀ￮ﾲﾓ      216
0xad81898b94d0  \Windows\System32\Windows.UI.Xaml.Phone.dll     216
0xad81898b9660  \Windows\System32\en-GB\propsys.dll.mui 216
0xad81898b9b10  \$Directory     216
0xad81898b9ca0  \Windows\System32\en-US\Conhost.exe.mui 216
0xad81898b9e30  \Program Files\Windows Defender\en-GB\EppManifest.dll.mui       216
0xad81898ba2e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad81898ba790  \Windows\appcompat\Programs\Amcache.hve.LOG2    216
0xad81898badd0  \$Directory     216
0xad81898bb280  \$Directory     216
0xad81898bb410  \Windows\System32\LicenseManagerSvc.dll 216
0xad81898bb730  \Windows\System32\Windows.UI.Xaml.InkControls.dll       216
0xad81898bb8c0  \Windows\appcompat\Programs\Amcache.hve 216
0xad81898bbd70  \Windows\appcompat\Programs\Amcache.hve.LOG1    216
0xad81898bc220  \Windows\System32\Windows.UI.Xaml.Maps.dll      216
0xad81898bc3b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Explorer      216
0xad81898bc540  \Windows\System32\Windows.UI.Xaml.Controls.dll  216
0xad81898bcd10  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\ImagePipelineNative.dll     216
0xad81898bcea0  \Windows\System32\prm0009.dll   216
0xad81898bd1c0  \$Directory     216
0xad81898bd670  ￤ﾐﾀ￦ﾄﾀ￧ﾐﾀ￦ﾄﾀ        216
0xad81898bd990  \Windows\SysWOW64\ncryptsslp.dll        216
0xad81898bde40  \Windows\System32\en-US\Windows.Security.Authentication.Web.Core.dll.mui        216
0xad81898be160  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\ChakraBridge.dll    216
0xad81898be2f0  \Windows\System32\WofUtil.dll   216
0xad81898be610  \Windows\System32\xolehlp.dll   216
0xad81898be930  \Windows\System32\msdtcprx.dll  216
0xad81898beac0  ￨ﾬﾘ￐ﾲￂﾳ/￮ﾡﾀ￫ﾘﾫ￯ﾩﾩ￩ﾤﾀ￯﾿ﾽ￣ﾌﾠ￯ﾤﾁ￤ﾬﾃ     216
0xad81898bf100  ￨ﾵﾄￅﾂ￣ﾍﾅ￤ﾣﾉ￬ﾮﾋￇﾨ￯﾿ﾘ￫ﾫ﾿s  216
0xad81898bf8d0  ￯ﾚﾅ￨ﾐﾏ￯ﾀﾒ￯﾿﾿￩ﾻﾩ￤ﾠﾀ￬ﾮﾋ￥ﾏﾨ￯﾿ﾙ￫ﾫ﾿l       216
0xad81898bfa60  \Windows\System32\dllhost.exe   216
0xad81898bfbf0  ￄﾏ￯ﾼﾁ￭ﾋ﾿￤ﾐﾀ￤ﾔﾀ￧ﾘﾀ￦ﾔﾀ￦ﾸﾀ￧ﾐﾀ￤ﾐﾀ￦ﾄﾀ￧ﾐﾀ￦ﾄﾀ       216
0xad81898bfd80  \Windows\System32\sfc_os.dll    216
0xad81898c0230  \Windows\Registration\{02D4B3F1-FD88-11D1-960D-00805FC79235}.{B844BC1C-C40E-4FEF-AEC2-99E5A82E4678}.crmlog      216
0xad81898c03c0          216
0xad81898c06e0  \Windows\System32\en-GB\shell32.dll.mui 216
0xad8189a5f0d0  \$PrepareToShrinkFileSize       216
0xad8189a6c140  \$PrepareToShrinkFileSize       216
0xad8189a753e0  ￦ﾕﾩ￢ﾹﾳ￦ﾕﾮ￥ﾹﾴ 216
0xad8189a76240          216
0xad8189a76520  ￥ﾹﾭ      216
0xad8189a76690  \Device\HarddiskVolume3\Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada8-f75b-11ed-9cf2-000c29fd5df5}.TxR     216
0xad8189a76800          216
0xad8189a770a0  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada8-f75b-11ed-9cf2-000c29fd5df5}.TxR.blf        216
0xad8189a781e0  ￐ﾀ￈ﾁ      216
0xad8189a78350  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada8-f75b-11ed-9cf2-000c29fd5df5}.TxR.1.regtrans-ms      216
0xad8189a78630  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada8-f75b-11ed-9cf2-000c29fd5df5}.TxR.2.regtrans-ms      216
0xad8189a7e150  \Windows\System32\TextShaping.dll       216
0xad8189a7e470  \LOCAL\mojo.5328.5452.7800330321571808821       216
0xad8189a7e600  \Windows\System32\mtxclu.dll    216
0xad8189a7e920  \Windows\System32\directmanipulation.dll        216
0xad8189a7ec40  \Windows\System32\AuthBroker.dll        216
0xad8189a7edd0  \$Directory     216
0xad8189a7f0f0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-wal    216
0xad8189a7f410  \Windows\ServiceProfiles\LocalService\AppData\Local\FontCache\~FontCache-System.dat     216
0xad8189a7f730  \CMNotify       216
0xad8189a7fa50  \Windows\System32\cscapi.dll    216
0xad8189a7fbe0  \Windows\System32\webio.dll     216
0xad8189a7fd70  \Windows\System32       216
0xad8189a80220  \Windows\System32\msdtc.exe     216
0xad8189a803b0  \Windows\System32\ktmw32.dll    216
0xad8189a80540  \CMNotify       216
0xad8189a806d0  \$Directory     216
0xad8189a809f0  \$ConvertToNonresident  216
0xad8189a80b80  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\LOG        216
0xad8189a80d10  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-shm    216
0xad8189a80ea0  \Windows\System32\Windows.Security.Authentication.OnlineId.dll  216
0xad8189a81350  \Windows\System32\dssenh.dll    216
0xad8189a81800  \LOCAL\mojo.5328.5452.4009316866501885510       216
0xad8189a81990  ￡ﾡﾨ￡ﾀﾢ￫ﾺﾅ￯﾿﾿   216
0xad8189a81e40  \Windows\System32       216
0xad8189a82160  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad8189a82480  \Windows\System32\mskeyprotect.dll      216
0xad8189a827a0  \Windows\System32\Windows.StateRepositoryPS.dll 216
0xad8189a82ac0  \Windows\System32\ncryptprov.dll        216
0xad8189a82de0  \Windows\System32\winevt\Logs\Microsoft-Windows-LiveId%4Operational.evtx        216
0xad8189a835b0  \Windows\System32\en-US\ESENT.dll.mui   216
0xad8189a83740  \Windows\Registration\R000000000006.clb 216
0xad8189a83a60          216
0xad8189a83bf0  \$Directory     216
0xad8189a83d80  \$Directory     216
0xad8189a840a0  \LOCAL\mojo.5328.5452.7800330321571808821       216
0xad8189a84230  \LOCAL\mojo.5328.5452.4009316866501885510       216
0xad8189a846e0  \$Directory     216
0xad8189a84870  \Windows\System32\MsDtc\MSDTC.LOG       216
0xad8189a84a00          216
0xad8189a84b90  \$Directory     216
0xad8189a84d20  \Windows\System32\en-US\msdtcVSp1res.dll.mui    216
0xad8189a84eb0  \Windows\Registration\R000000000006.clb 216
0xad8189a85360  \$Directory     216
0xad8189a859a0  \$Directory     216
0xad8189a85e50  \$Directory     216
0xad8189a86170  ￢ﾯﾚ￢ﾗﾁ@￢ﾬ﾿￦ﾀﾢ￧ﾠﾏ￤ﾵﾀ￧ﾰﾁ￡ﾜﾟ￩ﾲﾘ￣ﾼﾀ￤ﾈﾁ￩ﾣﾈ￯﾿ﾽ￦ﾔﾪ￢ﾂﾨ￠ﾵ﾿￡ﾍﾛ￠ﾧﾯ￦ﾰﾢ￤ﾦﾒ￡ﾉﾴ￥ﾤﾃ￯﾿ﾽ￨ﾰﾀ￩ﾨﾁ￫ﾷﾟ￮ﾄﾅ￣ﾀﾀ ￃﾟ￧﾿ﾲ￡ﾖﾽ￠ﾠﾯ￦ﾵﾬ￯ﾼﾀ￯ﾼﾕ        216
0xad8189a86620  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8189a867b0  \Windows\System32\AppxSip.dll   216
0xad8189a86940  \Windows\Microsoft.NET\Framework\v4.0.30319\mscoreei.dll        216
0xad8189a86c60  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8189a86df0  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad8189a87110  tsSet   216
0xad8189a87750  ￦ﾼﾀ￧ﾔﾀￗﾲￚﾸￋﾉ￬ﾽﾍ￪ﾜﾂ￬ﾼﾵ￡ﾄﾂￗﾈ￥ﾕﾁ￥ﾇﾗ￮﾿ﾕ￠ﾴﾅￕﾯ￦ﾬﾂ￤ﾤﾅￊﾟ￣ﾆﾧￊﾟ￩ﾨﾏ￥ﾀﾂb￦ﾩﾬ￧ﾬﾈ￧ﾼﾅ￧ﾠﾃ￐ﾂ￠ﾰﾰ￠ﾸﾗ￩ﾼﾇ￩ﾠﾀ￩ﾼﾴ￦ﾐﾀ  216
0xad8189a878e0  \$Directory     216
0xad8189a87a70  \Windows\System32\mfcsubs.dll   216
0xad8189a87c00  \$Directory     216
0xad8189a88560  \Windows\System32\config\systemprofile\AppData\LocalLow\Microsoft\CryptnetUrlCache\MetaData     216
0xad8189a886f0  tsSet   216
0xad8189a88a10  \Windows\Fonts\msyi.ttf 216
0xad8189a88ba0  ￣ﾡﾹ￧ﾐﾙX￫ﾡﾭ￢ﾠﾀￄﾸ￩ﾡﾎ￢ﾤﾀX￩ﾡﾓ￧ﾈﾀ￧ﾘﾀ* Tr￬ﾍﾵ￠ﾮﾚ￤ﾫﾀ￯ﾬﾁ￢ﾘﾄ￪ﾦﾈ
                                               ￧ﾂﾐ￯ﾮﾕ￯ﾼﾈ    216
0xad8189a88ec0  \$Directory     216
0xad8189a89500  \Windows\SysWOW64\vcruntime140_clr0400.dll      216
0xad8189a89690  \Windows\SysWOW64\FirewallAPI.dll       216
0xad8189a89820  \Windows\System32\bcd.dll       216
0xad8189a899b0  \Windows\Microsoft.NET\Framework\v4.0.30319\clr.dll     216
0xad8189a89cd0  \Windows\SysWOW64\mscoree.dll   216
0xad8189a89e60  \Windows\SysWOW64\dsound.dll    216
0xad8189a8a180  \Windows\SysWOW64\WindowsCodecsExt.dll  216
0xad8189a8a630  ￭ﾀﾕ=ￎﾽ=ￏ﾿￩ﾀﾇ￢ﾏﾼ=ￆﾽ=ￇ﾿￟﾿￩ﾡﾓ￠ﾤﾡ￤ﾰﾳ￦ﾌﾄ￧ﾔﾀ￧ﾈﾀ￢ﾇﾈt￫ﾕﾹ￤ﾰﾇ￯ﾼﾀￔﾁ￤ﾀﾠ￥ﾵﾐ   216
0xad8189a8a7c0  \$Directory     216
0xad8189a8aae0  \Windows\System32\amsi.dll      216
0xad8189a8b120  \Windows\System32\RMapi.dll     216
0xad8189a8b440  ￡ﾼﾀ￡ﾁ﾿￧ﾔﾯ￤ﾌﾏ￧ﾽﾩ￥ﾔﾱ￢ﾇﾙ-￦ﾩﾓ￦ﾕﾆ￢ﾇﾘn ￎﾁ￥ﾘﾋ￣ﾡﾋ￧ﾤﾀￄﾸ￥ﾩﾯ￯﾿ﾽ￪ﾱﾃ￣ﾔﾃ￈ﾞ￡ﾊﾘ￣ﾲﾶ￯ﾜﾀ￯ﾼﾒ￡ﾳ﾿￤ﾨﾁ    216
0xad8189a8b5d0  \Windows\System32\EthernetMediaManager.dll      216
0xad8189a8b760  ￯﾿ﾽ￢ﾸﾏ￢ﾖﾒ￠ﾡﾮ￢ﾜﾢ￡ﾼﾐ￥ﾛ﾿￬ﾜﾁ￩ﾔﾊ￣ﾼﾓ￦ﾔﾞ￧ﾼﾗ￨ﾼﾐ￤ﾽﾓ￢ﾀﾢ￤ﾔﾀ￣ﾎﾸ￫ﾡﾧ￬ﾼﾐ￡ﾼﾏ￦ﾧ﾿￢ﾜﾁ￥ﾜﾐ￯ﾄﾀ￢ﾊﾊￋﾰ￡ﾍﾲ￡﾿ﾘ￡ﾡﾐ￡ﾁﾽ￧ﾽﾕ￦ﾰﾱ￢ﾈﾏ￪ﾜﾜ￥ﾜﾅ￯ﾼﾀ￥ﾣ﾿￥ﾌﾁ￯ﾤﾓ     216
0xad8189a8ba80  ll,-117 216
0xad8189a8bda0  ￦ﾐﾜ￦ﾤﾟ￪ﾢﾈ￥ﾁﾖ￧ﾮﾭ￥ﾔﾐ￠ﾴﾨ￫ﾡﾥ￫ﾤﾏ￥ﾐﾍ￠ﾲﾸ￪ﾡﾭ￦ﾄﾐ￢ﾖﾒ\A￠ﾡﾰ￤ﾐﾀ￡ﾄﾎ￮ﾡﾒ￬ﾤﾍ￦ﾤﾀ￠ﾶﾨ￫ﾡﾧ￤ﾴﾏ￡ﾆﾏ￣ﾻ﾿i￦ﾩﾢ￪ﾨﾅ￬ﾢﾢ￦ﾰﾂ￢ﾖﾒt￣ﾡﾹ￤ﾸﾃ￐ﾈ￧ﾩﾲ￧ﾐﾕ￐ﾈ￫ﾽﾲ￯ﾼﾑￅﾎ    216
0xad8189a8c0c0  \$Directory     216
0xad8189a8c3e0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad8189a8c570  \Windows\System32\wininet.dll   216
0xad8189a8c700  \Program Files\Windows Defender\MpOAV.dll       216
0xad8189a8c890  ￯ﾽﾧ￩ﾀﾍ￟﾿￡ﾙﾯￇ﾿￣ﾷﾐ￠ﾧ﾿￦ﾧ﾿￡ﾟ﾿￯ﾼﾓ￯ﾨﾋￇ﾿￯ﾽﾓ￯ﾘﾉ￯ﾽﾐ￡ﾘﾛￗ﾿￡ﾌﾹￇ﾿￢ﾝﾯￗ﾿￤ﾀﾐ  216
0xad8189a8ca20  \CMApi  216
0xad8189a8cd40  \Windows\System32\NfcRadioMedia.dll     216
0xad8189a8d1f0  \CMNotify       216
0xad8189a8d510  ￦ﾰﾁ￢ﾸﾀ￠﾿ﾏ￡ﾓ﾿￐ﾚ￠ﾨﾑ￡ﾖﾢ￡ﾭﾘ<￣ﾰﾜ￣ﾜﾀ￯ﾼﾀￄﾝ￡﾿ﾖ￣ﾐﾞ￡ﾁﾽ￢ﾡﾕ￦ﾔﾍ￠ﾶﾹ￤ﾡﾔ￦ﾴﾌ￦ﾴﾀ*\A￠ﾡﾰ￤ﾐﾀ￡ﾄﾎ￣ﾢﾪ￦ﾄﾐￃﾨ￯﾿ﾽ￦ﾜﾍ￠ﾼﾨ￨ﾽﾍ￯ﾼﾑ￥ﾌﾲ￢ﾁﾈ￮ﾡﾳ 216
0xad8189a8d6a0  \Windows\System32       216
0xad8189a8d830  \$Directory     216
0xad8189a8d9c0  \$Directory     216
0xad8189a8dce0  ￦ﾘﾀ￢ﾹﾴ￧ﾍﾵ   216
0xad8189a8de70  \CMNotify       216
0xad8189a8e190  \Windows\SysWOW64\UIAnimation.dll       216
0xad8189a8e320  \$Directory     216
0xad8189a8e4b0  \$Directory     216
0xad8189a8e640  \Dev\Query      216
0xad8189a8e7d0  \Windows\System32\WlanRadioManager.dll  216
0xad8189a8e960  \$Directory     216
0xad8189a8eaf0  \$Directory     216
0xad8189a8ec80  \Windows\System32\wups.dll      216
0xad8189a8ee10  \$Directory     216
0xad8189a8f2c0  \$Directory     216
0xad8189a8f5e0  \$Directory     216
0xad8189a8f900  \Windows\System32\BthRadioMedia.dll     216
0xad8189a8fc20  \$Directory     216
0xad8189a8fdb0  \$Directory     216
0xad8189a900d0  ￧ﾑﾦ￡ﾀﾂￏ﾿￦ﾼﾘ￪ﾓﾸ￠ﾯﾹￇﾹ￧ﾍﾵ￡ﾇ﾿￡ﾫ﾿￯ﾬﾧ￯ﾼﾃ￡ﾼﾅ￢ﾆﾐￇ﾿￡ﾗﾯ￡ﾇ﾿￬ﾃﾐ￣ﾪﾇ￯ﾜﾆ￯﾿ﾤ￮ﾼﾇ￯ﾼﾇ￯ﾼﾁ￯ﾼﾅ￡ﾀﾟ￯ﾬﾨ￨ﾁﾽ￪ﾟﾎ￪ﾊﾦ￯﾿ﾅￜﾃ￠ﾷ﾿￡ﾃﾶ￡ﾏ﾿￯ﾼﾖ￯ﾘﾁ￡ﾭﾐￏﾻ￡﾿ﾐ   216
0xad8189a90260  \$Directory     216
0xad8189a903f0  \$Directory     216
0xad8189a90580  l       216
0xad8189a908a0  \$Directory     216
0xad8189a90a30  \Windows\System32\BluetoothApis.dll     216
0xad8189a90bc0  \Windows\System32\wsnmp32.dll   216
0xad8189a90d50  \$Directory     216
0xad8189a91200  \$Directory     216
0xad8189a91390  \Windows\Fonts\arialbd.ttf      216
0xad8189a91520  \$Directory     216
0xad8189a916b0  \Windows\Fonts\arialbi.ttf      216
0xad8189a919d0  \Windows\System32\threadpoolwinrt.dll   216
0xad8189a91cf0  \$Directory     216
0xad8189a91e80  \$Directory     216
0xad8189a921a0  \$Directory     216
0xad8189a92650          216
0xad8189a927e0  \Windows\System32\winevt\Logs\Microsoft-Windows-WindowsUpdateClient%4Operational.evtx   216
0xad8189a92970  \$Directory     216
0xad8189a93140  \$Directory     216
0xad8189a93460  \Windows\System32\wuapi.dll     216
0xad8189a935f0  \$Directory     216
0xad8189a93780  \$Directory     216
0xad8189a93910  \Windows\Fonts\arial.ttf        216
0xad8189a93aa0  \Windows\Fonts\ariali.ttf       216
0xad8189a93c30  \$Directory     216
0xad8189a93dc0  \Windows\Fonts\ariblk.ttf       216
0xad8189a940e0  \Windows\Fonts\corbeli.ttf      216
0xad8189a94270  \$Directory     216
0xad8189a94400          216
0xad8189a94590  \$Directory     216
0xad8189a94720  ￮ﾐﾀ￥ﾛﾘ￉ﾢ    216
0xad8189a948b0          216
0xad8189a95210  \$Directory     216
0xad8189a953a0  \$Directory     216
0xad8189a959e0  \$Directory     216
0xad8189a96340  \Windows\System32\IDStore.dll   216
0xad8189a964d0          216
0xad8189a96660  \Windows\Fonts\corbel.ttf       216
0xad8189a967f0          216
0xad8189a96ca0  \Windows\Fonts\corbell.ttf      216
0xad8189a97600  \Windows\System32\AppContracts.dll      216
0xad8189a97ab0  \Windows\System32\Windows.Security.Authentication.Web.Core.dll  216
0xad8189a97c40  \Windows\System32\en-US\lsm.dll.mui     216
0xad8189a980f0  \Windows\System32\en-US\dhcpcore.dll.mui        216
0xad8189a988c0  \Windows\System32\snmpapi.dll   216
0xad8189a98a50  \Windows\System32\en-US\combase.dll.mui 216
0xad8189a98be0  \Dev\Query      216
0xad8189a99220  \Windows\System32\Windows.UI.Xaml.Resources.Common.dll  216
0xad8189a99b80  \Windows\Fonts\himalaya.ttf     216
0xad8189a99d10  \$Directory     216
0xad8189a9a1c0  \Windows\Fonts\himalaya.ttf     216
0xad8189a9a800  \Users\Tammam\ntuser.dat.LOG1   216
0xad8189a9b610  \Users\Tammam\ntuser.dat.LOG2   216
0xad8189a9b7a0          216
0xad8189a9bde0  \Windows\System32\radardt.dll   216
0xad8189a9c5b0          216
0xad8189a9c8d0  \Windows\System32\winevt\Logs\Microsoft-Windows-Crypto-DPAPI%4Operational.evtx  216
0xad8189a9d0a0  \Windows\System32\credui.dll    216
0xad8189a9d550  \$Directory     216
0xad8189a9d870  \$Directory     216
0xad8189ccb150  ￠ﾠﾲ￧ﾜﾁ￠ﾶ﾿￦ﾨﾮ￯ﾤﾀ￧ﾈﾀ￦ﾸﾀￋﾐ￧ﾌﾅ￡ﾾﾺ￫ﾡﾬ￢ﾸﾠ￠ﾷﾈ￢ﾡﾲ￦ﾬﾄ￡ﾴﾊ￫ﾀﾮ￪ﾤﾃ￤ﾤﾀ￐ﾈ￧ﾼﾀ￦ﾼﾃ￠ﾱﾗ￦ﾉﾪￜﾢ￠ﾬﾄ￡ﾨﾌ￦ﾷﾇ￢ﾤﾺ￬ﾛﾨ;}￫ﾷﾌ￫ﾩﾩ￨ﾐﾀ￫ﾯﾀ￧ﾼﾀￜﾀￇﾰ￡ﾠﾡￜﾀ￡ﾘﾀ￉ﾓ/￣ﾃﾳ￨ﾡﾕ    216
0xad8189ccb470  \$Directory     216
0xad8189ccb600  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8189ccb790  \Windows\Fonts\msgothic.ttc     216
0xad8189ccb920  \Dev\Query      216
0xad8189ccbab0  ￐ﾀ￈ﾁ      216
0xad8189ccbc40  \$Directory     216
0xad8189ccbdd0  \Windows\SysWOW64\wldp.dll      216
0xad8189ccc8c0  \Windows\SystemResources\imageres.dll.mun       216
0xad8189ccca50  \Windows\System32\Windows.CloudStore.dll        216
0xad8189cccbe0  \Windows\System32\execmodelproxy.dll    216
0xad8189ccd090  \$Directory     216
0xad8189ccd3b0  \$Directory     216
0xad8189ccd6d0  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada9-f75b-11ed-9cf2-000c29fd5df5}.TM.blf 216
0xad8189ccdb80  \Device\HarddiskVolume3\Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada9-f75b-11ed-9cf2-000c29fd5df5}.TM      216
0xad8189cce1c0  \Users\Tammam\AppData\Local\Microsoft\Windows\UsrClass.dat{e388ada9-f75b-11ed-9cf2-000c29fd5df5}.TMContainer00000000000000000002.regtrans-ms    216
0xad8189cce350  \Windows\System32\cdpusersvc.dll        216
0xad8189cce4e0  \Windows\Registration\R000000000006.clb 216
0xad8189cce670  \Windows\System32\en-GB\winsrv.dll.mui  216
0xad8189cce800  \Windows\System32       216
0xad8189cce990  \Windows\System32\coreaudiopolicymanagerext.dll 216
0xad8189cceb20  \Windows\System32\Windows.Data.Activities.dll   216
0xad8189ccecb0  \Windows\System32\DesktopShellExt.dll   216
0xad8189ccf160  \Windows\Fonts\simsun.ttc       216
0xad8189ccf2f0  \Windows\System32\sihost.exe    216
0xad8189ccf480  \Windows\System32\winevt\Logs\Microsoft-Windows-CloudStore%4Operational.evtx    216
0xad8189ccf610  \Windows\System32\winevt\Logs\Microsoft-Windows-SettingSync%4Operational.evtx   216
0xad8189ccf7a0  \Windows\System32       216
0xad8189ccfac0  \Windows\System32\en-US\lsm.dll.mui     216
0xad8189ccfc50  \CMNotify       216
0xad8189cd0420  \Windows\System32\SettingSync.dll       216
0xad8189cd05b0  \Windows\System32\svchost.exe   216
0xad8189cd0740  \Windows\System32\winevt\Logs\Microsoft-Windows-SettingSync%4Debug.evtx 216
0xad8189cd08d0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad8189cd0bf0  ￣ﾘﾳ￦ﾌﾹ￦ﾕﾤ￯ﾥﾤ￧ﾀﾝ￉ﾻ￨ﾎﾧￚﾮ￉ﾹￓﾡ￤ﾂﾨ￬ﾵﾁ￮ﾪﾤ￩ﾜﾹ 216
0xad8189cd10a0  \Windows\System32\en-GB\user32.dll.mui  216
0xad8189cd13c0  \Windows\Prefetch\PfPre_912ad895.mkd    216
0xad8189cd1550  \$Directory     216
0xad8189cd16e0 N￦ﾠﾶ￢ﾸﾂ￦ﾨﾀￗﾘ￮ﾅﾧ￨ﾢﾞ￢ﾪﾪ￩ﾠﾀ￦ﾏﾪￜﾍ￩ﾀﾀ\￠ﾡﾄ￧ﾘﾂￔﾺ￫ﾡﾥ￤ﾠﾁￊﾨ￮ﾡﾲ￦ﾐﾄ￥ﾡﾳ￥ﾘﾆￔﾸl￯ﾡﾵ￦ﾔﾇ￣ﾌﾀ￥ﾅﾚ￫ﾁﾑ   216
0xad8189cd1870  \Windows\System32\cdp.dll       216
0xad8189cd1a00  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿  216
0xad8189cd1b90  \Windows\System32\hcproviders.dll       216
0xad8189cd1d20  \$Directory     216
0xad8189cd21d0  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿  216
0xad8189cd2360  \Windows\System32\rometadata.dll        216
0xad8189cd24f0  \$Directory     216
0xad8189cd2680  \Windows\System32\QuietHours.dll        216
0xad8189cd2810  Lo￤ﾡﾣ￦ﾰﾀￆﾨ￣ﾡﾐ￦ﾌﾀ￦ﾬﾀ(￮ﾡﾧ￧ﾌﾁM￨ﾉﾩ￠ﾢﾢ￮ﾢﾨ￧ﾈﾀￄﾘ￡ﾡﾳ￦ﾘﾀ￧ﾐﾀ￢ﾸﾀ￥ﾜﾀn￧ﾡﾤ￧ﾜﾀￋﾸ.￥ﾡﾓ￦ﾄﾁ    216
0xad8189cd29a0  \Windows\Registration\R000000000006.clb 216
0xad8189cd2cc0  \Windows\System32\ClipboardServer.dll   216
0xad8189cd2e50  \Windows\System32\perfos.dll    216
0xad8189cd3170  \Windows\Fonts\symbol.ttf       216
0xad8189cd3490  ￢ﾊﾅe￤ﾴﾀ￦ﾞﾉ￤ﾤﾈ￤ﾾﾋ￤ﾠﾘ￬ﾦﾅ￠ﾱﾴ￯ﾽﾈ￬ﾼﾕ￡ﾙﾖ￠ﾼﾀ￤ﾐﾟ 216
0xad8189cd3620  \Windows\Fonts\symbol.ttf       216
0xad8189cd3940  \Windows\Fonts\msyh.ttc 216
0xad8189cd3c60  d￨ﾐﾀ￣ﾠﾃ￣ﾥﾢ￣ﾜﾱ￥ﾄﾲ￯ﾤﾃ￧ﾬﾧ￮ﾤﾂ￪ﾃﾼ￧ﾥﾆ￯ﾜﾂ￩ﾈﾯ￬ﾺﾐ￪ﾭﾋ￫ﾩﾴ￪ﾰﾆￏﾠ￤ﾆﾼ￨ﾫﾁ￠ﾠﾀ￮ﾨﾠ￧ﾫﾡ￣ﾘﾂ￣ﾅﾤ￣ﾥﾦ￣ﾉﾢ￣ﾔﾵￊﾨ￣ﾅﾡ￦ﾈﾷ￣ﾔﾳ￣ﾥﾡ￦ﾙﾡ￣ﾌﾰ￦ﾌﾱ￦ﾌﾷ￣ﾈﾱ5￠ﾠﾀ  216
0xad8189cd42a0  \Windows\System32       216
0xad8189cd4430  \Windows\System32\wpnprv.dll    216
0xad8189cd45c0  \$Directory     216
0xad8189cd4750  \Windows\System32\spoolss.dll   216
0xad8189cd4a70  \Windows\System32\winspool.drv  216
0xad8189cd4c00  \CMApi  216
0xad8189cd4d90  \Windows\System32\ActivationManager.dll 216
0xad8189cd50b0  \Windows\System32\TabSvc.dll    216
0xad8189cd5240  \Windows\System32\en-US\ESENT.dll.mui   216
0xad8189cd53d0  ￧ﾈﾀ(\Ta￠ﾡﾭ￢ﾤﾀ￥ﾰﾀ￤ﾄﾀￆﾈp￩ﾡﾄ￧ﾐﾀ￢ﾖﾒ\L￡ﾔﾁ￡ﾔﾕo￤ﾡﾣ￦ﾰﾀￆﾨ￣ﾡﾐ￦ﾌﾀ￦ﾬﾀ(￮ﾡﾧ￧ﾌﾁ 216
0xad8189cd5560  \Windows\System32\WpnUserService.dll    216
0xad8189cd56f0  \Windows\System32\Faultrep.dll  216
0xad8189cd5a10  \Windows\System32\NotificationController.dll    216
0xad8189cd5d30  \Users\Tammam\AppData\Local\Microsoft\Windows\WebCache\WebCacheV01.dat  216
0xad8189cd61e0  \Windows\System32\en-US\winmm.dll.mui   216
0xad8189cd6370  \Windows\System32\AppointmentActivation.dll     216
0xad8189cd6500  \CMNotify       216
0xad8189cd6690  \Windows\System32\PlaySndSrv.dll        216
0xad8189cd69b0  \Windows\System32       216
0xad8189cd6b40  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿  216
0xad8189cd6cd0  \CMNotify       216
0xad8189cd6e60  \Windows\Registration\R000000000006.clb 216
0xad8189cd7180  \Windows\System32\en-US\MsCtfMonitor.dll.mui    216
0xad8189cd7310  \$Directory     216
0xad8189cd74a0  \$Directory     216
0xad8189cd7630  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad8189cd77c0  \CMApi  216
0xad8189cd7950  \Windows\System32\TextInputMethodFormatter.dll  216
0xad8189cd7ae0  \Windows\System32\ExecModelClient.dll   216
0xad8189cd7c70  \Windows\System32\ACPBackgroundManagerPolicy.dll        216
0xad8189cd7e00  \Windows\System32\usbmon.dll    216
0xad8189cd8120  \Windows\SysWOW64\windows.storage.dll   216
0xad8189cd8440  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8189cd88f0  \Windows\System32\AppMon.dll    216
0xad8189cd8c10  \Windows\System32\WindowManagement.dll  216
0xad8189cd8da0  \Users\Tammam\AppData\Local\Microsoft\Windows\Notifications\WPNPRMRY.tmp        216
0xad8189cd90c0  \Windows\System32\en-GB\localspl.dll.mui        216
0xad8189cd93e0  \$Directory     216
0xad8189cd9570  \Users\Tammam\AppData\Local\Microsoft\Windows\WebCache\WebCacheV01.jfm  216
0xad8189cd9700  \Windows\System32\gamestreamingext.dll  216
0xad8189cd9a20  \CMNotify       216
0xad8189cd9bb0  \Windows\System32\BackgroundMediaPolicy.dll     216
0xad8189cd9d40  \Windows\System32\SmartCardBackgroundPolicy.dll 216
0xad8189cd9ed0  \Windows\System32\PrintIsolationProxy.dll       216
0xad8189cda1f0  \Windows\System32\FXSMON.dll    216
0xad8189cda380  \Windows\System32\InputService.dll      216
0xad8189cda510  \Windows\System32\SebBackgroundManagerPolicy.dll        216
0xad8189cda6a0  \Windows\System32\Windows.Networking.BackgroundTransfer.BackgroundManagerPolicy.dll     216
0xad8189cda830  \Windows\System32\dui70.dll     216
0xad8189cda9c0  \Windows\System32\tcpmon.dll    216
0xad8189cdab50  \Windows\Fonts\msyh.ttc 216
0xad8189cdae70  \$Directory     216
0xad8189cdb190  ￨ﾭﾈ￧ﾄﾍ￡ﾖﾟ￤ﾠﾀ￬ﾦﾅ￉ﾵ￬ﾳﾃ￬ﾇﾩￆﾸ￬ﾰﾀ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￨ﾍﾈ!￨ﾭﾈ￬ﾏﾁ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾀﾳ￬ﾳﾃ￬ﾳﾌ      216
0xad8189cdb320  \Windows\System32\MTFServer.dll 216
0xad8189cdb4b0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8189cdb640  \Windows\Registration\R000000000006.clb 216
0xad8189cdb960  \CMNotify       216
0xad8189cdbaf0  \Windows\System32\notificationplatformcomponent.dll     216
0xad8189cdbc80  \Dev\Query      216
0xad8189cdbe10  \Users\Tammam\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db-shm  216
0xad8189cdc130  \Users\Tammam\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db-wal  216
0xad8189cdc2c0  \CMNotify       216
0xad8189cdc450  \Windows\Registration\R000000000006.clb 216
0xad8189cdc5e0  \Windows\System32\ShareHost.dll 216
0xad8189cdc770  \Windows\System32\UIAutomationCore.dll  216
0xad8189cdc900  \Windows\System32\Windows.StateRepositoryClient.dll     216
0xad8189cdcc20  \Windows\System32\tokenbinding.dll      216
0xad8189cdcdb0  \Windows\System32\TokenBroker.dll       216
0xad8189cdd0d0  \Windows\System32\msxml6.dll    216
0xad8189cdd260  \Windows\System32\InputLocaleManager.dll        216
0xad8189cdd3f0  \Windows\Fonts\verdana.ttf      216
0xad8189cdd710  \Windows\System32\Windows.Networking.Connectivity.dll   216
0xad8189cdd8a0  \Users\Tammam\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db      216
0xad8189cdda30  \Windows\System32\msxml6r.dll   216
0xad8189cddbc0  \$Directory     216
0xad8189cddd50  \CMApi  216
0xad8189cddee0  \Windows\System32\C_1251.NLS    216
0xad8189cde390          216
0xad8189cde520  \Windows\System32\wlidprov.dll  216
0xad8189cde6b0  \Windows\System32\C_1250.NLS    216
0xad8189cde840  \Windows\System32\dusmapi.dll   216
0xad8189cde9d0  \Windows\System32\MTF.dll       216
0xad8189cdeb60  \Windows\System32\Windows.System.Launcher.dll   216
0xad8189cdecf0  \Windows\System32\twinui.appcore.dll    216
0xad8189cdee80  \Windows\Registration\R000000000006.clb 216
0xad8189cdf330          216
0xad8189cdf4c0  \Windows\System32\CapabilityAccessManager.dll   216
0xad8189cdf650  \Windows\System32\drvstore.dll  216
0xad8189cdf7e0  \Windows\System32\AppResolver.dll       216
0xad8189cdfb00  \Windows\System32\PackageStateChangeHandler.dll 216
0xad8189cdfc90  \Windows\System32\C_1254.NLS    216
0xad8189cdfe20  \Windows\System32\C_1253.NLS    216
0xad8189ce0140  \Windows\System32\TileDataRepository.dll        216
0xad8189ce02d0  \Windows\System32\C_1256.NLS    216
0xad8189ce05f0  \Windows\System32\winevt\Logs\Microsoft-Windows-AppXDeployment%4Operational.evtx        216
0xad8189ce0780  \Windows\System32\UiaManager.dll        216
0xad8189ce0aa0          216
0xad8189ce0c30  \Windows\System32\daxexec.dll   216
0xad8189ce10e0  \$Directory     216
0xad8189ce1590  \$Directory     216
0xad8189ce1720  \Windows\System32\keyiso.dll    216
0xad8189ce1a40  \Endpoint       216
0xad8189ce1d60  \$Directory     216
0xad8189ce2210  \Dev\Query      216
0xad8189ce23a0  ￤ﾐﾟ￢ﾀﾂ;ￎﾀ8￯﾿ﾽ￨ﾃﾭ￡ﾰﾀ#ￃﾹￂﾲ￠ﾶﾷ￣ﾄﾰￄﾂￃﾫ?￥ﾔﾀ￈ﾃ￡ﾸﾀ￉ﾻ)￤ﾂﾀ￈ﾀ￪ﾨﾀ    216
0xad8189ce2530  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad8189ce26c0  \$Directory     216
0xad8189ce2850  \$Directory     216
0xad8189ce29e0  \Windows\System32\spool\prtprocs\x64\winprint.dll       216
0xad8189ce2b70  \$Directory     216
0xad8189ce2d00  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8189ce31b0  \Windows\System32\container.dll 216
0xad8189ce3b10  \$Directory     216
0xad8189ce3ca0  \$Directory     216
0xad8189ce4150  \Windows\System32\mssrch.dll    216
0xad8189ce42e0  \Windows\SysWOW64\msasn1.dll    216
0xad8189ce4600  \Windows\SysWOW64\powrprof.dll  216
0xad8189ce4920  \Windows\System32\en-GB\win32spl.dll.mui        216
0xad8189ce4c40  \Windows\System32\win32spl.dll  216
0xad8189ce4dd0  \Windows\System32\Windows.CloudStore.Schema.Shell.dll   216
0xad8189ce5410  \Windows\System32\AppExtension.dll      216
0xad8189ce55a0  ￯ﾽﾈ￫ﾤﾕ￠ﾽﾝ￠ﾼﾀ￤ﾐﾟ        216
0xad8189ce5be0  \Windows\System32\cdpsvc.dll    216
0xad8189ce5d70  \ProgramData\Microsoft\Windows Security Health\Logs\SHS-05222023-003202-7-7f-19041.1.amd64fre.vb_release.191206-1406.etl        216
0xad8189ce6090  \Windows\SysWOW64\cryptsp.dll   216
0xad8189ce6220  \Windows\System32\tquery.dll    216
0xad8189ce6860  \Windows\System32\wpnclient.dll 216
0xad8189ce6b80  \Windows\System32\ContentDeliveryManager.Utilities.dll  216
0xad8189ce6ea0  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8189ce7670  \Windows\System32\wshbth.dll    216
0xad8189ce7b20  \Windows\System32\inetpp.dll    216
0xad8189ce7cb0  \Endpoint       216
0xad8189ce7e40  \Windows\System32\twinui.pcshell.dll    216
0xad8189ce8c50  ￧ﾺﾉ￤ﾠﾐ￪ﾮﾋￆﾠ  216
0xad8189ce8de0  \CMNotify       216
0xad8189ce9100  \CMNotify       216
0xad8189ce9290  \Windows\System32       216
0xad8189ce9420  \Windows\System32\Clipc.dll     216
0xad8189ce95b0  \$Directory     216
0xad8189ce9740  \Windows\SysWOW64\profapi.dll   216
0xad8189ce9bf0  \Windows\System32\en-US\mswsock.dll.mui 216
0xad8189cea0a0  \Dev\Query      216
0xad8189cea230  \Windows\System32\sbservicetrigger.dll  216
0xad8189cea870  \$Directory     216
0xad8189ceaa00  \Windows\CSC    216
0xad8189ceab90  \Windows\CSC\v2.0.6     216
0xad818c056150  \SwDevice       216
0xad818c056470  \Windows\CSC\v2.0.6\pq  216
0xad818c056600  \Windows\Fonts\cambria.ttc      216
0xad818c056920  \Windows\CSC\v2.0.6\temp        216
0xad818c056c40  \Windows\CSC\v2.0.6\namespace   216
0xad818c056dd0  \Dev\Query      216
0xad818c0570f0  \SwDevice       216
0xad818c057280  \$Directory     216
0xad818c0575a0  ￨ﾩﾁ￤ﾄﾀ￣ﾾﾱ￮ﾣﾀ￨ﾠﾂ￤ﾄﾂ￠ﾢﾊ￮ﾇﾀ￨ﾠﾄ 216
0xad818c0578c0  \$Directory     216
0xad818c057be0  \Windows\System32\spool\drivers\W32X86\PCC      216
0xad818c057d70  \$ConvertToNonresident  216
0xad818c058090  \$MapAttributeValue     216
0xad818c058220  ￨ﾺﾗ      216
0xad818c058540  \Windows\System32\spool\drivers\W32X86\PCC      216
0xad818c0586d0  \Windows\System32\wpnapps.dll   216
0xad818c058860  \Windows\en-GB\explorer.exe.mui 216
0xad818c0589f0  \$Directory     216
0xad818c058d10  \Windows\System32\spool\drivers\x64\PCC 216
0xad818c0591c0  \Windows\System32\vaultcli.dll  216
0xad818c059670  \Windows\System32\spool\drivers\x64\PCC 216
0xad818c059b20  \Windows\Registration\R000000000006.clb 216
0xad818c059cb0  \$Directory     216
0xad818c059e40  ￛ﾿￯ﾽﾀ￘ﾏ￤ﾽﾠￓﾻ=ￍﾽ=￯ﾽﾠ￢ﾼﾁ￯ﾼﾆ￣ﾼﾊ￦ﾀﾐￇﾭ￧ﾨﾈ￫ﾴﾐ￮ﾼﾋ￠ﾨﾀ     216
0xad818c05aac0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c05ac50  \Windows\Fonts\seguisb.ttf      216
0xad818c05ade0  \$Directory     216
0xad818c05b100  \$Directory     216
0xad818c05b5b0  \Windows\Fonts\arial.ttf        216
0xad818c05ba60  \$Directory     216
0xad818c05bd80          216
0xad818c05c230  \$Directory     216
0xad818c05c3c0  \Users\Tammam\AppData\Local\Microsoft\Windows\Caches\{AFBF9F1A-8EE8-4C77-AF34-C647E37CA0D9}.1.ver0x0000000000000001.db  216
0xad818c05c550  \Windows\System32\NotificationControllerPS.dll  216
0xad818c05ca00  \Endpoint       216
0xad818c05cb90  \Endpoint       216
0xad818c05cd20  \CMNotify       216
0xad818c05ceb0  \CMNotify       216
0xad818c05d4f0  \Windows\System32\StartTileData.dll     216
0xad818c05d810  ￣ﾆﾰ￨ﾭﾈ￣ﾁﾆ￨ﾭﾄ￨ﾵﾁ￯ﾽﾐ￣ﾍﾅ￤ﾣﾉ￬ﾮﾋ￤ﾗﾨ￯﾿ﾘ￫ﾫ﾿r        216
0xad818c05db30  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad818c05e170  \$Directory     216
0xad818c05e7b0          216
0xad818c05e940  \$Directory     216
0xad818c05f110  \Endpoint       216
0xad818c05f8e0  \Windows\System32\winevt\Logs\Microsoft-Windows-Shell-Core%4Operational.evtx    216
0xad818c05fc00  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\databases\Databases.db     216
0xad818c05fd90  \Windows\System32\AppxAllUserStore.dll  216
0xad818c060240  \Windows\System32\winevt\Logs\Microsoft-Windows-Shell-Core%4AppDefaults.evtx    216
0xad818c060560  \Windows\System32\winevt\Logs\Microsoft-Windows-AppReadiness%4Admin.evtx        216
0xad818c060880  \$Directory     216
0xad818c060a10  \$Directory     216
0xad818c060d30  \Windows\System32\winevt\Logs\Microsoft-Windows-AppReadiness%4Operational.evtx  216
0xad818c061370  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818c061500  \$Directory     216
0xad818c061690  \Windows\System32\webservices.dll       216
0xad818c0619b0  \Windows\System32\winevt\Logs\Microsoft-Windows-AppXDeploymentServer%4Operational.evtx  216
0xad818c061b40  \Windows\System32\winbrand.dll  216
0xad818c061cd0  \Windows\SysWOW64\MrmCoreR.dll  216
0xad818c061e60  \Windows\System32\winevt\Logs\Microsoft-Windows-AppXDeploymentServer%4Restricted.evtx   216
0xad818c062180  \$Directory     216
0xad818c062310  \Windows\System32\winevt\Logs\Microsoft-Client-Licensing-Platform%4Admin.evtx   216
0xad818c0624a0  \Windows\SystemResources\zipfldr.dll.mun        216
0xad818c062c70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\TempState\TileCache_100_3_PNGEncoded_Header.bin    216
0xad818c0632b0  \Windows\System32\OpcServices.dll       216
0xad818c0635d0  \Windows\System32\AppxPackaging.dll     216
0xad818c063760  \Windows\SysWOW64\AudioSes.dll  216
0xad818c063c10  \$Directory     216
0xad818c0640c0  ￩ﾈﾰ￨ﾸﾔ￉ﾋ   216
0xad818c0643e0  \$Directory     216
0xad818c064700  \Windows\Fonts\seguihis.ttf     216
0xad818c064890  \$Directory     216
0xad818c064d40  \Windows\System32\wlidcredprov.dll      216
0xad818c064ed0  \Windows\Fonts  216
0xad818c0651f0  \$Directory     216
0xad818c065510  \Windows\SysWOW64\msftedit.dll  216
0xad818c0656a0  \$Directory     216
0xad818c065830  \$Directory     216
0xad818c065b50  \Users\Tammam\AppData\Local\Temp\d6f37e47-3688-486f-acd2-27f8f30d7934.tmp       216
0xad818c066190  \Windows\System32       216
0xad818c0664b0  \$Directory     216
0xad818c066af0  \$Directory     216
0xad818c066c80  \Windows\System32\en-GB\user32.dll.mui  216
0xad818c067450  \Windows\System32\en-US\msxml6r.dll.mui 216
0xad818c067a90  \$Directory     216
0xad818c0683f0  \$Directory     216
0xad818c068580  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Session Storage\000006.log 216
0xad818c068710  \Windows\SysWOW64\Windows.Graphics.dll  216
0xad818c068a30  \$Directory     216
0xad818c068d50  \$Directory     216
0xad818c068ee0  \$Directory     216
0xad818c069200  \$Directory     216
0xad818c069840  \$Directory     216
0xad818c0699d0  \$Directory     216
0xad818c069b60  \Windows\Fonts\seguisb.ttf      216
0xad818c069e80  \$Directory     216
0xad818c06a1a0  \Windows\Fonts\ariblk.ttf       216
0xad818c06a330  \$Directory     216
0xad818c06a4c0  \$Directory     216
0xad818c06a650  \Windows\Fonts\comic.ttf        216
0xad818c06a7e0  \Windows\Fonts\comici.ttf       216
0xad818c06a970  \$Directory     216
0xad818c06ab00  \Windows\Fonts\comicz.ttf       216
0xad818c06ac90  \$Directory     216
0xad818c06b2d0  \$Directory     216
0xad818c06b460  \$Directory     216
0xad818c06b5f0  \$Directory     216
0xad818c06b780  \Windows\Fonts\comicbd.ttf      216
0xad818c06b910  \$Directory     216
0xad818c06baa0  \$Directory     216
0xad818c06bdc0  \lsass  216
0xad818c06c0e0          216
0xad818c06c270  ￣ﾡﾇ￣ﾻﾲ    216
0xad818c06c400  \Windows\Fonts\Candarali.ttf    216
0xad818c06c720          216
0xad818c06c8b0  ￢ﾂﾔ       216
0xad818c06d080          216
0xad818c06d210          216
0xad818c06d9e0  \$Directory     216
0xad818c06db70          216
0xad818c06e7f0          216
0xad818c06eca0          216
0xad818c06ee30          216
0xad818c070a50  \$Directory     216
0xad818c071220  \Windows\Fonts\seguisym.ttf     216
0xad818c0713b0  \Windows\Fonts\ebrima.ttf       216
0xad818c0716d0  \Windows\Fonts\msjh.ttc 216
0xad818c0732f0  \Windows\System32\wuuhext.dll   216
0xad818c1431e0  \Windows\Fonts\calibri.ttf      216
0xad818c143370  \$Directory     216
0xad818c143690  \$Directory     216
0xad818c143820  \Users\Tammam\AppData\Local\Temp\208026d8-b4f1-43b4-8dee-4c244c95b4ea.tmp       216
0xad818c1439b0  \Windows\Fonts\micross.ttf      216
0xad818c144180  \$Directory     216
0xad818c144630  \Windows\Fonts\segoeuib.ttf     216
0xad818c1447c0  \$Directory     216
0xad818c144950  \Windows\SysWOW64\cryptui.dll   216
0xad818c144ae0  \$Directory     216
0xad818c1452b0  \$Directory     216
0xad818c145440  \$Directory     216
0xad818c1455d0  \$Directory     216
0xad818c145a80  \$Directory     216
0xad818c145c10  \Windows\System32\winrnr.dll    216
0xad818c1460c0  \$Directory     216
0xad818c1463e0  \$Directory     216
0xad818c146570  \Windows\System32\msi.dll       216
0xad818c146a20  \Windows\SysWOW64\jscript9.dll  216
0xad818c146d40  \$Directory     216
0xad818c146ed0  \$Directory     216
0xad818c147510  \$Directory     216
0xad818c1476a0  \$Directory     216
0xad818c147830  \Windows\System32\dxva2.dll     216
0xad818c1479c0  \Windows\Fonts\seguiemj.ttf     216
0xad818c147ce0  \$Directory     216
0xad818c148190  \Windows\Fonts\georgiab.ttf     216
0xad818c148320  \Windows\SysWOW64\d3d10warp.dll 216
0xad818c1484b0  \$Directory     216
0xad818c148640  \$Directory     216
0xad818c1487d0  \Windows\Fonts\georgia.ttf      216
0xad818c148960  \$Directory     216
0xad818c148e10  \$Directory     216
0xad818c149450  \Windows\Fonts\georgiai.ttf     216
0xad818c149770  \Windows\System32\wbem\WmiPrvSD.dll     216
0xad818c149c20  \$Directory     216
0xad818c14a3f0  \Windows\SysWOW64\drvstore.dll  216
0xad818c14a710  \Windows\System32\ncobjapi.dll  216
0xad818c14a8a0  \$Directory     216
0xad818c14abc0  \$Directory     216
0xad818c14b6b0  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy      216
0xad818c14b840  \Windows\SysWOW64\dinput8.dll   216
0xad818c14bcf0  \$Directory     216
0xad818c14be80  \Windows\System32\wbem\wbemess.dll      216
0xad818c14c4c0  \$Directory     216
0xad818c14c650  \Windows\Fonts\times.ttf        216
0xad818c14cb00  \Windows\System32\wbem\WmiPrvSE.exe     216
0xad818c14cc90  \Windows\Fonts\timesbd.ttf      216
0xad818c14d140  \Windows\System32\wbem\WmiPrvSE.exe     216
0xad818c14d460  \Windows\Fonts\timesbi.ttf      216
0xad818c14dc30  \Windows\System32\wbem\NCProv.dll       216
0xad818c14ddc0  \$Directory     216
0xad818c14e270  \Windows\System32       216
0xad818c14e400  \Windows\Fonts\timesi.ttf       216
0xad818c14e590  \Windows\Registration\R000000000006.clb 216
0xad818c14ea40          216
0xad818c14ebd0  \Windows\System32\en-GB\user32.dll.mui  216
0xad818c14ed60  \$Directory     216
0xad818c14eef0  \Windows\Fonts\calibrib.ttf     216
0xad818c14f210          216
0xad818c14f6c0  \wkssvc 216
0xad818c14f850  \Windows\Fonts\arial.ttf        216
0xad818c14fb70  \$Directory     216
0xad818c150340  \Windows\System32\pdh.dll       216
0xad818c150660  \$Directory     216
0xad818c150980  \Windows\System32\wbem\cimwin32.dll     216
0xad818c150ca0  \$Directory     216
0xad818c1512e0  \$Directory     216
0xad818c151470  \Windows\System32\framedynos.dll        216
0xad818c151600  \$ConvertToNonresident  216
0xad818c151920          216
0xad818c1520f0  \$Directory     216
0xad818c152730  \Windows\System32\winevt\Logs\Microsoft-Windows-WMI-Activity%4Operational.evtx  216
0xad818c152be0  \Windows\Fonts\calibrili.ttf    216
0xad818c152d70  \Windows\System32\WinBioPlugIns\winbiostorageadapter.dll        216
0xad818c1536d0  \$Directory     216
0xad818c153860          216
0xad818c1539f0  \Windows\System32\networkexplorer.dll   216
0xad818c1541c0  \$Directory     216
0xad818c154350  \Windows\System32\WinBioDatabase\51F39552-1075-4199-B513-0C10EA185DB0.DAT       216
0xad818c1544e0  \$Directory     216
0xad818c154800  \$Directory     216
0xad818c154990  \Windows\System32\cldapi.dll    216
0xad818c154cb0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818c154e40  \$Directory     216
0xad818c155ac0  \Windows\System32\en-US\TimeBrokerServer.dll.mui        216
0xad818c156100  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Network\Cookies    216
0xad818c156290  \Windows\Fonts\consola.ttf      216
0xad818c156420  \$Directory     216
0xad818c1565b0  \$Directory     216
0xad818c156740  \$Directory     216
0xad818c1568d0  \$Directory     216
0xad818c156a60  \$Directory     216
0xad818c156bf0  \Windows\System32\apisampling.dll       216
0xad818c156d80  \$Directory     216
0xad818c1570a0  \CMNotify       216
0xad818c157230  \$Directory     216
0xad818c157550  \$Directory     216
0xad818c1576e0  \Windows\System32\shdocvw.dll   216
0xad818c157a00  \Windows\SysWOW64\MP3DMOD.DLL   216
0xad818c157b90  \Windows\Fonts\consolab.ttf     216
0xad818c157d20  \Windows\System32\en-GB\SHCore.dll.mui  216
0xad818c1581d0  \$Directory     216
0xad818c158360  \$Directory     216
0xad818c1584f0          216
0xad818c158680  \$Directory     216
0xad818c158810  \$Directory     216
0xad818c158b30  \Windows\Fonts\pala.ttf 216
0xad818c159170  \CMApi  216
0xad818c159300  \Windows\System32\security.dll  216
0xad818c159490  \Windows\Fonts\consolai.ttf     216
0xad818c159ad0  \$Directory     216
0xad818c159c60  \$Directory     216
0xad818c15a5c0  \$Directory     216
0xad818c15a8e0  \Program Files\WindowsApps\Microsoft.VCLibs.140.00_14.0.27323.0_x64__8wekyb3d8bbwe\msvcp140_app.dll     216
0xad818c15b6f0  \$Directory     216
0xad818c15b880          216
0xad818c15ba10  \$Directory     216
0xad818c15bba0  \CMApi  216
0xad818c15bec0  \$Directory     216
0xad818c15c370  \$Directory     216
0xad818c15c500  \$Directory     216
0xad818c15c690  \Windows\System32\wbem\en-US\cimwin32.dll.mui   216
0xad818c15ccd0  \$Directory     216
0xad818c15ce60  \CMNotify       216
0xad818c15d4a0  \$Directory     216
0xad818c15d7c0  \Windows\SysWOW64\prnfldr.dll   216
0xad818c15de00  \Windows\SysWOW64\wdigest.dll   216
0xad818c15e2b0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818c15e440  \$Directory     216
0xad818c15e5d0  \Windows\SysWOW64\Windows.UI.Xaml.dll   216
0xad818c15ec10  \Windows\SysWOW64\edgehtml.dll  216
0xad818c15eda0  \$Directory     216
0xad818c15f0c0  \CMNotify       216
0xad818c15f250  \Windows\SysWOW64\rtutils.dll   216
0xad818c15f570  \$Directory     216
0xad818c15f700  \$Directory     216
0xad818c15fa20  \$Directory     216
0xad818c15fbb0  \$Directory     216
0xad818c15fd40  \$Directory     216
0xad818c15fed0  \$Directory     216
0xad818c160380  \$Directory     216
0xad818c160510  \$Directory     216
0xad818c1606a0  \$Directory     216
0xad818c1609c0  \$Directory     216
0xad818c160b50  \$Directory     216
0xad818c160e70  \$Directory     216
0xad818c161190  \$Directory     216
0xad818c161320  \$Directory     216
0xad818c1614b0  \$Directory     216
0xad818c161640  \Windows\System32\WMADMOE.DLL   216
0xad818c1617d0  \$Directory     216
0xad818c161960  \$Directory     216
0xad818c161af0  \$Directory     216
0xad818c161c80  \$Directory     216
0xad818c161e10  \$Directory     216
0xad818c162130  \$Directory     216
0xad818c1622c0  \$Directory     216
0xad818c162450  \$Directory     216
0xad818c1625e0  \$Directory     216
0xad818c162a90  \$Directory     216
0xad818c162c20  \$Directory     216
0xad818c163260  \$Directory     216
0xad818c163580  \$Directory     216
0xad818c163bc0  \Windows\System32\Windows.Globalization.Fontgroups.dll  216
0xad818c164200  \$Directory     216
0xad818c1649d0  \$Directory     216
0xad818c164b60  \$Directory     216
0xad818c164cf0  \$Directory     216
0xad818c164e80  \Windows\Fonts\arial.ttf        216
0xad818c1651a0  \$Directory     216
0xad818c1657e0  \$Directory     216
0xad818c166460  \Windows\Fonts\arialbd.ttf      216
0xad818c166780  \Windows\Fonts\ariali.ttf       216
0xad818c166910  \$Directory     216
0xad818c166aa0  \$Directory     216
0xad818c166c30  \Windows\Fonts\ariblk.ttf       216
0xad818c167720  \$Directory     216
0xad818c1678b0  \$Directory     216
0xad818c167a40  \$Directory     216
0xad818c167bd0  \Windows\Fonts\arialbi.ttf      216
0xad818c167ef0  \Sessions\1\AppContainerNamedObjects\S-1-15-2-515815643-2845804217-1874292103-218650560-777617685-4287762684-137415000  216
0xad818c168080  \Windows\Fonts\consolaz.ttf     216
0xad818c168210  \$Directory     216
0xad818c1686c0          216
0xad818c1689e0  \$Directory     216
0xad818c168b70  \Program Files\VMware\VMware Tools\vmtoolsd.exe 216
0xad818c168e90          216
0xad818c1691b0  \Windows\Fonts\constanb.ttf     216
0xad818c1694d0  ￬ﾽﾨ￥ﾝﾅ￉ﾢ   216
0xad818c169660          216
0xad818c1697f0  \Windows\Fonts\marlett.ttf      216
0xad818c169b10  \Windows\Fonts\segoeui.ttf      216
0xad818c16a2e0          216
0xad818c16a600  \Windows\SystemApps\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\StartMenuExperienceHost.exe 216
0xad818c16ac40  ￪ﾳﾠ￥ﾛﾳ￉ﾢ   216
0xad818c16add0  \$Directory     216
0xad818c16b0f0  \LOCAL\mojo.5328.5452.9195981920864288768       216
0xad818c16b410  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\TextInputHost.exe 216
0xad818c16b5a0  \$Directory     216
0xad818c16ba50  \$Directory     216
0xad818c16c220  \$Directory     216
0xad818c16c3b0  \Windows\Fonts\l_10646.ttf      216
0xad818c16c540  \$Directory     216
0xad818c16c860  \Windows\System32\C_932.NLS     216
0xad818c16cb80  \$Directory     216
0xad818c16cd10  \Windows\Fonts\lucon.ttf        216
0xad818c16cea0  \Windows\Fonts\pala.ttf 216
0xad818c16d350  \Windows\System32\cryptxml.dll  216
0xad818c16d670  \Windows\SystemResources\Windows.UI.ShellCommon\Windows.UI.ShellCommon.pri      216
0xad818c16d990  \$Directory     216
0xad818c16db20  \Windows\Fonts\palabi.ttf       216
0xad818c16de40  \Windows\Fonts\lucon.ttf        216
0xad818c16e160  \Windows\Fonts\palai.ttf        216
0xad818c16e480  \Windows\Fonts\msgothic.ttc     216
0xad818c16e7a0  \$Directory     216
0xad818c16e930  \Windows\Fonts\palab.ttf        216
0xad818c16eac0  \$Directory     216
0xad818c16ec50  \Windows\Fonts\l_10646.ttf      216
0xad818c16ede0  \Windows\Fonts\mingliub.ttc     216
0xad818c16f100  \Windows\Fonts\mingliub.ttc     216
0xad818c16f290  \Windows\rescache\_merged\2914275825\995153883.pri      216
0xad818c16f420  \Windows\Fonts\taile.ttf        216
0xad818c16f5b0  \Windows\Fonts\taileb.ttf       216
0xad818c16f740  \Windows\Fonts\times.ttf        216
0xad818c16f8d0  \Windows\Fonts\sylfaen.ttf      216
0xad818c16fa60  \Windows\Fonts\simsun.ttc       216
0xad818c16fd80  \Windows\Fonts\Gabriola.ttf     216
0xad818c1700a0  \Windows\Fonts\mvboli.ttf       216
0xad818c170230  \Windows\Fonts\simsunb.ttf      216
0xad818c1703c0  \Windows\System32\RuntimeBroker.exe     216
0xad818c170550  \Windows\Fonts\msgothic.ttc     216
0xad818c1706e0  \Windows\Fonts\segoesc.ttf      216
0xad818c170870  \Windows\System32\winevt\Logs\Microsoft-Windows-Diagnosis-DPS%4Operational.evtx 216
0xad818c170a00  \Windows\Fonts\Gabriola.ttf     216
0xad818c170eb0  \Windows\Fonts\mingliub.ttc     216
0xad818c1711d0  \Windows\Fonts\taile.ttf        216
0xad818c171360  \Windows\Fonts\sylfaen.ttf      216
0xad818c1714f0  \Windows\System32\C_936.NLS     216
0xad818c171680  \Windows\Fonts\mvboli.ttf       216
0xad818c1719a0  \Windows\Fonts\simsunb.ttf      216
0xad818c171cc0  \Windows\Fonts\mingliub.ttc     216
0xad818c172300  \Windows\Fonts\msjh.ttc 216
0xad818c172940  ￦ﾥﾁ￧﾿ﾺ    216
0xad818c172ad0  \Windows\Fonts\segoeui.ttf      216
0xad818c172c60  \Windows\System32\en-GB\user32.dll.mui  216
0xad818c173110  \Windows\System32\en-GB\ApplicationFrame.dll.mui        216
0xad818c1738e0  \Windows\Fonts\msjhbd.ttc       216
0xad818c173d90  \Windows\Fonts\msjhl.ttc        216
0xad818c174240  \$Directory     216
0xad818c1746f0          216
0xad818c175500  l       216
0xad818c175690  ￪ﾍﾐ￮ﾻﾧￆﾻ    216
0xad818c1759b0  \Windows\System32\fontgroupsoverride.dll        216
0xad818c175b40          216
0xad818c176310  \Windows\Fonts\timesbd.ttf      216
0xad818c1764a0  \LOCAL\mojo.5328.5452.9195981920864288768       216
0xad818c1767c0  \$Directory     216
0xad818c176950          216
0xad818c177120  \Windows\Fonts\timesi.ttf       216
0xad818c1778f0  \Users\Tammam\AppData\Local\Temp\9659a81d-1573-4846-8eed-1ac759a49771.tmp       216
0xad818c1799c0  ￬ﾾﾎ￮ﾾﾗ￡ﾟﾹ￣ﾷﾳ￫ﾌﾎ￯ﾒﾧ￫ﾴﾰ
                           ￐ﾣ￬ﾽﾎ￨ﾭﾨￇﾙ       216
0xad818c17b2c0  \Program Files\WindowsApps\Microsoft.VCLibs.140.00_14.0.27323.0_x64__8wekyb3d8bbwe\vcruntime140_app.dll 216
0xad818c17c0d0  \Windows\System32\mscoree.dll   216
0xad818c17db60  \$Directory     216
0xad818c17fdc0  \$Directory     216
0xad818c180ef0  \$Directory     216
0xad818c181080  \$Directory     216
0xad818c182980  \Windows\System32\Windows.Web.dll       216
0xad818c3a1500  \$Directory     216
0xad818c3a1820  \$Directory     216
0xad818c3a1e60  ￨ﾥﾈ￢ﾑﾜ￤ﾠﾐ￧ﾒﾉ￡ﾠﾤ￨ﾥﾈ￢ﾑﾼ￤ﾄﾠ￤ﾡﾖ￮ﾲﾁￇﾀ       216
0xad818c3a2310  \$Directory     216
0xad818c3a27c0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_48.db  216
0xad818c3a3120  \Windows\System32\bitsperf.dll  216
0xad818c3a35d0  \Windows\Fonts\times.ttf        216
0xad818c3a3760  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad818c3a3c10  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Network\Reporting and NEL-journal  216
0xad818c3a40c0  \Windows\System32\wosc.dll      216
0xad818c3a4a20  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818c3a7a90          216
0xad818c3a8260  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818c3a83f0  \Windows\System32\svchost.exe   216
0xad818c3a8580  \Windows\System32\bitsigd.dll   216
0xad818c3a9840  \Windows\System32\oleaccrc.dll  216
0xad818c3a99d0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818c3a9b60  ￭ﾑﾦ￥ﾉﾤ￯ﾼﾺ￯﾿ﾽ￯﾿ﾸ￯ﾾﾤ￬ﾐﾂ￣ﾮﾀￇ﾿ￋﾽ￣ﾳﾀￃ﾿￥ﾡﾬ￫ﾬﾤ￯ﾼﾀ￭ﾀﾉￛﾼ￯ﾽﾸ￮ﾴﾀ￦ﾘﾐ￧ﾪﾶ￯ﾴﾢ￤ﾀﾂ￣ﾬﾽ￯ﾼﾂ￤ﾀﾆ￪ﾙﾥ￥ﾍﾌ    216
0xad818c3aa330  \Windows\System32\upnp.dll      216
0xad818c3aa650  \Windows\System32       216
0xad818c3aa7e0  \$Directory     216
0xad818c3aab00  ￮ﾴﾀ￦ﾝﾖ￧﾿ﾺ   216
0xad818c3aae20  \Windows\Registration\R000000000006.clb 216
0xad818c3ab140  \Users\Tammam\AppData\Local\Temp\3bc7eabb-964a-47a3-b8b9-96feda2dfcc4.tmp       216
0xad818c3ab2d0  \Windows\System32\SecurityHealthSSO.dll 216
0xad818c3ab910  \Windows\Fonts\ariali.ttf       216
0xad818c3abaa0  \Windows\Fonts\timesbi.ttf      216
0xad818c3ac270  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818c3ac400  \Windows\Fonts\timesi.ttf       216
0xad818c3ac590  \Windows\Fonts\arialbd.ttf      216
0xad818c3ac720  \Windows\System32\configmanager2.dll    216
0xad818c3ac8b0  \Windows\Fonts\times.ttf        216
0xad818c3aca40  \Windows\System32\Windows.System.Profile.PlatformDiagnosticsAndUsageDataSettings.dll    216
0xad818c3acef0  \$Directory     216
0xad818c3ad3a0  \Windows\Fonts\arialbi.ttf      216
0xad818c3ad530  \Windows\Fonts\ariblk.ttf       216
0xad818c3ad6c0  \Windows\Fonts\timesbd.ttf      216
0xad818c3ad850  \Windows\System32\dmenrollengine.dll    216
0xad818c3adb70  \Windows\Fonts\ariali.ttf       216
0xad818c3add00  \Windows\Fonts\segoeui.ttf      216
0xad818c3ade90  \Windows\Fonts\seguisb.ttf      216
0xad818c3ae1b0  \Windows\System32\trie.dll      216
0xad818c3ae340  \Windows\Fonts\timesbd.ttf      216
0xad818c3ae4d0  \Windows\Fonts\timesbi.ttf      216
0xad818c3ae7f0  \Windows\Fonts\segoeuib.ttf     216
0xad818c3ae980  \Dev\Query      216
0xad818c3aeb10  \Windows\Fonts\timesi.ttf       216
0xad818c3aee30  \Windows\Fonts\ariblk.ttf       216
0xad818c3af150  \Users\Tammam\AppData\Local\Temp\ab52b713-35cf-4704-b8f4-58ee1edee409.tmp       216
0xad818c3af2e0  \Windows\Fonts\segoeuil.ttf     216
0xad818c3af470  \Windows\Fonts\segoeuisl.ttf    216
0xad818c3af600  \Windows\Fonts\segoeuiz.ttf     216
0xad818c3af790  \Windows\System32\en-GB\oleaccrc.dll.mui        216
0xad818c3af920  \Windows\Fonts\seguibl.ttf      216
0xad818c3afab0  \$Directory     216
0xad818c3afc40  \Windows\System32\oleacc.dll    216
0xad818c3afdd0  \Windows\Fonts\StaticCache.dat  216
0xad818c3b0410  \Windows\Fonts\segoeuii.ttf     216
0xad818c3b05a0  \Windows\Fonts\seguibli.ttf     216
0xad818c3b0730  \Windows\Fonts\seguili.ttf      216
0xad818c3b08c0  \Windows\System32\SndVolSSO.dll 216
0xad818c3b0a50  \Windows\System32\usoapi.dll    216
0xad818c3b0d70  \$Directory     216
0xad818c3b13b0  \$Directory     216
0xad818c3b1860  \Windows\System32\dmcfgutils.dll        216
0xad818c3b1b80  \Windows\Fonts\seguisli.ttf     216
0xad818c3b1ea0  \lsass  216
0xad818c3b21c0  \Windows\System32\edputil.dll   216
0xad818c3b24e0  \$Directory     216
0xad818c3b2670  \Windows\System32\dmxmlhelputils.dll    216
0xad818c3b2800  \Windows\Fonts\seguisbi.ttf     216
0xad818c3b2990  \$Directory     216
0xad818c3b2b20  \Windows\Fonts\msyhbd.ttc       216
0xad818c3b2cb0  \$Directory     216
0xad818c3b2e40  \$Directory     216
0xad818c3b3160  \$Directory     216
0xad818c3b32f0  \Windows\System32\winevt\Logs\Microsoft-Windows-WinRM%4Operational.evtx 216
0xad818c3b3480  \Windows\Fonts\msyh.ttc 216
0xad818c3b3610  \$Directory     216
0xad818c3b37a0  \$Directory     216
0xad818c3b3ac0  \Windows\Fonts\msyhl.ttc        216
0xad818c3b3c50  \$Directory     216
0xad818c3b3de0  \$Directory     216
0xad818c3b4100  \$Directory     216
0xad818c3b4290  \$Directory     216
0xad818c3b4420  \$Directory     216
0xad818c3b4740  \Windows\System32\en-GB\SearchIndexer.exe.mui   216
0xad818c3b48d0  \$Directory     216
0xad818c3b4a60  \$Directory     216
0xad818c3b4bf0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818c3b4d80  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818c3b50a0  \Windows\Registration\R000000000006.clb 216
0xad818c3b5230  \Windows\System32\mssprxy.dll   216
0xad818c3b53c0  \Windows\ServiceProfiles\LocalService\AppData\Local\FontCache\~FontCache-FontSet-S-1-5-21-840593280-79856485-2990465700-1000.dat        216
0xad818c3b5550  \$Directory     216
0xad818c3b56e0  \$Directory     216
0xad818c3b5a00  \Windows\System32\DataExchange.dll      216
0xad818c3b5b90  \$Directory     216
0xad818c3b5d20  \$Directory     216
0xad818c3b5eb0  \Windows\System32\ExplorerFrame.dll     216
0xad818c3b6360  \Windows\System32\Windows.Internal.Shell.Broker.dll     216
0xad818c3b6680  \Windows\System32\atl.dll       216
0xad818c3b6810  ￯﾿ﾽ￥ﾤﾸ￧ﾑﾸ￯ﾼﾇ￠ﾬﾕ￡ﾣﾓ￬ﾰﾀ￡ﾾﾉ￫ﾅﾁ￤ﾠﾁ￭ﾂﾋ￨ﾵﾈ￢ﾑﾌ￮ﾠﾰ￭ﾆﾴ￯﾿﾿￨ﾵﾌ￢ﾑﾄ￤ﾅﾐ￭ﾚﾋ￨ﾭﾈ￮ﾣﾎ￢ﾟﾐ￯﾿ﾫ￞ﾉￓﾫ￥ﾲﾋ￢ﾀﾤ￬ﾎﾋ￨ﾭﾈ￢ﾒﾌￃﾀ        216
0xad818c3b6b30  \$Directory     216
0xad818c3b6e50  \$Directory     216
0xad818c3b77b0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3b7940  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3b7ad0  \Windows\SystemResources\Chakra.dll.mun 216
0xad818c3b7c60  \Windows\System32\BitsProxy.dll 216
0xad818c3b7df0  \$Directory     216
0xad818c3b8110  \Windows\System32\windows.immersiveshell.serviceprovider.dll    216
0xad818c3b82a0  \Windows\System32\svchost.exe   216
0xad818c3b8430  \Windows\System32\thumbcache.dll        216
0xad818c3b8750  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3b88e0  \Windows\System32\CBDHSvc.dll   216
0xad818c3b8d90  \$Directory     216
0xad818c3b9240  \$Directory     216
0xad818c3b93d0  \$Directory     216
0xad818c3b96f0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818c3b9880          216
0xad818c3b9d30  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3ba500  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818c3ba690  \Windows\System32\pnidui.dll    216
0xad818c3bb310  \Windows\System32\windows.applicationmodel.datatransfer.dll     216
0xad818c3bbc70  \Windows\System32\perfdisk.dll  216
0xad818c3bc440  \CMApi  216
0xad818c3bc760  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3bca80  \Windows\System32\ntshrui.dll   216
0xad818c3bcc10  \Windows\Registration\R000000000006.clb 216
0xad818c3bd0c0  \Windows\System32\twinui.dll    216
0xad818c3be6a0  \Windows\System32\linkinfo.dll  216
0xad818c3be9c0  \Windows\System32\ApplicationFrame.dll  216
0xad818c3bfe10  \Windows\SystemResources\imageres.dll.mun       216
0xad818c3c0160  ￆﾸ￨ﾰﾼ￪ﾶﾁ￯﾿﾿ￆﾸ￨ﾰﾼ￪ﾶﾁ￯﾿﾿    0
0xad818c3c05e0  \$Directory     216
0xad818c3c0a90  \Windows\SysWOW64\winhttp.dll   216
0xad818c3c0db0  \CMApi  216
0xad818c3c18a0  \Windows\System32\adsldp.dll    216
0xad818c3c1a30  \Dev\Query      216
0xad818c3c1d50  ￄﾀ￧ﾚﾰ￥ﾉﾮ￧﾿ﾺￜﾀ￨ﾼﾀ￧ﾀﾀ￧ﾌﾄ￡ﾸﾶ￮ﾰﾀ￤ﾐﾘￇﾉ￪ﾂﾐ￦ﾼﾚￅﾺ￨ﾰﾁ￡ﾀﾁ￑ﾒￄﾢ￦ﾽﾃￃﾺ￡ﾚﾀ￣ﾜﾐￄﾹￂﾴ￮ﾬﾀ￤ﾄﾘ￧﾿ﾊ￦ﾀﾁ￧ﾮﾹ￥ﾀﾁ￣ﾚﾈￅ﾿￮ﾚﾃ￤ﾈﾘ￯ﾨﾝ￧﾿ﾋ￪ﾀﾁ￢ﾒﾶ   216
0xad818c3c2520  \Windows\System32\HolographicExtensions.dll     216
0xad818c3c37e0  \Windows\System32\wbem\WmiPerfInst.dll  216
0xad818c3c3970  \Windows\System32\en-US\combase.dll.mui 216
0xad818c3c3b00          216
0xad818c3c4910  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818c3c4c30  \CMNotify       216
0xad818c3c50e0  \Windows\System32\AboveLockAppHost.dll  216
0xad818c3c5270  \$Directory     216
0xad818c3c5400  \Windows\System32\en-GB\twinui.pcshell.dll.mui  216
0xad818c3c5590  \Windows\System32\EhStorShell.dll       216
0xad818c3c5bd0  \Windows\System32\NPSM.dll      216
0xad818c3c63a0  \$Directory     216
0xad818c3c6530  \Users\Tammam\AppData\Local\Microsoft\OneDrive\21.220.1024.0005\amd64\FileSyncShell64.dll       216
0xad818c3c6850  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818c3c69e0  \Windows\System32\winevt\Logs\State.evtx        216
0xad818c3c6d00  \Windows\System32\Windows.Shell.BlueLightReduction.dll  216
0xad818c3c7340  \CMNotify       216
0xad818c3c7660  \Windows\SystemResources\ShellComponents\ShellComponents.pri    216
0xad818c3c7ca0  \Windows\System32\TaskFlowDataEngine.dll        216
0xad818c3c8600  \Windows\System32\ShellCommonCommonProxyStub.dll        216
0xad818c3c8790  \Windows\rescache\_merged\2352893755\3249553740.pri     216
0xad818c3c8920  \Windows\System32\Windows.Internal.Signals.dll  216
0xad818c3c8dd0  \Windows\System32\provthrd.dll  216
0xad818c3c9410  \CMApi  216
0xad818c3c9730  \Windows\System32\Windows.Internal.UI.Shell.WindowTabManager.dll        216
0xad818c3c98c0  \Windows\System32\winevt\Logs\Parameters.evtx   216
0xad818c3ca3b0  \Windows\System32\windowsudk.shellcommon.dll    216
0xad818c3cb4e0  \Windows\System32\DictationManager.dll  216
0xad818c3cb670  \Windows\System32\Windows.FileExplorer.Common.dll       216
0xad818c3cc930  \Windows\System32\Windows.UI.Core.TextInput.dll 216
0xad818c3ccde0  ￦ﾏﾻ￠ﾠﾍ￠ﾻ﾿￫ﾔﾯ0K￬ﾡﾖ￤ﾨﾎ￡ﾔﾘ￯ﾡﾄ￥ﾔﾏ￥ﾑﾅ￯ﾾﾀ￪ﾀﾎ￠ﾲﾘ  ￧ﾾﾀ￯ﾼﾖ￥ﾐﾣ￠ﾭﾨ￨ﾡﾭ￥ﾰﾑ￧ﾬﾀ￡ﾋﾸ8￮ﾡﾆ￣ﾌﾗ￡ﾌﾈ￦ﾡﾃ￢ﾴﾀ8￣ﾠﾵ￣ﾤﾀ￠ﾰﾸ￥ﾑﾛ￥ﾅﾕ￦ﾠﾴ￣ﾀﾕ    216
0xad818c3cd420  \Windows\System32\srpapi.dll    216
0xad818c3ce6e0  \$Directory     216
0xad818c3ce870  \Windows\System32\PCShellCommonProxyStub.dll    216
0xad818c3ceb90  \Windows\System32\cflapi.dll    216
0xad818c3ced20  \Windows\System32\en-GB\dsreg.dll.mui   216
0xad818c3ceeb0  \$Directory     216
0xad818c3cf680  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818c3cf9a0  \Windows\System32\LicenseManagerApi.dll 216
0xad818c3d01a0  ￇﾸ￨ﾰﾽ￪ﾶﾁ￯﾿﾿ￇﾸ￨ﾰﾽ￪ﾶﾁ￯﾿﾿    0
0xad818c3d0300  \$Directory     216
0xad818c3d07b0  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\msvcp140_app.dll  216
0xad818c3d0940  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\vccorlib140_app.dll       216
0xad818c3d0c60          216
0xad818c3d1430  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\vcruntime140_1_app.dll    216
0xad818c3d1750  \Windows\System32\winevt\Logs\Microsoft-Windows-Store%4Operational.evtx 216
0xad818c3d18e0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.StartMenuExperienceHost_10.0.19041.1023_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat       216
0xad818c3d2560  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\InputApp.dll      216
0xad818c3d2a10  \Windows\SystemApps\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy     216
0xad818c3d2ec0  \$Directory     216
0xad818c3d31e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\Settings\settings.dat      216
0xad818c3d3500  \$Directory     216
0xad818c3d3b40  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\Settings\settings.dat.LOG2 216
0xad818c3d3cd0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.StartMenuExperienceHost_10.0.19041.1023_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat.LOG1  216
0xad818c3d3e60  ￨ﾀ﾿￠ﾻﾹ￨ﾔﾏ￦ﾹﾋ-￠ﾮﾋ￤ﾶﾉ￨ﾭﾀ￑ﾋ￤ﾶﾉ￯ﾙﾄ￤ﾁﾅ￠ﾼﾁ￨ﾖﾅ  216
0xad818c3d4180  \Windows\System32\Windows.Cortana.ProxyStub.dll 216
0xad818c3d4310  \Windows\System32\biwinrt.dll   216
0xad818c3d44a0  ￯ﾼﾀ￨ﾚﾉ￑ﾠ    216
0xad818c3d47c0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.StartMenuExperienceHost_10.0.19041.1023_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat.LOG2  216
0xad818c3d4ae0  ￤ﾠﾀ￬ﾂﾅ￨ﾐﾏ￦ﾠﾐ-￨ﾭﾌ￤ﾣﾇ￭ﾎﾋ￨ﾭﾈ￮ﾣﾎ￣ﾜﾘ    ￯﾿ﾽ￬ﾂﾅ￨ﾠﾏ￦ﾠﾇ-￬ﾀﾳ￨ﾭﾈ￢ﾑﾜ￤ﾠﾰ￧ﾒﾋ￣ﾠﾤ￨ﾍﾈ￢ﾃﾄ￬ﾍﾟ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￨ﾥﾈ￢ﾑﾜ￥ﾜﾈ￨ﾍﾈ￨ﾭﾈ￤ﾣﾙ￬ﾦﾅ￦ﾹﾴ￨ﾭﾈ￤ﾠﾁ￨ﾂﾋ￉ﾐ  216
0xad818c3d4c70  \Windows\System32       216
0xad818c3d4e00  \Windows\Registration\R000000000006.clb 216
0xad818c3d5120  \$Directory     216
0xad818c3d5440  \Windows\Registration\R000000000006.clb 216
0xad818c3d58f0  ￭ﾁﾕ￡ﾧﾨ￠ﾺﾉ￤ﾠﾀ￤ﾶﾍ￮ﾣﾠ￯ﾅﾐ￨ﾭﾈ￤ﾣﾇ￤ﾶﾋ￤ﾣﾰ￬ﾰﾳ￭ﾇﾨ￢ﾩﾦ￤ﾠﾀ￩ﾲﾋ￨ﾀﾤ   216
0xad818c3d5c10  \Windows\rescache\_merged\24768367\2481420422.pri       216
0xad818c3d6250  ￨ﾵﾐ￮ﾁﾅ￨ﾵﾐ￠ﾡﾅ￯ﾽﾐ￠ﾡﾵ       216
0xad818c3d6570  \ProgramData\Microsoft\Search\Data\Applications\Windows\Projects\SystemIndex\PropMap\CiPT0000.000       216
0xad818c3d6bb0  \Windows\System32\wcmapi.dll    216
0xad818c3d6ed0  \$Directory     216
0xad818c3d71f0  \$Directory     216
0xad818c3d7830  \$Directory     216
0xad818c3d7e70  \Windows\System32\WinMetadata\Windows.UI.winmd  216
0xad818c3d8190  \Windows\System32\Windows.Services.TargetedContent.dll  216
0xad818c3d84b0  ￨ﾀﾀ      216
0xad818c3d8640  \ProgramData\Microsoft\Search\Data\Applications\Windows\Windows.jfm     216
0xad818c3d87d0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818c3d8c80  \ProgramData\Microsoft\Search\Data\Applications\Windows\Windows.jfm     216
0xad818c3d9900  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_3 216
0xad818c3da0d0  \Sessions\1\AppContainerNamedObjects\S-1-15-2-536077884-713174666-1066051701-3219990555-339840825-1966734348-1611281757 216
0xad818c3da3f0  \$Directory     216
0xad818c3da8a0  \$Directory     216
0xad818c3daa30  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\SearchApp.exe        216
0xad818c3daee0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_3 216
0xad818c3db520  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Site Characteristics Database\000003.ldb   216
0xad818c3db9d0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.Search_1.14.7.19041_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat   216
0xad818c3dbb60  \Dev\Query      216
0xad818c3dbcf0  \Dev\Query      216
0xad818c3dbe80  \Dev\Query      216
0xad818c3dc1a0  \Windows\System32\Windows.UI.Shell.dll  216
0xad818c3dc330  \Windows\System32\ActionCenter.dll      216
0xad818c3dcb00  \$Directory     216
0xad818c3dd2d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\LOG        216
0xad818c3dd5f0  \$Directory     216
0xad818c3dd780  \$Directory     216
0xad818c3ddaa0  \$Directory     216
0xad818c3de400  \Windows\Registration\R000000000006.clb 216
0xad818c3de590  \Windows\System32\SecurityHealthProxyStub.dll   216
0xad818c3df6c0  \Windows\Globalization\ELS\SpellDictionaries\MsSp7en-GB.lex     216
0xad818c3df850  \$Directory     216
0xad818c3df9e0  \$Directory     216
0xad818c3e01e0  ￈ﾸ￨ﾰﾾ￪ﾶﾁ￯﾿﾿￈ﾸ￨ﾰﾾ￪ﾶﾁ￯﾿﾿    0
0xad818d002370  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818d002500  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818d002690  \Windows\System32\winmmbase.dll 216
0xad818d0029b0  \ProgramData\Microsoft\Search\Data\Applications\Windows\Windows.edb     216
0xad818d002b40  \ProgramData\Microsoft\Search\Data\Applications\Windows\Windows.jfm     216
0xad818d002e60  \Program Files\AccessData\FTK Imager\FTK Imager.exe     216
0xad818d003180  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\Settings\settings.dat       216
0xad818d003310  \srvsvc 216
0xad818d0034a0  ￨ﾃﾒￎ﾿￥ﾜﾫ￢ﾺﾮ￤ﾴﾅ￠ﾷ﾿￫ﾼﾑ￠ﾸﾃￄﾹￎ﾿￤ﾃﾒￎ﾿￫ﾽﾅ￯ﾼﾃ￡ﾐﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￬ﾈﾃ￥ﾀﾀ￫ﾽﾹ￯ﾼﾃ￡ﾜﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￬ﾈﾃ￤﾿ﾀￎ﾿￫ﾾﾫ￯ﾼﾃ￡ﾨﾎￎ﾿￣ﾤﾎ￭ﾔﾁ￪ﾗﾕ￫ﾾﾫ￭ﾈﾃ￫ﾾﾀ￯﾿ﾽￎ﾿￠ﾻ﾿￫ﾼﾝ￠ﾸﾃￄﾹￎ﾿￤ﾃﾒￎ﾿￤ﾸﾊ￡ﾊ﾿￠ﾷ﾿￫ﾼﾠ￠ﾸﾃￄﾹￎ﾿ￃﾒￎ﾿￫ﾼﾸ￯ﾼﾃ￢ﾌﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￭ﾈﾃ￫﾿ﾀ￦ﾜﾰￎ﾿￠ﾻ﾿￫ﾼﾦ￠ﾸﾃ￬ﾫﾤ￭ﾗﾕￄﾹￎ﾿￨ﾃﾒￎ﾿￫ﾾﾖ￯ﾼﾃ￢ﾤﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￭ﾈﾃ￫ﾽﾀ￭ﾀﾃￎ﾿￠ﾻ﾿￫ﾼﾬ￠ﾸﾃￄﾹￎ﾿ￃﾂ￣ﾽﾒ￯ﾸﾚￎ﾿￠ﾻ﾿￫ﾼﾯ￠ﾸﾃￄﾹￎ﾿  216
0xad818d0037c0  ￨ﾏﾨ￣ﾃﾫ￨ﾭﾷￇﾙ￨ﾏﾨ￣ﾃﾫ￨ﾭﾷￇﾙ￨ﾏﾨ￣ﾃﾫ￨ﾭﾷￇﾙ￨ﾏﾨ￣ﾃﾫ￨ﾭﾷￇﾙ    216
0xad818d003950  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\BingConfigurationClient.dll  216
0xad818d003ae0  ￭ﾈﾃ￫ﾼﾀ￦ﾈﾃￎ﾿￠ﾻ﾿￫ﾼﾣ￠ﾸﾃￄﾹￎ﾿￬ﾃﾂ￯ﾽﾗ￨ﾨﾎￎ﾿￠ﾻ﾿￫ﾼﾦ￠ﾸﾃￄﾹￎ﾿￨ﾃﾒￎ﾿￫ﾾﾫ￯ﾼﾃ￢ﾤﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￭ﾈﾃ￫ﾽﾀ￭ﾀﾃ￥ﾲﾮ￫ﾪﾺￎ﾿￠ﾻ﾿￫ﾼﾬ￠ﾸﾃￄﾹￎ﾿￥ﾯﾃ￫﾿ﾳ￯ﾼﾃ￢ﾼﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￭ﾈﾃ￫ﾼﾀ￡ﾸﾃ￣ﾾﾨ￯ﾼﾚ￣ﾈﾍￎ﾿￣ﾤﾎ￫ﾼﾁ￬ﾈﾃ￥ﾫﾀ￝﾿￫ﾼ﾿￯ﾼﾃ￣ﾔﾎￎ﾿￣ﾤﾎ￫ﾼﾁ￭ﾈﾃ￤ﾮﾀ￪ﾺﾮ￫ﾾﾮ￦ﾀﾃￎ﾿￠ﾻ﾿￫ﾼﾸ￠ﾸﾃ    216
0xad818d003c70  \Windows\rescache\_merged\3838556397\3509109197.pri     216
0xad818d003e00  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818d004120  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.Search_1.14.7.19041_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat.LOG1      216
0xad818d0042b0  \Windows\System32\Speech_OneCore\common\sapi_onecore.dll        216
0xad818d0045d0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.Search_1.14.7.19041_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat.LOG2      216
0xad818d004760  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.Search_1.14.7.19041_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat   216
0xad818d004a80  \Windows\System32\Windows.UI.Input.Inking.dll   216
0xad818d004da0  \Windows\System32\ConstraintIndex.Search.dll    216
0xad818d0050c0  \Windows\System32\Windows.Web.Http.dll  216
0xad818d005570  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818d005700  \$Directory     216
0xad818d005890  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\pris\resources.en-GB.pri     216
0xad818d005a20  \Windows\System32\Windows.Cortana.OneCore.dll   216
0xad818d005d40  \$Directory     216
0xad818d005ed0  \Windows\System32\Windows.ApplicationModel.Background.SystemEventsBroker.dll    216
0xad818d0061f0  \$Directory     216
0xad818d006380  \Windows\System32\winevt\Logs\Microsoft-Windows-Program-Compatibility-Assistant%4CompatAfterUpgrade.evtx        216
0xad818d006510  \Windows\System32\RuntimeBroker.exe     216
0xad818d0066a0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818d006830  \ProgramData\Microsoft\Search\Data\Applications\Windows\GatherLogs\SystemIndex\SystemIndex.2.gthr       216
0xad818d0069c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818d006e70  \$Directory     216
0xad818d007190  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_MicrosoftStickyNotes_8wekyb3d8bbwe!App        216
0xad818d007640  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\CacheStorage\CacheStorage.jfm       216
0xad818d0077d0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_MicrosoftStickyNotes_8wekyb3d8bbwe!App        216
0xad818d007960  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818d007af0  \ProgramData\Microsoft\Search\Data\Applications\Windows\Projects\SystemIndex\SecStore\CiST0000.000      216
0xad818d007c80  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_MicrosoftOfficeHub_8wekyb3d8bbwe!Microsoft_MicrosoftOfficeHub 216
0xad818d007e10  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818d008130  \Windows\System32\msftedit.dll  216
0xad818d0085e0  \Windows\System32\acppage.dll   216
0xad818d008770  \CMNotify       216
0xad818d008900  \Windows\System32\en-GB\windows.ui.xaml.dll.mui 216
0xad818d008a90  \Windows\SystemResources\Windows.UI.ShellCommon\StartUI\Assets\Fonts\BitMDL2.ttf        216
0xad818d008db0  \SearchTextHarvester    216
0xad818d0090d0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d009580  \Windows\System32\EdgeManager.dll       216
0xad818d009710  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818d0098a0  \Users\Tammam\AppData\Roaming\Microsoft\Credentials     216
0xad818d009a30  \$Directory     216
0xad818d009d50  \Users\Tammam\AppData\Local\Microsoft\Credentials       216
0xad818d009ee0  \CMNotify       216
0xad818d00a390  \Windows\SystemResources\tquery.dll.mun 216
0xad818d00a520  \Windows\System32\en-US\vsstrace.dll.mui        216
0xad818d00a6b0  \CMApi  216
0xad818d00ab60  \CMNotify       216
0xad818d00acf0  \Windows\Fonts\segmdl2.ttf      216
0xad818d00ae80  \Windows\Fonts\segoeuib.ttf     216
0xad818d00b1a0  \CMApi  216
0xad818d00b330  \CMNotify       216
0xad818d00b650  \Windows\System32\edgehtml.dll  216
0xad818d00b970  \CMNotify       216
0xad818d00bb00  \Windows\System32\en-US\Windows.Globalization.dll.mui   216
0xad818d00be20  \Windows\SysWOW64\d3d11.dll     216
0xad818d00cc30  \Windows\System32\Windows.Storage.Search.dll    216
0xad818d00cdc0  \Windows\System32\RTMediaFrame.dll      216
0xad818d00d0e0  \Windows\System32\en-GB\acppage.dll.mui 216
0xad818d00d270  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d00d590  \Program Files\Common Files\microsoft shared\ink\IpsPlugin.dll  216
0xad818d00d720  \ProgramData\Microsoft\Search\Data\Applications\Windows\Projects\SystemIndex\PropMap\CiPT0000.000       216
0xad818d00da40  \Windows\System32\ELSCore.dll   216
0xad818d00e3a0  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818d00e530          216
0xad818d00f980  \$Directory     216
0xad818d00fe30  \$Directory     216
0xad818d010ab0  \$Directory     216
0xad818d011280  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818d0115a0  \Windows\System32\en-GB\stobject.dll.mui        216
0xad818d011a50  \Dev\Query      216
0xad818d011be0  \Program Files\WindowsApps\Microsoft.XboxGameOverlay_1.46.11001.0_x64__8wekyb3d8bbwe    216
0xad818d012090  \$Directory     216
0xad818d012220  \Windows\System32\Chakra.dll    216
0xad818d0126d0  \$Directory     216
0xad818d012860  \$Directory     216
0xad818d0129f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Extension State\LOG        216
0xad818d013350  \Windows\System32\ngcpopkeysrv.dll      216
0xad818d0134e0  \Windows\System32\RTWorkQ.dll   216
0xad818d013670  \$Directory     216
0xad818d013990  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818d013b20  \$Directory     216
0xad818d013e40  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\SkypeApp.exe        216
0xad818d014160  \Windows\System32\Syncreg.dll   216
0xad818d014610  \$Directory     216
0xad818d0147a0  \Windows\SysWOW64\webservices.dll       216
0xad818d014ac0  \CMApi  216
0xad818d014c50  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d015420  \Windows\System32\icuin.dll     216
0xad818d0158d0  \Windows\SysWOW64\xmllite.dll   216
0xad818d015a60  \Windows\System32\en-GB\InputSwitch.dll.mui     216
0xad818d015bf0  \$Directory     216
0xad818d0163c0  ￪ﾼﾴ￨ﾡﾄ￠ﾡﾯ￤ﾞﾋ￨ﾌﾔￋﾸ￠ﾡﾴ￬ﾂﾃ￤ﾇﾻ￬ﾔﾻ￠ﾵﾷ￨ﾍﾈ￠ﾡﾣ￨ﾌﾀ￡ﾑﾣ￨ﾌﾀ￤ﾠﾀ￥ﾲﾋ￥ﾠﾤ￨ﾭﾈ￢ﾑﾬ￤ﾡﾠ￬ﾒﾃ￤ﾄﾠ￤ﾅﾟ     216
0xad818d016870  \Windows\System32\winevt\Logs\Microsoft-Windows-Privacy-Auditing%4Operational.evtx      216
0xad818d016eb0  \Windows\SystemResources\stobject.dll.mun       216
0xad818d0171d0  \Program Files\WindowsApps\Microsoft.XboxGameOverlay_1.46.11001.0_x64__8wekyb3d8bbwe    216
0xad818d017360  \Windows\System32\stobject.dll  216
0xad818d017e50  \Program Files\WindowsApps\Microsoft.XboxGameOverlay_1.46.11001.0_x64__8wekyb3d8bbwe    216
0xad818d018300  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d018620  \Windows\System32\batmeter.dll  216
0xad818d018c60  \$Directory     216
0xad818d0192a0  \CMNotify       216
0xad818d019430  \Users\Tammam\AppData\Local\Packages\Microsoft.XboxGamingOverlay_8wekyb3d8bbwe\LocalCache       216
0xad818d0195c0  \Windows\System32\icu.dll       216
0xad818d0198e0  \Windows\System32\msisip.dll    216
0xad818d019a70  \$Directory     216
0xad818d019d90  \Windows\System32\DXP.dll       216
0xad818d01a3d0  \CMNotify       216
0xad818d01a880  \Windows\bcastdvr       216
0xad818d01ad30  ￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿￯﾿﾿ￃ﾿  216
0xad818d01aec0  \$Directory     216
0xad818d01b370  \Windows\System32\WPDShServiceObj.dll   216
0xad818d01b500  \Windows\System32\PortableDeviceTypes.dll       216
0xad818d01b820  \Windows\System32\winevt\Logs\Microsoft-Windows-BackgroundTaskInfrastructure%4Operational.evtx  216
0xad818d01b9b0  \CMNotify       216
0xad818d01be60  \CMNotify       216
0xad818d01c310  \CMNotify       216
0xad818d01c4a0  \Windows\System32\en-GB\ieframe.dll.mui 216
0xad818d01c630  \Windows\System32\en-GB\sndvolsso.dll.mui       216
0xad818d01c950  \Windows\System32\ieframe.dll   216
0xad818d01ce00  \Windows\System32\cscobj.dll    216
0xad818d01d120  ￂﾰ       216
0xad818d01d2b0  \$Directory     216
0xad818d01d5d0  \Windows\System32\srchadmin.dll 216
0xad818d01d8f0  \Windows\ShellComponents\WindowsInternal.ComposableShell.Experiences.Switcher.dll       216
0xad818d01da80  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d01dc10  \Windows\System32\XamlTileRender.dll    216
0xad818d01e0c0  \CMNotify       216
0xad818d01e250  \Windows\Fonts\seguisb.ttf      216
0xad818d01e570  \Windows\System32\en-GB\bthprops.cpl.mui        216
0xad818d01ea20  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d01eed0  \Windows\System32\SyncCenter.dll        216
0xad818d01f380  \Windows\System32\en-GB\pnidui.dll.mui  216
0xad818d01f9c0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818d01fb50  \$Directory     216
0xad818d020640  \Windows\System32\bthprops.cpl  216
0xad818d020af0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d020c80  \Windows\System32\mlang.dll     216
0xad818d021130  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d0212c0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818d021c20  \Program Files\WindowsApps\Microsoft.VCLibs.140.00_14.0.27323.0_x64__8wekyb3d8bbwe\vccorlib140_app.dll  216
0xad818d022260  \$Directory     216
0xad818d022710  \Windows\System32\imapi2.dll    216
0xad818d0228a0  \Windows\System32\en-US\imapi2.dll.mui  216
0xad818d022a30  \Windows\System32\en-US\kernel32.dll.mui        216
0xad818d022ee0  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818d023b60  \CMNotify       216
0xad818d0241a0  \$Directory     216
0xad818d024970  \Program Files\WindowsApps\Microsoft.NET.Native.Framework.2.2_2.2.27405.0_x64__8wekyb3d8bbwe\SharedLibrary.dll  216
0xad818d024b00  \Windows\ShellComponents\TaskFlowUI.dll 216
0xad818d0252d0  \Program Files\WindowsApps\Microsoft.NET.Native.Runtime.2.2_2.2.27328.0_x64__8wekyb3d8bbwe\mrt100_app.dll       216
0xad818d026590  \$Directory     216
0xad818d026a40  \Windows\System32\Windows.Internal.SecurityMitigationsBroker.dll        216
0xad818d026bd0  \$Directory     216
0xad818d0273a0  \Windows\ShellExperiences\TileControl.dll       216
0xad818d0276c0  \Windows\System32\smartscreenps.dll     216
0xad818d027d00  \Windows\System32\SecurityHealthService.exe     216
0xad818d029ab0  \Windows\System32\en-GB\securityhealthsso.dll.mui       216
0xad818d02a5a0  \Windows\System32\WinMetadata\Windows.Foundation.winmd  216
0xad818d02b220  \$ConvertToNonresident  216
0xad818d02b9f0  ￦﾿ﾨ      216
0xad818d02c350  \$Directory     216
0xad818d02c990  \CMApi  216
0xad818d02ce40  \Windows\System32\winevt\Logs\Microsoft-Windows-PrintBRM%4Admin.evtx    216
0xad818d02d930  \$Directory     216
0xad818d02dc50  \Windows\System32       216
0xad818d02dde0  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818d02e8d0  \Program Files (x86)\Microsoft\Edge\Application 216
0xad818d02fa00  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818d02fb90  \Windows\SysWOW64\dwmapi.dll    216
0xad818d030810  \$Directory     216
0xad818d030b30  \$ConvertToNonresident  216
0xad818d031490  \$ConvertToNonresident  216
0xad818d0317b0  \$ConvertToNonresident  216
0xad818d031c60  \ProgramData\Microsoft\Windows\Start Menu       216
0xad818d032430  \$ConvertToNonresident  216
0xad818d0325c0  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818d032750  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Start Menu      216
0xad818d033a10  \Windows\SysWOW64\dxgi.dll      216
0xad818d033ba0  \$ConvertToNonresident  216
0xad818d034370  \Windows\System32\winevt\Logs\Microsoft-Windows-PersistentMemory-Nvdimm%4Operational.evtx       216
0xad818d034b40  \Windows\System32\winevt\Logs\Microsoft-Windows-PerceptionSensorDataService%4Operational.evtx   216
0xad818d035180  \$ConvertToNonresident  216
0xad818d036760  \Windows\System32\winevt\Logs\Microsoft-Windows-EventCollector%4Operational.evtx        216
0xad818d0370c0  \$ConvertToNonresident  216
0xad818d037d40  \Windows\System32\en-US\msxml6r.dll.mui 216
0xad818d0381f0  \$ConvertToNonresident  216
0xad818d038e70  \Windows\System32\Wpc.dll       216
0xad818d039190          216
0xad818d0397d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_1 216
0xad818d039af0  \Windows\System32\winevt\Logs\Microsoft-Windows-ParentalControls%4Operational.evtx      216
0xad818d039c80  \$ConvertToNonresident  216
0xad818d03a2c0  \$ConvertToNonresident  216
0xad818d03a770  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_1 216
0xad818d03b260  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_2 216
0xad818d03b3f0  \$Directory     216
0xad818d03b580  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_2 216
0xad818d03b710  \$Directory     216
0xad818d03ba30  \$Directory     216
0xad818d03bbc0  \LOCAL\mojo.5328.5452.14725243141241448703      216
0xad818d03bee0  \$ConvertToNonresident  216
0xad818d03c9d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\data_0 216
0xad818d03ce80  \LOCAL\mojo.5328.5452.14725243141241448703      216
0xad818d03dc90  \LOCAL\mojo.5328.968.12477453409991822014       216
0xad818d03e2d0  ￤ﾱﾆ￬ﾪﾋ￨ﾕﾈ￧ﾓﾒ￦ﾘﾐ￣ﾥﾄ￧ﾐﾑ￤ﾠﾊ￬ﾆﾃ￤ﾤﾂ￮ﾦﾃ￧ﾔﾁ￤ﾧﾰ￬ﾆﾋ￯ﾝﾈ￡ﾯﾘ￯ﾟﾀ￢ﾗﾐW￨ﾀﾇ￨ﾕﾍ￧ﾓﾀ￤ﾴﾋ￬ﾦﾅ￢ﾭﾉ￤ﾧﾑ￬ﾂﾅ￨ﾠﾏ￦ﾣﾨ￬ﾳﾃ￨ﾥﾍ￮ﾬﾐ￫ﾣﾱW￨ﾀﾇ   216
0xad818d03edc0  ￨ﾗﾸ￧ﾣﾀ￤ﾠﾙ￦ﾒﾃ￦ﾀﾤ￤ﾠﾀ￩ﾎﾍￂﾰ 216
0xad818d03f0e0  \LOCAL\mojo.5328.5452.11448824163752079713      216
0xad818d03f400  \Windows\System32\mfperfhelper.dll      216
0xad818d03fa40  \Windows\System32\winevt\Logs\Microsoft-Windows-PowerShell%4Admin.evtx  216
0xad818d03fbd0  \LOCAL\mojo.5328.968.12477453409991822014       216
0xad818d040210  \$Directory     216
0xad818d040530          216
0xad818d0409e0  \$ConvertToNonresident  216
0xad818d041340  \$ConvertToNonresident  216
0xad818d0414d0  \Windows\System32\en-GB\ieframe.dll.mui 216
0xad818d041980  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818d435370  \Program Files\VMware\VMware Tools\plugins\vmusr\dndcp.dll      216
0xad818d435500  \Program Files\VMware\VMware Tools\glibmm-2.4.dll       216
0xad818d435690  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Themes\CachedFiles\CachedImage_1668_920_POS4.jpg        216
0xad818d435b40  ￈ﾼ￧ﾰﾀ￧ﾉﾣ￦ﾹﾯ￦ﾼﾀ￫ﾨﾁ￮ﾥﾝ￤ﾈﾇ￯ﾻﾶ￯﾿ﾽ￡ﾜﾅ￡ﾘﾘ￥ﾑﾎ￫ﾳﾐ￡ﾀﾉ￘ﾼￇﾸ￢ﾗﾰ￯ﾼﾣￅﾉ￢ﾧﾸ￡ﾡﾀ￯ﾹﾈ￫ﾰﾛ￣﾿ﾽ￦ﾹﾼ￧ﾑﾰ￧ﾁﾥ￦ﾑﾡ￠ﾧ﾿￤ﾆﾞ￯ﾢﾼ￬ﾠﾅ￢ﾯﾸￇﾽￎﾽ￠ﾠﾽ￧ﾰﾀ￦ﾥﾤ￯ﾡﾳ￦ﾱﾍ￦ﾅﾥ￢ﾵﾮ￯ﾽﾵ￯﾿ﾽ￬ﾨﾅ￯ﾼﾗ￢ﾀﾑ￠ﾾﾽ￯ﾾﾐ￦ﾔﾅm￧ﾉﾡ￦ﾯ﾿ￓﾼ￮ﾂﾰUￗﾘ￡ﾡﾯ￦ﾕﾞ￦ﾨﾙ￯ﾠﾹ￯ﾰﾱ￣ﾴﾟ￯ﾤﾔ￦ﾴﾇ￧ﾝﾥ￦ﾅﾲￗ﾿ 216
0xad818d435cd0  \Program Files\VMware\VMware Tools\plugins\vmusr\unity.dll      216
0xad818d435e60  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_5.82.19041.1110_none_792d1c772443f647\comctl32.dll     216
0xad818d436310  \Windows\System32\winevt\Logs\Microsoft-Windows-Fault-Tolerant-Heap%4Operational.evtx   216
0xad818d436630  \CMApi  216
0xad818d436950  \Program Files\VMware\VMware Tools\plugins\vmusr\desktopEvents.dll      216
0xad818d436c70  \Users\Tammam\AppData\Local\Temp\c3912af058\oneetx.exe  216
0xad818d436e00  \Windows\System32\en-GB\edgehtml.dll.mui        216
0xad818d437120  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818d4372b0  \Windows\System32\SettingSyncCore.dll   216
0xad818d4375d0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_5.82.19041.1110_none_792d1c772443f647  216
0xad818d437760  \Windows\Fonts\StaticCache.dat  216
0xad818d4378f0  \Program Files\VMware\VMware Tools\plugins\vmusr\vmtray.dll     216
0xad818d437a80  \Users\desktop.ini      216
0xad818d437da0  \Program Files\VMware\VMware Tools\sigc-2.0.dll 216
0xad818d4380c0  \Windows\System32\mfc140u.dll   216
0xad818d438250  \Windows\System32\mfc140enu.dll 216
0xad818d438570  \$ConvertToNonresident  216
0xad818d438bb0  \$ConvertToNonresident  216
0xad818d4391f0  \Windows\System32\spp.dll       216
0xad818d439510  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Recent  216
0xad818d4396a0  \Windows\System32\APHostService.dll     216
0xad818d439b50  \Users\Public\Desktop\desktop.ini       216
0xad818d439ce0  \Windows\WinSxS\amd64_microsoft.windows.gdiplus_6595b64144ccf1df_1.1.19041.2006_none_919e9136cc8d4791\GdiPlus.dll       216
0xad818d43a190  \$Directory     216
0xad818d43a320  \Windows\System32\MTFFuzzyDS.dll        216
0xad818d43aaf0  \Windows\System32\vaultsvc.dll  216
0xad818d43ae10  \Users\Public\desktop.ini       216
0xad818d43b2c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\CacheStorage\CacheStorage.edb       216
0xad818d43bc20  \Sessions\1\AppContainerNamedObjects\S-1-15-2-283421221-3183566570-1718213290-751554359-3541592344-2312209569-3374928651        216
0xad818d43bdb0  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\TextInputHost.exe 216
0xad818d43c3f0  \Windows\System32\config\systemprofile\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db-wal 216
0xad818d43cee0  1.1.mum 216
0xad818d43d200  \Windows\System32\config\systemprofile\AppData\Local\Microsoft\Windows\Notifications\wpndatabase.db     216
0xad818d43eb00  \$Directory     216
0xad818d43ec90  \$Directory     216
0xad818d43f780  \Windows\SysWOW64\uxtheme.dll   216
0xad818d440270  \$Directory     216
0xad818d440590  \$Directory     216
0xad818d440ef0  \$Directory     216
0xad818d441210  \$Directory     216
0xad818d441530  \$Directory     216
0xad818d4419e0  \Windows\System32\svchost.exe   216
0xad818d441d00  \$Directory     216
0xad818d442ca0  \$ConvertToNonresident  216
0xad818d443150  \$Directory     216
0xad818d4445a0  \$ConvertToNonresident  216
0xad818d445ea0  \Windows\System32\OneSettingsClient.dll 216
0xad818d446670  \$Directory     216
0xad818d446800  \$Directory     216
0xad818d446990  \$Directory     216
0xad818d447c50  \Windows\System32\amsiproxy.dll 216
0xad818d447de0  \$Directory     216
0xad818d448100  \$Directory     216
0xad818d4488d0  \$Directory     216
0xad818d448a60  \Windows\System32\msxml3r.dll   216
0xad818d448d80  \$Directory     216
0xad818d4490a0  \Windows\SysWOW64\cryptbase.dll 216
0xad818d449230  \$Directory     216
0xad818d449550  \$Directory     216
0xad818d449d20  \$Directory     216
0xad818d44a1d0  \$Directory     216
0xad818d44a680  \$Directory     216
0xad818d44a810  \$Directory     216
0xad818d44a9a0  \$Directory     216
0xad818d44ae50  \$Directory     216
0xad818d44b170  \crashpad_5328_WAKXWOLRPAXLLATL 216
0xad818d44b620  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818d44b7b0  \$Directory     216
0xad818d44bad0  \Windows\System32\WinMetadata\Windows.Security.winmd    216
0xad818d44c2a0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818d44c8e0  \Windows\System32\WorkFoldersShell.dll  216
0xad818d44ca70  \Windows\SysWOW64\IPHLPAPI.DLL  216
0xad818d44d6f0  \Windows\System32\msxml3.dll    216
0xad818d44dba0  \$Directory     216
0xad818d44dec0  \crashpad_5328_WAKXWOLRPAXLLATL 216
0xad818d44e690  \Windows\System32\Windows.Cortana.Desktop.dll   216
0xad818d44eb40  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge.dll        216
0xad818d44ee60  \Windows\System32\SystemSettings.DataModel.dll  216
0xad818d44fe00  \Windows\System32\WinMetadata\Windows.Storage.winmd     216
0xad818d4508f0  \$Directory     216
0xad818d450da0  \Windows\System32\WinMetadata\Windows.System.winmd      216
0xad818d4510c0  \$Directory     216
0xad818d452510  \Windows\System32\winevt\Logs\Microsoft-Windows-DateTimeControlPanel%4Operational.evtx  216
0xad818d452e70  \$ConvertToNonresident  216
0xad818d454a90  \Windows\System32\UserDataPlatformHelperUtil.dll        216
0xad818d455260  \Windows\SysWOW64\ntasn1.dll    216
0xad818d4553f0  \Windows\SysWOW64\ncrypt.dll    216
0xad818d455bc0  \Windows\System32\syncutil.dll  216
0xad818d455ee0  \Windows\SystemResources\shell32.dll.mun        216
0xad818d456200  \Windows\System32\elslad.dll    216
0xad818d456390  \$ConvertToNonresident  216
0xad818d456840  \Windows\SysWOW64\dnsapi.dll    216
0xad818d456cf0  \Windows\System32\networkhelper.dll     216
0xad818d4571a0  \Windows\System32\MCCSPal.dll   216
0xad818d457650  \Windows\SysWOW64\propsys.dll   216
0xad818d4577e0  \LOCAL\mojo.5328.968.1994464298918277830        216
0xad818d458140  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818d4582d0  \Windows\System32\WinMetadata\Windows.Web.winmd 216
0xad818d458780  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\resources.pak     216
0xad818d458910  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\ffmpeg.dll        216
0xad818d458aa0  \CMApi  216
0xad818d458c30  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818d459a40  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\ShaderCache\index  216
0xad818d459d60  \Windows\System32\drivers\etc   216
0xad818d45a3a0  \LOCAL\mojo.5328.968.1994464298918277830        216
0xad818d45a530  \Windows\Registration\R000000000006.clb 216
0xad818d45a850  \$Directory     216
0xad818d45ab70  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Vpn Tokens 216
0xad818d45ae90  \$Directory     216
0xad818d45b340  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818d45b4d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Visited Links      216
0xad818d45b7f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Site Characteristics Database\LOG  216
0xad818d45c2e0  \CMNotify       216
0xad818d45c470  \$Directory     216
0xad818d45c920  \Windows\System32\en-GB\tquery.dll.mui  216
0xad818d45d0f0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818d45d5a0  \Windows\System32\Windows.System.Diagnostics.dll        216
0xad818d45d8c0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\History    216
0xad818d45dbe0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Vpn Tokens-journal 216
0xad818d45dd70  \$ConvertToNonresident  216
0xad818d45e220  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Web Data   216
0xad818d45e540  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\History-journal    216
0xad818d45e6d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\EdgeCoupons\coupons_data.db\LOCK   216
0xad818d45e860  \LOCAL\mojo.5328.968.16447466239929359361       216
0xad818d45e9f0  \$ConvertToNonresident  216
0xad818d45eb80  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\EdgeCoupons\coupons_data.db\LOG    216
0xad818d45f1c0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Login Data 216
0xad818d45f670  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Nurturing\campaign_history 216
0xad818d45fb20  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Sync Data\LevelDB\LOG      216
0xad818d4602f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Sync Data\LevelDB\000006.log       216
0xad818d460480  \$Directory     216
0xad818d460610  \$Directory     216
0xad818d4607a0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818d460930  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Top Sites  216
0xad818d461100  \LOCAL\mojo.5328.968.16447466239929359361       216
0xad818d4615b0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\libsmartscreenn.dll       216
0xad818d461740  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Site Characteristics Database\000006.ldb   216
0xad818d461a60  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\000005.ldb 216
0xad818d4620a0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Site Characteristics Database\MANIFEST-000005      216
0xad818d4626e0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818d462a00          216
0xad818d462b90  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818d4631d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Sync Data\LevelDB\MANIFEST-000005  216
0xad818d463360  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\History-journal    216
0xad818d4634f0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\icudtl.dat        216
0xad818d463e50  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818d464170  \Windows\System32\mf.dll        216
0xad818d464490  \CMApi  216
0xad818d4647b0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Local Storage\leveldb\000005.ldb   216
0xad818d4655c0  \Windows\System32\msvproc.dll   216
0xad818d465a70  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Local Storage\leveldb\MANIFEST-000004      216
0xad818d4660b0  \Windows\System32\DolbyDecMFT.dll       216
0xad818d466a10  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818d466ec0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Local Storage\leveldb\LOCK 216
0xad818d467500  \$Directory     216
0xad818d4679b0  \$ConvertToNonresident  216
0xad818d4687c0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818d468950  \$ConvertToNonresident  216
0xad818d468ae0  \Windows\System32\OnDemandBrokerClient.dll      216
0xad818d4698f0  \$Directory     216
0xad818d469c10  \$ConvertToNonresident  216
0xad818d46a0c0  \AsyncConnectHlp        216
0xad818d46a3e0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\ExtensionActivityEdge      216
0xad818d46a890  \$Directory     216
0xad818d46abb0  \LOCAL\mojo.5328.5452.3686783538138520373       216
0xad818d46b6a0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\libGLESv2.dll     216
0xad818d46b9c0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818d46be70  \Windows\System32       216
0xad818d46c7d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\LOCK       216
0xad818d46caf0  ￫ﾫﾹￜﾆ￧ﾒﾀ￨ﾅﾇￇﾹ￈ﾀ￧ﾒﾉ￨ﾄ﾿￟ﾹￄﾀ￧ﾒﾀ￨ﾄﾷ￡ﾋﾹￄﾀ￧ﾒﾀ￤ﾠﾯ￡ﾗ﾿￦ﾇﾺ￡ﾼﾏD￨ﾔﾀ￠﾿ﾀ￣ﾾﾄ￨ﾔﾀ￠﾿ﾛ￥ﾦﾈ￤ﾠﾀ￧ﾒﾋ￤ﾠﾤ￬ﾎﾋ￨ﾭﾈ￢ﾑﾜ￤ﾡﾀ￬ﾒﾃ￥ﾼﾰ￬ﾳﾃ￣ﾍﾅ   216
0xad818d46ce10  \$Directory     216
0xad818d46d450  \LOCAL\mojo.5328.5452.3686783538138520373       216
0xad818d46d770  ￤ﾠﾀ￨ﾮﾍￅﾀ   216
0xad818d46d900  ￢ﾖﾒￄﾀ      216
0xad818d46dc20  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818d46ddb0  \Windows\System32\RuntimeBroker.exe     216
0xad818d46e0d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818d46e260  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\metadata\000005.ldb        216
0xad818d46e3f0  ￨ﾀﾀ￤ﾆﾀ￢ﾖﾒￄﾀ￯﾿ﾽ￤ﾊﾊ       216
0xad818d46e8a0  \Windows\Registration\R000000000006.clb 216
0xad818d46ed50  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Favicons   216
0xad818d46f200  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818d46f6b0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\000005.ldb 216
0xad818d46f840  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\000006.log 216
0xad818d46f9d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Service Worker\Database\MANIFEST-000004    216
0xad818d46fe80  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818d4701d0  ￈ﾨ￨ﾵﾇ￪ﾶﾁ￯﾿﾿￈ﾨ￨ﾵﾇ￪ﾶﾁ￯﾿﾿    0
0xad818d470330          216
0xad818d470c90  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\000006.log 216
0xad818d4712d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\MANIFEST-000004    216
0xad818d471460  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\metadata\MANIFEST-000004   216
0xad818d4715f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\000005.ldb 216
0xad818d471aa0  \CMApi  216
0xad818d472270  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\LOCK       216
0xad818d4728b0  \$Directory     216
0xad818d472ef0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Extension State\LOCK       216
0xad818d473080  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\shared_proto_db\000005.ldb 216
0xad818d473530  \$Directory     216
0xad818d474660  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data\index     216
0xad818d4747f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data\index     216
0xad818d474b10  \Windows\Globalization\ICU\icudtl.dat   216
0xad818da13370  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\ExtensionActivityComp      216
0xad818da13e60  \Windows\System32\Dism\WimProvider.dll  216
0xad818da144a0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818da147c0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data\data_2    216
0xad818da14ae0  \$Directory     216
0xad818da14e00  \Windows\System32\winevt\Logs\Microsoft-Windows-FeatureConfiguration%4Operational.evtx  216
0xad818da152b0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data\data_2    216
0xad818da158f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Cache\Cache_Data\data_1    216
0xad818da15a80  \$Directory     216
0xad818da16250  \Windows\System32\AppXDeploymentExtensions.onecore.dll  216
0xad818da16570  \Windows\System32\winevt\Logs\Microsoft-Windows-OOBE-Machine-DUI%4Operational.evtx      216
0xad818da16bb0  \Windows\System32\en-US\combase.dll.mui 216
0xad818da176a0  \Users\Tammam\AppData\Local\Microsoft\Windows\WebCache\V01.loglog       216
0xad818da17ce0  \LOCAL\mojo.5328.968.13706122532805548864       216
0xad818da18320  \Windows\System32\webplatstorageserver.dll      216
0xad818da18640  \Windows\System32\dllhost.exe   216
0xad818da187d0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\CacheStorage\CacheStorage.edb       216
0xad818da18960  \Windows\System32       216
0xad818da18e10  \Windows\Registration\R000000000006.clb 216
0xad818da192c0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Network\Reporting and NEL  216
0xad818da19450  \Windows\System32\en-US\ESENT.dll.mui   216
0xad818da19900  \Dev\Query      216
0xad818da19db0  \Windows\System32       216
0xad818da1a0d0  \Windows\System32\IPSECSVC.DLL  216
0xad818da1a580  \Windows\System32\FwRemoteSvr.dll       216
0xad818da1a710  \$ConvertToNonresident  216
0xad818da1a8a0  \Windows\System32\svchost.exe   216
0xad818da1ad50  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818da1aee0  \Windows\System32\TenantRestrictionsPlugin.dll  216
0xad818da1b200  \Windows\System32\winevt\Logs\Microsoft-Windows-OneBackup%4Debug.evtx   216
0xad818da1b6b0  \Windows\System32\efswrt.dll    216
0xad818da1b840  \Windows\System32\IKEEXT.DLL    216
0xad818da1bb60  \MsFteWds       216
0xad818da1c650  \Program Files\AccessData\FTK Imager\cbfsdisk20.dll     216
0xad818da1c7e0  \Endpoint       216
0xad818da1cc90  \Endpoint       216
0xad818da1ce20  \Endpoint       216
0xad818da1d140  \Winsock2\CatalogChangeListener-174c-0  216
0xad818da1d2d0  \$Directory     216
0xad818da1d460  \$Directory     216
0xad818da1daa0  \Endpoint       216
0xad818da1ddc0  \Windows\System32\feclient.dll  216
0xad818da1e0e0  \Windows\System32\regapi.dll    216
0xad818da1e400  \$Directory     216
0xad818da1e720  \Endpoint       216
0xad818da1e8b0  \Endpoint       216
0xad818da1ea40  \$Directory     216
0xad818da1ebd0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818da1ed60  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\vulkan-1.dll      216
0xad818da1f3a0  \Windows\Registration\R000000000006.clb 216
0xad818da1f6c0  \Endpoint       216
0xad818da1f850  \Windows\System32\CryptoWinRT.dll       216
0xad818da1f9e0  \Windows\System32\SettingsEnvironment.Desktop.dll       216
0xad818da1fb70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818da1fd00  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\vk_swiftshader.dll        216
0xad818da1fe90  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\icudtl.dat        216
0xad818da201e0  ￈ﾸ￨ﾶﾢ￪ﾶﾁ￯﾿﾿￈ﾸ￨ﾶﾢ￪ﾶﾁ￯﾿﾿    0
0xad818da20660  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818da207f0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818da20980  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818da20b10  \Windows\servicing\Packages\Microsoft-Onecore-Identity-TenantRestrictions-WOW64-Package~31bf3856ad364e35~amd64~~10.0.19041.1741.mum     216
0xad818da20e30  \Program Files\AccessData\FTK Imager\boost_system-vc140-mt-1_59.dll     216
0xad818da212e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818da21790  \Windows\System32\WMALFXGFXDSP.dll      216
0xad818da21ab0  \Windows\System32\Dism\VhdProvider.dll  216
0xad818da220f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Top Sites-journal  216
0xad818da22280  \Endpoint       216
0xad818da22410  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818da225a0  \$ConvertToNonresident  216
0xad818da22730  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818da233b0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818da236d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818da239f0  \LOCAL\mojo.5328.968.10361453191332370549       216
0xad818da23b80  \LOCAL\mojo.5328.968.10361453191332370549       216
0xad818da23d10  \$ConvertToNonresident  216
0xad818da241c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\com_electron_outline-client     216
0xad818da24350  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818da244e0  \Windows\System32\winevt\Logs\Microsoft-Windows-OfflineFiles%4Operational.evtx  216
0xad818da24800  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AC\INetCache\MSIMGSIZ.DAT   216
0xad818da25ac0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_200_percent.pak    216
0xad818da25c50  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\resources.pak     216
0xad818da26100  \Windows\System32\en-GB\edgehtml.dll.mui        216
0xad818da26290  \$Directory     216
0xad818da268d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\icudtl.dat        216
0xad818da26a60  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818da26bf0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_200_percent.pak    216
0xad818da27550  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\GrShaderCache\data_0       216
0xad818da276e0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818da27870  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818da27a00  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\resources.pak     216
0xad818da27b90  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\GrShaderCache\data_3       216
0xad818da27eb0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\GrShaderCache\data_2       216
0xad818da281d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818da284f0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\GrShaderCache\data_3       216
0xad818da28680  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818da28e50  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\GrShaderCache\data_1       216
0xad818da29170  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818da29490  \Windows\System32\WordBreakers.dll      216
0xad818da297b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AC\Microsoft\Internet Explorer\DOMStore\0ZK8HXYH    216
0xad818da29c60  \Users\Tammam\AppData\Local\Microsoft\input\en-GB\userdict_v1.0809.dat  216
0xad818da29df0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818da2a430  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818da2a5c0  \Windows\SysWOW64\dui70.dll     216
0xad818da2ac00  ￨ﾙﾪ￯ﾼﾢ￨ﾝﾪ￯ﾼﾣ￨ﾡﾫ￯ﾼﾣ￨ﾥﾬ￯ﾼﾣ￨ﾩﾭ￯ﾼﾤ￨ﾩﾮ￯ﾼﾤ￨ﾱﾯ￯ﾼﾤ￨ﾵﾰ￯ﾼﾥ￨ﾹﾱ￯ﾼﾥ￨ﾽﾱ￯ﾼﾥ￩ﾁﾲ￯ﾼﾦ￩ﾅﾳ￯ﾼﾦ￩ﾉﾴ￯ﾼﾦ￩ﾍﾵ￯ﾼﾦ￩ﾑﾵ￯ﾼﾧ￩ﾕﾶ￯ﾼﾧ￩ﾙﾷ￯ﾼﾧ￩ﾙﾸ￯ﾼﾨ￩ﾝﾸ￯ﾼﾨ￩ﾡﾹ￯ﾼﾨ￩ﾥﾺ￯ﾼﾩ￩ﾩﾻ￯ﾼﾩ￩ﾭﾼ￯ﾼﾩ￩ﾱﾼ￯ﾼﾩ￩ﾵﾽ￯ﾼﾪ￩ﾵﾾ￯ﾼﾪ￩ﾹﾾ￯ﾼﾪ￩ﾽ﾿￯ﾼﾫ￪ﾂﾀ￯ﾼﾫ￪ﾆﾁ￯ﾼﾫ￪ﾊﾁ￯ﾼﾫ￪ﾎﾂ￯ﾼﾬ￪ﾒﾃ￯ﾼﾬ￪ﾒﾃ￯ﾼﾬ￪ﾖﾄ￯ﾼﾬ￪ﾚﾅ￯ﾼﾭ￥ﾕﾀ￯ﾼﾒ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￣ﾠﾨ￯ﾼﾉ￦ﾁﾓ￯ﾼﾺ￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿￯﾿﾿       216
0xad818da2b560          216
0xad818da2b6f0  \CMApi  216
0xad818da2b880  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818da2ba10  \Users\Tammam\AppData\Local\Microsoft\input\en-GB\userdict_v1.0809.dat  216
0xad818da2bd30  \$ConvertToNonresident  216
0xad818da2c500  \$ConvertToNonresident  216
0xad818da2d950  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy      216
0xad818da2dae0  \$Directory     216
0xad818da2f700  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818da2f890  \Windows\SysWOW64\WindowManagementAPI.dll       216
0xad818da2fd40  \Windows\SysWOW64\CoreMessaging.dll     216
0xad818da2fed0  \Program Files\AccessData\FTK Imager\boost_date_time-vc140-mt-1_59.dll  216
0xad818da301f0  \ProgramData\Microsoft\Windows Defender\Definition Updates\{F749C225-0D8B-4F85-8AB3-4E79089A19FE}\mpasbase.vdm  216
0xad818da30220  ￉ﾸ￨ﾶﾣ￪ﾶﾁ￯﾿﾿￉ﾸ￨ﾶﾣ￪ﾶﾁ￯﾿﾿    0
0xad818da32130  \Program Files\AccessData\FTK Imager\LMS-FS.dll 216
0xad818da322c0  \Windows\System32\en-US\combase.dll.mui 216
0xad818da32450  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818da32a90  \Program Files\AccessData\FTK Imager\boost_regex-vc140-mt-1_59.dll      216
0xad818da32c20  \$Directory     216
0xad818da32db0  \Windows\servicing\Packages\Microsoft-OneCore-Fonts-DesktopFonts-NonLeanSupplement-Package~31bf3856ad364e35~amd64~~10.0.19041.1741.mum  216
0xad818da330d0  \Program Files\AccessData\FTK Imager\ad_log.dll 216
0xad818da33260  \Windows\System32\WinMetadata\Windows.Security.winmd    216
0xad818da33a30  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\Cortana.Internal.Search.winmd        216
0xad818da33d50  \Windows\System32\UIRibbonRes.dll       216
0xad818da34520  \Windows\System32\WebRuntimeManager.dll 216
0xad818da349d0  \Program Files\AccessData\FTK Imager\libeay32.dll       216
0xad818da34b60  \CMApi  216
0xad818da34cf0  \Windows\System32       216
0xad818da34e80  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\Cortana.Search.winmd 216
0xad818da351a0  \$Directory     216
0xad818da35330  \Windows\System32\WinMetadata\Windows.Foundation.winmd  216
0xad818da354c0  \Windows\System32\wbem\wmipcima.dll     216
0xad818da35970  \Windows\System32\Geolocation.dll       216
0xad818da35b00  \Windows\Registration\R000000000006.clb 216
0xad818da35c90  \Windows\System32\WinMetadata\Windows.System.winmd      216
0xad818da365f0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818da36780  \Windows\System32\WinMetadata\Windows.ApplicationModel.winmd    216
0xad818da36c30  \Users\Tammam\AppData\Local\Temp\c3912af058\oneetx.exe  216
0xad818da370e0  \Program Files\AccessData\FTK Imager\ProfUISad64.dll    216
0xad818da38080          216
0xad818da39980  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_charmap_exe      216
0xad818da3aab0  \Windows\SysWOW64\ntmarta.dll   216
0xad818da3b0f0  \Windows\servicing\Packages\Microsoft-Windows-Printing-InternetPrinting-Client-Opt-Package~31bf3856ad364e35~amd64~~10.0.19041.1806.mum  216
0xad818da3b280  \Windows\servicing\Packages\Microsoft-Windows-Printing-LPDPrintService-Opt-Package~31bf3856ad364e35~amd64~~10.0.19041.1288.mum  216
0xad818da3b730  \Windows\System32\virtdisk.dll  216
0xad818da3ba50  \Windows\System32\Dism\ImagingProvider.dll      216
0xad818da3bbe0  \Windows\System32\winevt\Logs\Microsoft-Windows-NlaSvc%4Operational.evtx        216
0xad818da3bd70  \$ConvertToNonresident  216
0xad818da3c860  \Windows\System32\en-GB\edgehtml.dll.mui        216
0xad818da3c9f0  \Windows\System32\LocationFrameworkPS.dll       216
0xad818da3cb80  \Windows\System32\winevt\Logs\Microsoft-Windows-NetworkProvisioning%4Operational.evtx   216
0xad818da3cd10  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad818da3d1c0  \Windows\System32\en-GB\AppResolver.dll.mui     216
0xad818da3e480  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_charmap_exe      216
0xad818da3e930  \$ConvertToNonresident  216
0xad818da3ede0  \Windows\System32\winevt\Logs\Microsoft-Windows-DiskDiagnosticResolver%4Operational.evtx        216
0xad818da3f290  \Windows\System32\LocationWinPalMisc.dll        216
0xad818da3f5b0  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818da3f740  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818da3f8d0  \$ConvertToNonresident  216
0xad818da3fd80  \ProgramData\Microsoft\Windows\LfSvc\Geofence\GeofenceApplicationID.dat 216
0xad818da403c0  \$ConvertToNonresident  216
0xad818da40870  \Windows\System32\en-GB\StartTileData.dll.mui   216
0xad818da40a00  ￡ﾹﾙ       216
0xad818da40eb0  \Endpoint       216
0xad818da41360  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad818da42300  ￇﾝ       216
0xad818da42620  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818da43110  \Windows\servicing\Packages\HyperV-Networking-VirtualDevice-Synthetic-merged-Package~31bf3856ad364e35~amd64~~10.0.19041.1741.mum        216
0xad818da432a0  \Windows\servicing\Packages\HyperV-VmBus-Host-Package~31bf3856ad364e35~amd64~~10.0.19041.1889.mum       216
0xad818da43750  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818da43a70  \Windows\servicing\Packages\HyperV-VmBus-VirtualDevice-Package~31bf3856ad364e35~amd64~~10.0.19041.1889.mum      216
0xad818da43d90  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818da44560  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818da446f0  \CMNotify       216
0xad818da44880  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818da44ec0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818da451e0  \$ConvertToNonresident  216
0xad818da459b0  \Windows\System32\winevt\Logs\Microsoft-Windows-NetworkLocationWizard%4Operational.evtx 216
0xad818da45cd0  \$ConvertToNonresident  216
0xad818da45e60  \Windows\SysWOW64\actxprxy.dll  216
0xad818da464a0  \$ConvertToNonresident  216
0xad818da46950  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818da472b0  \Windows\System32\appinfo.dll   216
0xad818da47a80  \Windows\System32\en-US\audiodg.exe.mui 216
0xad818da47c10  \Windows\System32\StorageUsage.dll      216
0xad818da47da0  \Windows\Registration\R000000000006.clb 216
0xad818da48570  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818da48890  \Windows\System32\InprocLogger.dll      216
0xad818da48bb0  \$Directory     216
0xad818da491f0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDelet 216
0xad818da49510  \Windows\System32\en-US\Windows.Web.dll.mui     216
0xad818da49b50  \$ConvertToNonresident  216
0xad818da4a320  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDele  216
0xad818da4a4b0  \$ConvertToNonresident  216
0xad818da4a640  \Windows\System32\winevt\Logs\Microsoft-Windows-Deduplication%4Scrubbing.evtx   216
0xad818da4a7d0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDele  216
0xad818da4a960  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818da4b130  \Windows\System32\winevt\Logs\Microsoft-Windows-NcdAutoSetup%4Operational.evtx  216
0xad818da4c0d0  \$Directory     216
0xad818da4c710  \$Directory     216
0xad818da4d200  ?ￏﾹ￣ﾽﾄ￥ﾄﾁy￯ﾱﾅ￤ﾘﾁￂ﾿￫ﾱﾇ￤ﾠﾀ<￣ﾱﾉ￤ﾨﾀ<￣ﾱﾋ￤ﾰﾀ<￣ﾱﾍ￤ﾸﾀ￪ﾪﾪ￪ﾪﾪ￈﾿￤ﾽﾕￂﾼ￣ﾱﾐ￥ﾄﾀￃ﾿￫ﾱﾒ￥ﾌﾀ<￣ﾱﾔ￥ﾔﾀￄ﾿￥ﾙﾕￂﾼ￫ﾽﾗ￥ﾠﾀￂﾼ￣ﾱﾙ￥ﾨﾀ<￣ﾱﾛ￥ﾰﾀ<￣ﾱﾝ￡ﾀﾀ￥ﾕﾕ￦ﾵﾕ￣ﾼﾮ￥ﾀﾞ￟ﾹ￧ﾠﾑ￣ﾤﾀ￡ﾈﾀ<￣ﾰﾓ￡ﾐﾀ<￣ﾰﾕ￡ﾘﾀ<￣ﾰﾗ￡ﾠﾀ<￣ﾰﾙ￡ﾨﾀ<￣ﾰﾛ￡ﾰﾀ<￣ﾰﾝ￡ﾸﾀ<￥ﾕﾕ￥ﾕﾕ￣ﾰﾟ￢ﾀﾀ<￣ﾰﾡ￢ﾈﾀ<￣ﾰﾣ￢ﾐﾀ< 216
0xad818da4d840  \CMNotify       216
0xad818da4db60  \$ConvertToNonresident  216
0xad818da4de80  \Windows\SysWOW64\msxml6.dll    216
0xad818da4e1a0  \$ConvertToNonresident  216
0xad818da4e4c0  \CMNotify       216
0xad818da4f2d0  \Windows\servicing\Packages\HyperV-Compute-Storage-Package~31bf3856ad364e35~amd64~~10.0.19041.1949.mum  216
0xad818da4f5f0  \Windows\servicing\Packages\HyperV-KernelInt-VSP-merged-Package~31bf3856ad364e35~amd64~~10.0.19041.1.mum        216
0xad818da4f780  \$ConvertToNonresident  216
0xad818da4f910  \Windows\servicing\Packages\HyperV-Guest-KMCL-Package~31bf3856ad364e35~amd64~~10.0.19041.1889.mum       216
0xad818da4faa0  \$ConvertToNonresident  216
0xad818da4fc30  \Windows\servicing\Packages\HyperV-UX-PowerShell-Module-HyperV-merged-Package~31bf3856ad364e35~amd64~~10.0.19041.388.mum        216
0xad818da508b0  \$ConvertToNonresident  216
0xad818da50d60  \Windows\SysWOW64\mswsock.dll   216
0xad818da51080  \Windows\SysWOW64\winnsi.dll    216
0xad818da51210  \Windows\servicing\Packages\Microsoft-Hyper-V-Package-base-Package~31bf3856ad364e35~amd64~~10.0.19041.1682.mum  216
0xad818da513a0  \Windows\servicing\Packages\Microsoft-Hyper-V-Package-base-merged-Package~31bf3856ad364e35~amd64~~10.0.19041.1415.mum   216
0xad818da51530  \Windows\servicing\Packages\HyperV-Guest-KernelInt-Package~31bf3856ad364e35~amd64~~10.0.19041.1889.mum  216
0xad818da516c0  \Windows\servicing\Packages\Microsoft-Client-License-Flexible-Platform-Package~31bf3856ad364e35~amd64~~10.0.19041.2006.mum      216
0xad818da51b70  \Windows\servicing\Packages\Microsoft-Hyper-V-Online-Services-Package~31bf3856ad364e35~amd64~~10.0.19041.1949.mum       216
0xad818dd02370  \Endpoint       216
0xad818dd02500  \CMApi  216
0xad818dd02690  \Windows\System32\msauserext.dll        216
0xad818dd02820  \$Directory     216
0xad818dd029b0  \$Directory     216
0xad818dd02b40  \$Directory     216
0xad818dd034a0  \$Directory     216
0xad818dd03630  \Windows\System32\Windows.Media.dll     216
0xad818dd03c70  \Windows\System32\winevt\Logs\Microsoft-Windows-WindowsBackup%4ActionCenter.evtx        216
0xad818dd03e00  \Windows\System32\SecurityCenterBroker.dll      216
0xad818dd04120  \$Directory     216
0xad818dd042b0  \$Directory     216
0xad818dd04440  \Windows\Fonts\arial.ttf        216
0xad818dd04760  \$Directory     216
0xad818dd048f0  \Windows\System32\en-GB\dui70.dll.mui   216
0xad818dd04c10  \$Directory     216
0xad818dd04da0  \Windows\Fonts\seguisbi.ttf     216
0xad818dd050c0  \$Directory     216
0xad818dd05700  \Windows\System32\WinMetadata\Windows.Web.winmd 216
0xad818dd05a20  \Endpoint       216
0xad818dd05bb0  \Windows\System32\WinMetadata\Windows.UI.winmd  216
0xad818dd05d40  \$Directory     216
0xad818dd061f0  \Windows\SystemResources\Chakra.dll.mun 216
0xad818dd06380  \$Directory     216
0xad818dd06830  \Windows\SysWOW64\gpapi.dll     216
0xad818dd069c0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818dd06b50  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_5.82.19041.1110_none_792d1c772443f647  216
0xad818dd07190  ￅﾁ￦ﾽﾮ￦ﾡﾴ￥ﾹﾥ￬ﾄﾄ￢ﾀﾀ￦ﾙﾯ￧ﾐﾠￒﾚￓﾹￛﾱ￧ﾉﾧ￦ﾅﾥ￫ﾝﾴ￨ﾱﾀ￢ﾂﾁ￧ﾐﾁ￦ﾅﾨ￯﾿ﾽ￣ﾀﾃ￧ﾌﾀ￧ﾁﾵ￠ﾦﾹ￦ﾕﾒ￬ﾁﾭ￤ﾄﾎ￦ﾅﾶ￦ﾅﾴ￫ﾝﾲ￧ﾈﾇￄﾚￕﾳ￤ﾩﾡ￤ﾘﾁ￧ﾘﾆ￡ﾄﾅￆﾄ￢ﾀﾡ￯ﾡﾩ￢ﾀﾅ￦ﾥﾢ￩ﾡﾴ￥ﾌﾂ￦ﾝﾩ￤ﾽﾮ￧ﾑﾵ￠ﾸﾧ￩ﾤﾳ￢ﾀﾀ￧ﾕﾯ￥ﾁﾴ￧ﾤﾗ￦ﾹﾉ￦ﾽﾦ￡ﾏﾴ￧ﾥﾍ￦ﾤﾠￋﾁ￢ﾈﾀ￤ﾌﾬ￦ﾅﾨ￤ﾹﾴ￧ﾑﾯ￦ﾙﾩ￦ﾍﾩ￦ﾅﾡ￧ﾌﾈￄﾄ￦ﾘﾠ￧ﾉﾯ￨ﾀﾠ￧ﾘﾉ￧ﾉﾥ￢ﾭﾳ￬ﾜﾁ￯ﾡﾏ￧ﾌﾙ￡ﾀﾂ￦ﾧﾢ￯ﾄﾂ        216
0xad818dd071c0  ￧ﾈﾘ￨ﾷﾐ￪ﾶﾁ￯﾿﾿￧ﾈﾘ￨ﾷﾐ￪ﾶﾁ￯﾿﾿  -29250
0xad818dd07640  \Windows\System32\Sgrm  216
0xad818dd07c80  \Windows\System32\en-US\wevtapi.dll.mui 216
0xad818dd07e10  \Windows\System32\winevt\Logs\Microsoft-Windows-FileHistory-Core%4WHC.evtx      216
0xad818dd08130  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\heavy_ad_intervention_opt_out.db   216
0xad818dd08450  \Windows\System32\winevt\Logs\OpenSSH%4Operational.evtx 216
0xad818dd085e0  \Windows\System32\elsTrans.dll  216
0xad818dd08770  \Windows\System32\keepaliveprovider.dll 216
0xad818dd08a90  \$Directory     216
0xad818dd08c20  \Windows\Fonts\verdanab.ttf     216
0xad818dd08db0  \Windows\System32\en-GB\hcproviders.dll.mui     216
0xad818dd090d0  \$Directory     216
0xad818dd093f0  \$ConvertToNonresident  216
0xad818dd09580  \$Directory     216
0xad818dd09bc0  \$Directory     216
0xad818dd0a6b0  \Windows\Fonts\webdings.ttf     216
0xad818dd0a840  \Windows\Fonts\verdana.ttf      216
0xad818dd0ab60  \Windows\System32\en-GB\ActionCenter.dll.mui    216
0xad818dd0acf0  \Windows\SysWOW64\tquery.dll    216
0xad818dd0bb00  \Windows\System32\WinBioPlugIns\NUIVoiceWBSAdapters.dll 216
0xad818dd0bc90  \Windows\System32\wscui.cpl     216
0xad818dd0be20  \Windows\Fonts\segoeui.ttf      216
0xad818dd0c2d0  \Windows\System32\en-GB\wscui.cpl.mui   216
0xad818dd0c460  \Windows\System32\wscui.cpl     216
0xad818dd0c5f0  ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￐ﾉ￠ﾠﾃ￯ﾾﾋ￬ﾌﾭ￦ﾺﾵ￬ﾏﾠ￦ﾺﾵ￬ﾋﾰ￦ﾺﾵ      216
0xad818dd0c780  \$Directory     216
0xad818dd0d400  \Windows\System32\SyncController.dll    216
0xad818dd0d720  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Network Action Predictor   216
0xad818dd0dd60  \Windows\Fonts\msyh.ttc 216
0xad818dd0e080  \Windows\System32\winevt\Logs\Microsoft-Windows-Security-Mitigations%4KernelMode.evtx   216
0xad818dd0e530  \Windows\Fonts\segoeui.ttf      216
0xad818dd0eb70  \$Directory     216
0xad818dd0ee90  \$Directory     216
0xad818dd0f1b0  \Windows\System32\accountaccessor.dll   216
0xad818dd0f340  \Windows\Fonts\segoeuil.ttf     216
0xad818dd0f980  \Windows\Fonts\segoeuib.ttf     216
0xad818dd10180  ￇﾘ￨ﾷﾑ￪ﾶﾁ￯﾿﾿ￇﾘ￨ﾷﾑ￪ﾶﾁ￯﾿﾿    0
0xad818dd102e0  \Windows\System32\MCCSEngineShared.dll  216
0xad818dd10600  \Windows\System32\APHostClient.dll      216
0xad818dd10790  \Windows\System32\UserDataLanguageUtil.dll      216
0xad818dd10c40  \Windows\System32\UserDataTypeHelperUtil.dll    216
0xad818dd10dd0  \Windows\System32\dsclient.dll  216
0xad818dd11280  \Windows\Fonts\segoeuib.ttf     216
0xad818dd11410  \Windows\System32\en-US\ws2_32.dll.mui  216
0xad818dd115a0  \Windows\Fonts\segoeuii.ttf     216
0xad818dd11730  \Windows\Fonts\segoeuisl.ttf    216
0xad818dd118c0  \Windows\System32\cemapi.dll    216
0xad818dd11a50  \$ConvertToNonresident  216
0xad818dd11d70  \$Directory     216
0xad818dd12b80  \Windows\Fonts\segoeuiz.ttf     216
0xad818dd12d10  \Windows\System32\winevt\Logs\Microsoft-Windows-Winsock-WS2HELP%4Operational.evtx       216
0xad818dd131c0  \Windows\Fonts\seguibl.ttf      216
0xad818dd134e0  \$Directory     216
0xad818dd13670  \$Directory     216
0xad818dd14160  \$ConvertToNonresident  216
0xad818dd14480  \Windows\Fonts\seguibli.ttf     216
0xad818dd147a0  \$Directory     216
0xad818dd14de0  \Windows\System32\en-US\wevtapi.dll.mui 216
0xad818dd15100  \Windows\System32\SgrmBroker.exe        216
0xad818dd15290  \Windows\Fonts\seguisb.ttf      216
0xad818dd15740  \$ConvertToNonresident  216
0xad818dd158d0  \$Directory     216
0xad818dd15a60  \Windows\System32\PhoneutilRes.dll      216
0xad818dd160a0  \Windows        216
0xad818dd16230  \$Directory     216
0xad818dd16b90  \$Directory     216
0xad818dd16d20  \$Directory     216
0xad818dd16eb0  \Windows\Fonts\seguili.ttf      216
0xad818dd171d0  \$Directory     216
0xad818dd17360  \$Directory     216
0xad818dd174f0  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-ServerUSBDevices%4Admin.evtx   216
0xad818dd17810  \$ConvertToNonresident  216
0xad818dd17e50  \$Directory     216
0xad818dd18620  \Windows\Fonts\seguisbi.ttf     216
0xad818dd18940  \$Directory     216
0xad818dd18c60  \$Directory     216
0xad818dd18df0  ￯ﾾﾐ￢ﾦﾓ￬ﾭﾮ￪ﾯﾃ￫ﾕﾮ￣ﾯﾃ￫ﾕﾮ￣ﾊﾓ￬ﾭﾮ￠ﾺﾓ￬ﾭﾮ￡ﾇﾄ￫ﾕﾮ￧ﾓﾃ￫ﾕﾮ￯ﾧﾂ￫ﾕﾮ￥ﾟﾄ￫ﾕﾮ￩ﾧﾂ￫ﾕﾮ   ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ￠ﾤﾉ       216
0xad818dd19110  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-RemoteConnectionManager%4Admin.evtx    216
0xad818dd195c0  \$Directory     216
0xad818dd198e0  \Windows\Fonts\seguisli.ttf     216
0xad818dd19c00  \$Directory     216
0xad818dd1a240  \$ConvertToNonresident  216
0xad818dd1a6f0  \$Directory     216
0xad818dd1a880  \$Directory     216
0xad818dd1aba0  \$ConvertToNonresident  216
0xad818dd1ad30  \$ConvertToNonresident  216
0xad818dd1b1e0  \$Directory     216
0xad818dd1b690  \$ConvertToNonresident  216
0xad818dd1b820  \$ConvertToNonresident  216
0xad818dd1bb40  \$Directory     216
0xad818dd1bcd0  \$Directory     216
0xad818dd1c4a0  \$ConvertToNonresident  216
0xad818dd1c7c0  \$Directory     216
0xad818dd1cae0  \$ConvertToNonresident  216
0xad818dd1ce00  \$ConvertToNonresident  216
0xad818dd1d120  \$Directory     216
0xad818dd1d2b0  \$ConvertToNonresident  216
0xad818dd1d440  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-ClientUSBDevices%4Operational.evtx     216
0xad818dd1d760  ￤ﾮﾋ￨ﾬﾌ￡ﾑﾃ￤ﾖﾉ￨ﾯﾴ￡ﾁﾹ￯ﾾﾅ￨ﾐﾏￆﾓ  216
0xad818dd1dda0  \Windows\System32\SgrmEnclave.dll       216
0xad818dd1e0c0  \Windows\System32\cdprt.dll     216
0xad818dd1e250  \Windows\SysWOW64\mfc42u.dll    216
0xad818dd1ebb0  \$ConvertToNonresident  216
0xad818dd1eed0  \$Directory     216
0xad818dd1f1f0  \$Directory     216
0xad818dd1f380  \Windows\System32\winevt\Logs\Microsoft-Windows-StorageManagement%4Operational.evtx     216
0xad818dd1f510  \$ConvertToNonresident  216
0xad818dd1f6a0  \$ConvertToNonresident  216
0xad818dd1f830  \$ConvertToNonresident  216
0xad818dd1fce0  \$Directory     216
0xad818dd20190  \$ConvertToNonresident  216
0xad818dd20320  \$ConvertToNonresident  216
0xad818dd20640  \$ConvertToNonresident  216
0xad818dd207d0  \$Directory     216
0xad818dd20af0  \Windows\SysWOW64\mfcore.dll    216
0xad818dd20e10  \$Directory     216
0xad818dd212c0  \$Directory     216
0xad818dd215e0  \Windows\SysWOW64\MFMediaEngine.dll     216
0xad818dd21770  \$Directory     216
0xad818dd21900  \$ConvertToNonresident  216
0xad818dd21a90  \$ConvertToNonresident  216
0xad818dd21db0  \$ConvertToNonresident  216
0xad818dd220d0  \$ConvertToNonresident  216
0xad818dd22260  \$ConvertToNonresident  216
0xad818dd22710  \$Directory     216
0xad818dd228a0  \$Directory     216
0xad818dd22a30  \$Directory     216
0xad818dd22d50  \$Directory     216
0xad818dd22ee0  \$ConvertToNonresident  216
0xad818dd23200  \$Directory     216
0xad818dd23390  \$ConvertToNonresident  216
0xad818dd23520  \$Directory     216
0xad818dd23840  \$Directory     216
0xad818dd239d0  \$Directory     216
0xad818dd23b60  \Windows\System32\winevt\Logs\Microsoft-Windows-SettingSync-OneDrive%4Debug.evtx        216
0xad818dd23cf0  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBWitnessClient%4Informational.evtx    216
0xad818dd241a0  \$ConvertToNonresident  216
0xad818dd24650  \$Directory     216
0xad818dd24970  \Windows\System32\SecurityCenterBrokerPS.dll    216
0xad818dd24b00  \$Directory     216
0xad818dd24c90  \$Directory     216
0xad818dd24e20  \Windows\System32       216
0xad818dd25780  \Windows\System32\en-GB\wscapi.dll.mui  216
0xad818dd25910  \$Directory     216
0xad818dd25aa0  \$Directory     216
0xad818dd25dc0  \$Directory     216
0xad818dd260e0  \$Directory     216
0xad818dd26400  \Windows\SysWOW64\msfeeds.dll   216
0xad818dd26590  \$Directory     216
0xad818dd26720  \$ConvertToNonresident  216
0xad818dd268b0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818dd26a40  \$Directory     216
0xad818dd26bd0  \Windows\System32\svchost.exe   216
0xad818dd26d60  \Windows\System32\winevt\Logs\Microsoft-Windows-Security-Mitigations%4UserMode.evtx     216
0xad818dd27080  \$ConvertToNonresident  216
0xad818dd273a0  \$Directory     216
0xad818dd279e0  \Windows\SysWOW64\imgutil.dll   216
0xad818dd281b0  \CMNotify       216
0xad818dd28980  \Windows\System32\wpdbusenum.dll        216
0xad818dd28ca0  \Windows\SysWOW64\winmmbase.dll 216
0xad818dd29470  \$Directory     216
0xad818dd29600  \Windows\SysWOW64\mfmp4srcsnk.dll       216
0xad818dd29790  \$Directory     216
0xad818dd29c40  \Windows\Fonts\verdanai.ttf     216
0xad818dd2a280  \$Directory     216
0xad818dd2a5a0  \$Directory     216
0xad818dd2a730  \Windows\System32\WUDFHost.exe  216
0xad818dd2a8c0  \Windows\Fonts\verdanaz.ttf     216
0xad818dd2b090  \Windows\Fonts\georgia.ttf      216
0xad818dd2b860  \$Directory     216
0xad818dd2b9f0  \Windows\Fonts\cour.ttf 216
0xad818dd2bb80  \Windows\Fonts\georgiab.ttf     216
0xad818dd2c350  \Windows\Fonts\georgiaz.ttf     216
0xad818dd2c4e0  \Windows\Fonts\webdings.ttf     216
0xad818dd2ccb0  \Windows\Fonts\courbi.ttf       216
0xad818dd2ce40  \Windows\Fonts\couri.ttf        216
0xad818dd2d160  \$Directory     216
0xad818dd2d2f0  \Windows\Fonts\georgiai.ttf     216
0xad818dd2d610  \Windows\Fonts\courbd.ttf       216
0xad818dd2dac0  \$Directory     216
0xad818dd2dc50  \Windows\Fonts\cour.ttf 216
0xad818dd2dde0  \Windows\Fonts\malgun.ttf       216
0xad818dd2e100  \$Directory     216
0xad818dd2e5b0  \Windows\Fonts\trebucbd.ttf     216
0xad818dd2e8d0  \Windows\Fonts\trebucit.ttf     216
0xad818dd2ea60  \Windows\Fonts\segoeuii.ttf     216
0xad818dd2ed80  \Windows\Fonts\impact.ttf       216
0xad818dd2f0a0  \Windows\Fonts\comic.ttf        216
0xad818dd2f3c0          216
0xad818dd2f550  \Windows\Fonts\trebuc.ttf       216
0xad818dd2f6e0          216
0xad818dd2f870          216
0xad818dd2fb90          216
0xad818dd2feb0  \Windows\Fonts\trebucbi.ttf     216
0xad818dd301d0  \$Directory     216
0xad818dd30360  \LOCAL\mojo.5328.5452.2672962643295709583       216
0xad818dd304f0  \$Directory     216
0xad818dd30810  \Windows\Fonts\segoesc.ttf      216
0xad818dd309a0  \Windows\Fonts\impact.ttf       216
0xad818dd30b30  \$Directory     216
0xad818dd30e50  \Windows\Fonts\trebuc.ttf       216
0xad818dd31170  \Windows\Fonts\segoepr.ttf      216
0xad818dd31300  \Windows\Fonts\monbaiti.ttf     216
0xad818dd31490  \Windows\Fonts\monbaiti.ttf     216
0xad818dd31620  \Windows\Fonts\msyi.ttf 216
0xad818dd31ad0  ery.dll 216
0xad818dd31c60  \Windows\Fonts\segoeprb.ttf     216
0xad818dd32430  \Windows\Fonts\msyhbd.ttc       216
0xad818dd325c0  \Windows\Fonts\malgunbd.ttf     216
0xad818dd328e0  \Windows\Fonts\malgunsl.ttf     216
0xad818dd32c00  \Windows\Fonts\msyhl.ttc        216
0xad818dd330b0  \Windows\Fonts\msgothic.ttc     216
0xad818dd333d0  \Windows\Fonts\cambria.ttc      216
0xad818dd33560  \$Directory     216
0xad818dd336f0  \Windows\Fonts\segoescb.ttf     216
0xad818dd33880  \Windows\Fonts\segoepr.ttf      216
0xad818dd33d30  \Windows\Fonts\malgun.ttf       216
0xad818dd365d0  \LOCAL\mojo.5328.5452.2672962643295709583       216
0xad818dd370c0  \$Directory     216
0xad818dd38ce0  \$Directory     216
0xad818dd397d0  \$Directory     216
0xad818dd3d7e0  \$Directory     216
0xad818dd43500  \$Directory     216
0xad818dd43b40  \$Directory     216
0xad818dd43e60  \$Directory     216
0xad818dd44310  \$Directory     216
0xad818dd44630  \$Directory     216
0xad818dd447c0  \wkssvc 216
0xad818dd44950  \srvsvc 216
0xad818dd44c70  \$Directory     216
0xad818dd44e00  \srvsvc 216
0xad818dd45440  \$Directory     216
0xad818dd45760  \$Directory     216
0xad818dd458f0  \$Directory     216
0xad818dd45c10  \CMApi  216
0xad818dd460c0  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad818dd46700  \Windows\System32\wshext.dll    216
0xad818dd46890  \Windows\System32\ieproxy.dll   216
0xad818dd46d40  \Windows\System32\en-US\twinapi.appcore.dll.mui 216
0xad818dd47830  \Windows\Fonts\segoeui.ttf      216
0xad818dd47b50  \Windows\System32\winevt\Logs\Microsoft-Windows-StorageSpaces-ManagementAgent%4WHC.evtx 216
0xad818dd48190  \$Directory     216
0xad818dd48320  \$Directory     216
0xad818dd495e0  \$Directory     216
0xad818dd49770  \$Directory     216
0xad818dd49900  \$Directory     216
0xad818dd49c20  \$Directory     216
0xad818dd4a260  \$Directory     216
0xad818dd4a580  \Windows\System32\Pimstore.dll  216
0xad818dd4abc0  \$Directory     216
0xad818dd4ad50  \$Directory     216
0xad818dd4b840  \$Directory     216
0xad818dd4be80  \Windows\System32\Phoneutil.dll 216
0xad818dd4c1a0  \$ConvertToNonresident  216
0xad818dd4c330  \$ConvertToNonresident  216
0xad818dd4d460  \$Directory     216
0xad818dd4f850  \$Directory     216
0xad818dd501e0  ￈ﾸ￨ﾷﾕ￪ﾶﾁ￯﾿﾿￈ﾸ￨ﾷﾕ￪ﾶﾁ￯﾿﾿    0
0xad818dd512e0  \$Directory     216
0xad818dd528c0  \$Directory     216
0xad818dd53540  \Windows\System32\en-US\msprivs.dll.mui 216
0xad818dd53d10  \Windows\System32\AppXDeploymentExtensions.desktop.dll  216
0xad818dd541c0  \Windows\System32\en-US\wevtsvc.dll.mui 216
0xad818dd54800  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818dd56100  \Windows\System32\winevt\Logs\Microsoft-WindowsPhone-Connectivity-WiFiConnSvc-Channel.evtx      216
0xad818dd56740  \$ConvertToNonresident  216
0xad818dd56a60  \$ConvertToNonresident  216
0xad818dd56bf0  \Windows\System32\winevt\Logs\SMSApi.evtx       216
0xad818dd576e0  ￤ﾏﾇ@     216
0xad818dd57b90  \$ConvertToNonresident  216
0xad818dd58810  \$ConvertToNonresident  216
0xad818dd5a430  \$ConvertToNonresident  216
0xad818dd5a5c0  \$ConvertToNonresident  216
0xad818dd5a750  \$ConvertToNonresident  216
0xad818dd5ac00  \$ConvertToNonresident  216
0xad818dd5b0b0  \$ConvertToNonresident  216
0xad818dd5b560  \Windows\System32\winevt\Logs\Microsoft-Windows-WorkFolders%4Operational.evtx   216
0xad818dd5ba10  \$ConvertToNonresident  216
0xad818dd5c820  \$ConvertToNonresident  216
0xad818dd5cb40  \$ConvertToNonresident  216
0xad818dd60220  ￉ﾸ￨ﾷﾖ￪ﾶﾁ￯﾿﾿￉ﾸ￨ﾷﾖ￪ﾶﾁ￯﾿﾿    0
0xad818dd60e70  \$ConvertToNonresident  216
0xad818dd622c0  \Windows\System32\en-US\winhttp.dll.mui 216
0xad818dd638a0  \$ConvertToNonresident  216
0xad818dd64200  \Windows\System32\winevt\Logs\Microsoft-Windows-Win32k%4Operational.evtx        216
0xad818dd65c90  \$ConvertToNonresident  216
0xad818dd66780  \Windows\System32\winevt\Logs\Microsoft-Windows-WDAG-PolicyEvaluator-GP%4Operational.evtx       216
0xad818dd670e0  \$ConvertToNonresident  216
0xad818dd67ef0  \$ConvertToNonresident  216
0xad818dd689e0  \$ConvertToNonresident  216
0xad818dd68b70  \$ConvertToNonresident  216
0xad818dd69340  \Windows\System32\winevt\Logs\Microsoft-Windows-VDRVROOT%4Operational.evtx      216
0xad818dd69e30  \$ConvertToNonresident  216
0xad818dd6a470  \Windows\System32\winevt\Logs\Microsoft-Windows-VHDMP-Operational.evtx  216
0xad818dd6a790  \$ConvertToNonresident  216
0xad818dd6ac40  \$ConvertToNonresident  216
0xad818dd6ba50  \Windows\System32\en-US\wldp.dll.mui    216
0xad818dd6bbe0  \Windows\System32\winevt\Logs\Microsoft-Windows-UAC%4Operational.evtx   216
0xad818dd6c3b0  \$ConvertToNonresident  216
0xad818dd6c860  \$ConvertToNonresident  216
0xad818dd6d1c0  \$ConvertToNonresident  216
0xad818dd6d350  \$ConvertToNonresident  216
0xad818dd6db20  \Windows\System32\winevt\Logs\Microsoft-Windows-UAC-FileVirtualization%4Operational.evtx        216
0xad818dd6e480  \$ConvertToNonresident  216
0xad818dd6ede0  \$ConvertToNonresident  216
0xad818dd6f100  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-ServerUSBDevices%4Operational.evtx     216
0xad818dd6f740  \$ConvertToNonresident  216
0xad818dd6fa60  \$ConvertToNonresident  216
0xad818dd70230  \$ConvertToNonresident  216
0xad818dd70870  \Windows\System32\winevt\Logs\Microsoft-Windows-Troubleshooting-Recommended%4Operational.evtx   216
0xad818dd71810  \Windows\System32\winevt\Logs\Microsoft-Windows-TerminalServices-RemoteConnectionManager%4Operational.evtx      216
0xad818dd71cc0  \$ConvertToNonresident  216
0xad818dd72620  \$ConvertToNonresident  216
0xad818dd72df0  \Windows\System32\winevt\Logs\Microsoft-Windows-SMBWitnessClient%4Admin.evtx    216
0xad818dd73110  \$ConvertToNonresident  216
0xad818dd759b0  \Windows\System32\winevt\Logs\Microsoft-Windows-Security-UserConsentVerifier%4Audit.evtx        216
0xad818dd75b40  \$ConvertToNonresident  216
0xad818dd75e60  \$ConvertToNonresident  216
0xad818dd77760  \$ConvertToNonresident  216
0xad818dd77da0  \$ConvertToNonresident  216
0xad818dd79380  \$ConvertToNonresident  216
0xad818dd796a0  \$ConvertToNonresident  216
0xad818dd79e70  \$ConvertToNonresident  216
0xad818dd7a320  \Windows\System32\winevt\Logs\Microsoft-Windows-Security-Audit-Configuration-Client%4Operational.evtx   216
0xad818dd7a4b0  \$ConvertToNonresident  216
0xad818dd7ac80  \$ConvertToNonresident  216
0xad818dd7b2c0  \Windows\System32\winevt\Logs\Microsoft-Windows-Security-Netlogon%4Operational.evtx     216
0xad818dd7b770  \Windows\System32\winevt\Logs\Microsoft-Windows-RemoteDesktopServices-RdpCoreTS%4Admin.evtx     216
0xad818dd7b900  \$ConvertToNonresident  216
0xad818dd7ba90  \Windows\System32\winevt\Logs\Microsoft-Windows-Resource-Exhaustion-Resolver%4Operational.evtx  216
0xad818dd7cbc0  ￮ﾼﾉￚﾼ￣ﾱﾫ￦ﾰﾃ<￯ﾱﾭ￯ﾀﾀￃﾼ￯ﾽﾮ￡ﾄﾃￆﾹ￫ﾳﾱ￦ﾼﾀￄﾼ￧ﾳﾲ￧ﾀﾀ|￫ﾳﾳ￯ﾐﾏￎﾹ￯ﾱﾱ￧ﾈﾂ<￥ﾕﾕ￥ﾕﾕ￣ﾱﾳ￧ﾐﾀ<￣ﾱﾵ￧ﾘﾀ<￣ﾱﾷ￧ﾠﾀ<￣ﾱﾹ￧ﾨﾀ<￣ﾱﾻ￧ﾰﾀ<￣ﾱﾽ￧ﾸﾀ<￣ﾱ﾿￨ﾀﾀ<￯ﾲﾁ￯ﾔﾄￕﾼ￫ﾪﾪ￥ﾕﾚ￫ﾲﾂ￨ﾌﾀ<￣ﾲﾄ￨ﾔﾀￄﾼ￣ﾳﾶ￨ﾘﾁ￟﾿￣ﾤﾑ￨ﾜﾆￄﾼ￣ﾲﾈ￨ﾤﾀￃ﾿￠ﾲﾽￄﾹ￣ﾲﾊ￯ﾜﾂ￈ﾼ￧ﾲﾋ￨ﾰﾁￂﾼ￫ﾳﾸ    216
0xad818dd7cd50  \$ConvertToNonresident  216
0xad818dd7cee0  \Windows\System32\winevt\Logs\Microsoft-Windows-RetailDemo%4Admin.evtx  216
0xad818dd7d6b0  \$ConvertToNonresident  216
0xad818dd7d840  \$ConvertToNonresident  216
0xad818dd7d9d0  \$ConvertToNonresident  216
0xad818dd7db60  \$ConvertToNonresident  216
0xad818dd7de80  \Windows\System32\winevt\Logs\Microsoft-Windows-RemoteDesktopServices-SessionServices%4Operational.evtx 216
0xad818dd7e4c0  \Windows\System32\winevt\Logs\Microsoft-Windows-RestartManager%4Operational.evtx        216
0xad818dd7e650  \$ConvertToNonresident  216
0xad818dd7f780  \$ConvertToNonresident  216
0xad818dd7faa0  \$ConvertToNonresident  216
0xad818dd7fc30  \$ConvertToNonresident  216
0xad818dd800e0  \Windows\System32\winevt\Logs\Microsoft-Windows-RemoteAssistance%4Operational.evtx      216
0xad818dd80270  <￣ﾱﾒ￥ﾌﾀ<￣ﾱﾔ￥ﾔﾀ<￣ﾱﾖ￥ﾜﾀ<￣ﾱﾘ￥ﾤﾀ<￣ﾱﾚ￥ﾔﾀ￥ﾕﾕ￥ﾭﾕ<￣ﾱﾜ￥ﾴﾀ<￣ﾱﾞ￥ﾼﾀ<￣ﾱﾠ￦ﾄﾀ<￣ﾱﾢ￦ﾌﾀ<￣ﾱﾤ￦ﾔﾀ<￣ﾱﾦ￦ﾜﾀ<￣ﾱﾨ￦ﾤﾀ<￣ﾱﾪ￥ﾔﾀ￥ﾕﾕ￦ﾭﾕ<￣ﾱﾬ￦ﾴﾀ<￣ﾱﾮ￦ﾼﾀ<￣ﾱﾰ￧ﾄﾀ<￣ﾱﾲ￧ﾌﾀ<￣ﾱﾴ￧ﾔﾀ<￣ﾱﾶ￧ﾜﾀ<￣ﾱﾸ￧ﾤﾀ<￣ﾱﾺ￥ﾔﾀ￥ﾕﾕ￧ﾭﾕ<￣ﾱﾼ￧ﾴﾀ<￣ﾱﾾ￧ﾼﾀ<￣ﾲﾀ￨ﾄﾀ<￣ﾲﾂ￨ﾌﾀ<￣ﾲﾄ￨ﾔﾀ<￣ﾲﾆ￨ﾜﾀ<￣ﾲﾈ￨ﾤﾀ<￣ﾲﾊ￥ﾔﾀ   216
0xad818dd80590  \$ConvertToNonresident  216
0xad818dd808b0  \$ConvertToNonresident  216
0xad818dd81530  \Windows\System32\winevt\Logs\Microsoft-Windows-RemoteAssistance%4Admin.evtx    216
0xad818dd816c0  \$ConvertToNonresident  216
0xad818dd81850  \$ConvertToNonresident  216
0xad818dd821b0  \Windows\System32\winevt\Logs\Microsoft-Windows-Provisioning-Diagnostics-Provider%4AutoPilot.evtx       216
0xad818dd824d0  \Windows\System32\winevt\Logs\Microsoft-Windows-Provisioning-Diagnostics-Provider%4Admin.evtx   216
0xad818e292500  \Windows\System32\winevt\Logs\Microsoft-Windows-ModernDeployment-Diagnostics-Provider%4ManagementService.evtx   216
0xad818e292690  \$ConvertToNonresident  216
0xad818e292820  \$ConvertToNonresident  216
0xad818e292b40  \Windows\System32\en-US\WsmRes.dll.mui  216
0xad818e292cd0  \Windows\System32\winevt\Logs\Microsoft-Windows-Mobile-Broadband-Experience-Parser-Task%4Operational.evtx       216
0xad818e292e60          216
0xad818e293180  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818e293310  \$Directory     216
0xad818e2934a0  \$ConvertToNonresident  216
0xad818e293630          216
0xad818e2937c0  ￣﾿﾿￠ﾨﾀ￤ﾢﾉ￡ﾔﾍￆﾺ￬ﾱﾁￂﾬￄﾁ     216
0xad818e293950  \$Directory     216
0xad818e293c70  \$ConvertToNonresident  216
0xad818e293e00  \Windows\System32\winevt\Logs\Microsoft-Windows-ModernDeployment-Diagnostics-Provider%4Autopilot.evtx   216
0xad818e294120  \$Directory     216
0xad818e294440  \Windows\System32\winevt\Logs\Microsoft-Windows-ModernDeployment-Diagnostics-Provider%4Admin.evtx       216
0xad818e294c10  \$ConvertToNonresident  216
0xad818e2953e0  \$Directory     216
0xad818e295570  \$ConvertToNonresident  216
0xad818e295700  \Windows\System32\en-US\bcrypt.dll.mui  216
0xad818e295890  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-WDI%4Operational.evtx    216
0xad818e295a20  \$ConvertToNonresident  216
0xad818e296380  \$Directory     216
0xad818e296510  \Windows\System32\winevt\Logs\Microsoft-Windows-KeyboardFilter%4Admin.evtx      216
0xad818e296ce0  \Windows\System32\winevt\Logs\Microsoft-Windows-Known Folders API Service.evtx  216
0xad818e297320  \$ConvertToNonresident  216
0xad818e2974b0  \$ConvertToNonresident  216
0xad818e298130          216
0xad818e2982c0  \$ConvertToNonresident  216
0xad818e2985e0  \Windows\System32\en-US\combase.dll.mui 216
0xad818e298770  \$ConvertToNonresident  216
0xad818e2998a0  \$ConvertToNonresident  216
0xad818e299bc0  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-PnP%4Configuration.evtx  216
0xad818e299ee0  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-EventTracing%4Admin.evtx 216
0xad818e29a6b0  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-ApphelpCache%4Operational.evtx   216
0xad818e29a840  \$ConvertToNonresident  216
0xad818e29b1a0  \Windows\System32\winevt\Logs\Microsoft-Windows-Kernel-IO%4Operational.evtx     216
0xad818e29b7e0  \$ConvertToNonresident  216
0xad818e29bc90  \$ConvertToNonresident  216
0xad818e29c780  \Windows\System32\winevt\Logs\Microsoft-Windows-IPxlatCfg%4Operational.evtx     216
0xad818e29c910  \$ConvertToNonresident  216
0xad818e29d400  \Windows\System32\winevt\Logs\Microsoft-Windows-KdsSvc%4Operational.evtx        216
0xad818e29dd60  \$ConvertToNonresident  216
0xad818e29e850  \Windows\System32\winevt\Logs\Microsoft-Windows-International-RegionalOptionsControlPanel%4Operational.evtx     216
0xad818e29e9e0  \Windows\System32\winevt\Logs\Microsoft-Windows-Hyper-V-VID-Admin.evtx  216
0xad818e29eb70  \$ConvertToNonresident  216
0xad818e29ed00          216
0xad818e29f1b0  \Windows\System32\winevt\Logs\Microsoft-Windows-Hyper-V-Hypervisor-Admin.evtx   216
0xad818e29f4d0  \$ConvertToNonresident  216
0xad818e29f980  \$ConvertToNonresident  216
0xad818e29fb10  \$ConvertToNonresident  216
0xad818e2a0920  \$ConvertToNonresident  216
0xad818e2a1410  \Windows\System32\winevt\Logs\Microsoft-Windows-HomeGroup Provider Service%4Operational.evtx    216
0xad818e2a15a0  \$Directory     216
0xad818e2a18c0  \$ConvertToNonresident  216
0xad818e2a1be0  \Windows\System32\winevt\Logs\Microsoft-Windows-HomeGroup Listener Service%4Operational.evtx    216
0xad818e2a2220  \$ConvertToNonresident  216
0xad818e2a23b0  \Windows\System32\WWAHost.exe   216
0xad818e2a2ea0  \$ConvertToNonresident  216
0xad818e2a31c0  \$ConvertToNonresident  216
0xad818e2a3b20  \Windows\System32\winevt\Logs\Microsoft-Windows-HomeGroup Control Panel%4Operational.evtx       216
0xad818e2a3cb0  \Windows\System32\DismApi.dll   216
0xad818e2a4160  \$ConvertToNonresident  216
0xad818e2a4c50  \$Directory     216
0xad818e2a4de0  \Windows\System32\winevt\Logs\Microsoft-Windows-Folder Redirection%4Operational.evtx    216
0xad818e2a5100  \$Directory     216
0xad818e2a5420  \Windows\Fonts\segoeuii.ttf     216
0xad818e2a5740  \$ConvertToNonresident  216
0xad818e2a58d0  \$Directory     216
0xad818e2a5a60  \$Directory     216
0xad818e2a5d80  \Windows\System32\winevt\Logs\Microsoft-Windows-EDP-Audit-TCB%4Admin.evtx       216
0xad818e2a60a0  \$ConvertToNonresident  216
0xad818e2a6230  \$Directory     216
0xad818e2a63c0  \$ConvertToNonresident  216
0xad818e2a6550  \$Directory     216
0xad818e2a66e0  \Windows\System32\winevt\Logs\Microsoft-Windows-FMS%4Operational.evtx   216
0xad818e2a6870  \$ConvertToNonresident  216
0xad818e2a6a00  \$Directory     216
0xad818e2a6d20  \$Directory     216
0xad818e2a6eb0  \Windows\System32\winevt\Logs\Microsoft-Windows-FileHistory-Engine%4BackupLog.evtx      216
0xad818e2a71d0  \$ConvertToNonresident  216
0xad818e2a7360  \Windows\Fonts\segoeui.ttf      216
0xad818e2a74f0  \$Directory     216
0xad818e2a7680  \Windows\Fonts\segoeuib.ttf     216
0xad818e2a7810  \$Directory     216
0xad818e2a79a0  \Windows\Fonts\segoeuil.ttf     216
0xad818e2a7b30  \Windows\Fonts\segoeuisl.ttf    216
0xad818e2a7e50  \$Directory     216
0xad818e2a8170  \$Directory     216
0xad818e2a8300  \$Directory     216
0xad818e2a8490  \Windows\Fonts\seguili.ttf      216
0xad818e2a8620  \Windows\Fonts\seguisbi.ttf     216
0xad818e2a87b0  \$ConvertToNonresident  216
0xad818e2a8940  \Windows\Fonts\seguisb.ttf      216
0xad818e2a8ad0  \Windows\Fonts\seguisli.ttf     216
0xad818e2a8c60  \$ConvertToNonresident  216
0xad818e2a8df0  \$ConvertToNonresident  216
0xad818e2a9110  \$Directory     216
0xad818e2a92a0  \$Directory     216
0xad818e2a95c0  \$Directory     216
0xad818e2a98e0  \$Directory     216
0xad818e2a9a70  \$Directory     216
0xad818e2a9c00  \Windows\Fonts\seguibl.ttf      216
0xad818e2a9d90  \$ConvertToNonresident  216
0xad818e2aa0b0  \$ConvertToNonresident  216
0xad818e2aa240  \Windows\System32\winevt\Logs\Microsoft-Windows-EapMethods-Ttls%4Operational.evtx       216
0xad818e2aa3d0  \$Directory     216
0xad818e2aa560  \Windows\System32\winevt\Logs\Microsoft-Windows-EapMethods-RasTls%4Operational.evtx     216
0xad818e2aa6f0  \$Directory     216
0xad818e2aa880  \Windows\System32\winevt\Logs\Microsoft-Windows-EDP-Application-Learning%4Admin.evtx    216
0xad818e2aaa10  \$Directory     216
0xad818e2aaba0  \Windows\Fonts\seguibli.ttf     216
0xad818e2aad30  \$Directory     216
0xad818e2aaec0  \Windows\Fonts\segoeuiz.ttf     216
0xad818e2ab1e0  \$ConvertToNonresident  216
0xad818e2ab370  \$ConvertToNonresident  216
0xad818e2ab500  \Windows\Fonts\segoeui.ttf      216
0xad818e2ab690  \Windows\Fonts\segoeuil.ttf     216
0xad818e2ab9b0  \Windows\System32\winevt\Logs\Microsoft-Windows-DucUpdateAgent%4Operational.evtx        216
0xad818e2abb40  \$ConvertToNonresident  216
0xad818e2abcd0  \Windows\Fonts\segoeuisl.ttf    216
0xad818e2abe60  \Windows\Fonts\seguili.ttf      216
0xad818e2ac180  \Windows\Fonts\segoeuib.ttf     216
0xad818e2ac310  \Windows\Fonts\segoeuii.ttf     216
0xad818e2ac630  \Windows\Fonts\seguisb.ttf      216
0xad818e2ac7c0  \Windows\Fonts\seguisli.ttf     216
0xad818e2ac950  \Windows\Fonts\seguiemj.ttf     216
0xad818e2acae0  \Windows\Fonts\cambria.ttc      216
0xad818e2acc70  \Windows\Fonts\cambria.ttc      216
0xad818e2ace00  \Windows\Fonts\segoeuiz.ttf     216
0xad818e2ad120  \$ConvertToNonresident  216
0xad818e2ad2b0  \Windows\Fonts\seguibl.ttf      216
0xad818e2ad440  \Windows\Fonts\seguibli.ttf     216
0xad818e2ad5d0  \Windows\Fonts\seguisbi.ttf     216
0xad818e2ad760  \Windows\Fonts\seguiemj.ttf     216
0xad818e2ada80  \$ConvertToNonresident  216
0xad818e2adc10  \Windows\Fonts\YuGothR.ttc      216
0xad818e2ae250  \Windows\System32\winevt\Logs\Microsoft-Windows-DxgKrnl-Operational.evtx        216
0xad818e2ae570  \Windows\Fonts\consolab.ttf     216
0xad818e2ae700  \Windows\Fonts\consolaz.ttf     216
0xad818e2ae890  \Windows\Fonts\consolai.ttf     216
0xad818e2aea20  \Windows\Fonts\YuGothM.ttc      216
0xad818e2aed40  ￫ﾐﾇ￫ﾜﾇ￨ﾽﾗ￪ﾜﾃ￮ﾇﾮ￧ﾨﾡ￭ﾄﾃ￩ﾇﾉ￡ﾉﾰ￧ﾱﾸ￯﾿ﾽ￪ﾞﾏ￡ﾴﾨ￧ﾝﾌ￭ﾄﾃ￮ﾖﾃ￮ﾜﾃ￦﾿ﾝ￥ﾂﾍ￫ﾀﾣￃﾝ￨ﾅﾁ￢ﾡﾭ￨ﾏﾨ￤ﾡﾹ￧ﾀﾷ￟ﾴ￩ﾤﾘ￦﾿﾿￯ﾙﾻￅﾈ￪ﾁﾲ￪ﾄﾎ￢ﾼﾣ￯ﾇﾜ￤ﾫﾃ￩ﾡﾈ￧ﾍﾀ￮ﾜﾁ￮ﾴﾁ￬ﾼﾃ￯﾿ﾽ￥ﾅﾆ￪ﾈﾋ￩ﾻﾟ￭ﾘﾓ￩ﾫﾌ￬ﾎﾜ￬ﾙﾐ￥ﾆﾴ￯﾿ﾽ￥ﾀﾱ￩ﾌﾼ￢ﾌﾨ￡ﾃﾊ￪ﾀﾶ￥ﾙﾇￊﾬ￡ﾖﾠ￮ﾰﾁ￝ﾫ￮ﾘﾄ￪ﾾﾬ￡ﾴﾃ￮ﾬﾄ￫﾿ﾁ￠ﾡﾫ￥ﾷﾜ￨ﾐﾻ￥ﾙﾳ￮ﾸﾁ￐ﾙ￢ﾠﾢ￤ﾛﾸ￤ﾱﾁ￮ﾈﾊ￡ﾒ﾿￧ﾾﾔ￭ﾓﾙ￠ﾲﾆ￡ﾼﾠ 216
0xad818e2aeed0  \Windows\Fonts\msyhbd.ttc       216
0xad818e2af1f0  \Windows\Fonts\YuGothB.ttc      216
0xad818e2af510  \$ConvertToNonresident  216
0xad818e2af6a0  \Windows\Fonts\YuGothL.ttc      216
0xad818e2af830  ￣ﾳﾀ￮ﾀﾀ<￫ﾶﾠ￫ﾰﾅ￢ﾀﾈ=￠ﾡﾼ￠ﾬﾽ=￯ﾱﾀ￨ﾀﾀ￯ﾔﾱ￠ﾪﾺ￤ﾩﾠ￪ﾩﾩ￧ﾲﾔ￮ﾀﾀ￯ﾯﾸ￨ﾀﾯ|￬ﾡﾠￒﾻ￣ﾲﾀ￪ﾀﾀ<    216
0xad818e2af9c0  ￫ﾢﾨￄﾁ￡ﾴﾜ￯﾿ﾽ￨ﾄﾞ￪ﾤﾖ￪ﾅﾦ￫ﾶﾄ￮ﾷﾶ￪ﾄﾌ￦ﾞﾣ￮ﾞﾡ￤ﾘﾐ￤ﾸﾱ￢ﾜﾊ￬ﾃﾞ￮ﾸﾔ￮ﾂﾻ￬ﾱﾶ￡ﾶﾜ￠ﾨﾡ￣ﾾﾶ￮ﾬﾁ￤ﾃﾜ￪ﾎﾱ￢ﾒﾐ￮ﾜﾅ￤ﾪﾰ￪ﾘﾱ￧ﾂﾐ￠ﾨﾇ￨ﾗﾾ￢ﾮﾄ￥ﾩﾈ￮ﾰﾁ￢ﾬﾊ￦ﾄﾆ￦ﾏﾁ￢ﾰﾨ￦ﾦﾦￕﾁ￬ﾢﾁ￢ﾚﾬ￩ﾉﾜ￦ﾬﾮ￨ﾔﾟ￪ﾡﾘ￫ﾁﾓ￩ﾣﾔ￩ﾵﾳ￥ﾊﾟ￨ﾉﾇ￢ﾉﾵ￥ﾂ﾿￧ﾢﾊ￮ﾯﾪ￪ﾑﾶ￥ﾈﾰ￥ﾯﾋ￮ﾣﾗ￣ﾅﾭ￩ﾧﾪ￠ﾡﾷ￯﾿ﾽ￢ﾉﾽ￣ﾝﾄ        216
0xad818e2afb50  \Windows\Fonts\YuGothL.ttc      216
0xad818e2afce0  \Windows\Fonts\msyh.ttc 216
0xad818e2afe70  \$ConvertToNonresident  216
0xad818e2b0190  \Windows\Fonts\msyhl.ttc        216
0xad818e2b0320  \Windows\Fonts\YuGothB.ttc      216
0xad818e2b04b0  \Windows\Fonts\msyhbd.ttc       216
0xad818e2b0640  \Windows\Fonts\msyhl.ttc        216
0xad818e2b07d0  \$ConvertToNonresident  216
0xad818e2b0960  \Windows\Fonts\msyh.ttc 216
0xad818e2b0af0  \$ConvertToNonresident  216
0xad818e2b0c80  \Windows\Fonts\YuGothR.ttc      216
0xad818e2b1130  \Windows\Fonts\consola.ttf      216
0xad818e2b12c0  \$ConvertToNonresident  216
0xad818e2b1450  ￧ﾲﾀ￦ﾁﾫ|￣ﾱﾀ￪ﾀﾀ<￪ﾮﾪ￥ﾔﾲ￯ﾰﾠ  <￫ﾳﾠ￬ﾀﾀ<￪ﾺﾠ￉ﾼ<￪ﾼﾠ{￣ﾼﾀ￦ﾔﾀ￫ﾲﾠ￮ﾀﾅￄﾼ￣ﾳﾀ￯ﾴﾀ        216
0xad818e2b1a90  \$ConvertToNonresident  216
0xad818e2b20d0  \Windows\Fonts\consolaz.ttf     216
0xad818e2b2580  \$ConvertToNonresident  216
0xad818e2b2a30  \$ConvertToNonresident  216
0xad818e2b2d50  \$ConvertToNonresident  216
0xad818e2b3b60  \$ConvertToNonresident  216
0xad818e2b3e80  \Windows\Fonts\consolai.ttf     216
0xad818e2b41a0  \Windows\Fonts\consola.ttf      216
0xad818e2b4330  \Windows\System32\winevt\Logs\Microsoft-Windows-Diagnosis-PCW%4Operational.evtx 216
0xad818e2b4650  \Windows\Fonts\consolab.ttf     216
0xad818e2b4b00  \$ConvertToNonresident  216
0xad818e2b4e20  \Windows\System32\winevt\Logs\Microsoft-Windows-DeviceManagement-Enterprise-Diagnostics-Provider%4Operational.evtx      216
0xad818e2b5c30  \$ConvertToNonresident  216
0xad818e2b6590  \Windows\System32\winevt\Logs\Microsoft-Windows-Devices-Background%4Operational.evtx    216
0xad818e2b7b70  \$ConvertToNonresident  216
0xad818e2b8340  \$ConvertToNonresident  216
0xad818e2b8b10  \Windows\System32\winevt\Logs\Microsoft-Windows-CorruptedFileRecovery-Client%4Operational.evtx  216
0xad818e2b8ca0  \$ConvertToNonresident  216
0xad818e2b92e0  \Windows\System32\InstallService.dll    216
0xad818e2baa50  \$ConvertToNonresident  216
0xad818e2bad70  \$ConvertToNonresident  216
0xad818e2bc1c0  \$ConvertToNonresident  216
0xad818e2bd2f0  \$ConvertToNonresident  216
0xad818e2bdde0  \Windows\System32\winevt\Logs\Microsoft-Windows-BranchCache%4Operational.evtx   216
0xad818e2be100  \$ConvertToNonresident  216
0xad818e2be5b0  \$ConvertToNonresident  216
0xad818e2bed80  \$ConvertToNonresident  216
0xad818e2bf550  \$ConvertToNonresident  216
0xad818e2bf6e0  \$ConvertToNonresident  216
0xad818e2c09a0  \$ConvertToNonresident  216
0xad818e2c1490  \$ConvertToNonresident  216
0xad818e2c22a0  \$ConvertToNonresident  216
0xad818e2c28e0  \$ConvertToNonresident  216
0xad818e2c3240  \$ConvertToNonresident  216
0xad818e2c3ec0  \$ConvertToNonresident  216
0xad818e2c41e0  ￦ﾟﾽN￡ﾀﾡ    216
0xad818e2c4b40  \$ConvertToNonresident  216
0xad818e2c54a0  \$ConvertToNonresident  216
0xad818e2c5e00  \$ConvertToNonresident  216
0xad818e2c6c10  \$ConvertToNonresident  216
0xad818e2c70c0  \$ConvertToNonresident  216
0xad818e2c7a20  \$ConvertToNonresident  216
0xad818e2c81f0  \Windows\System32\winevt\Logs\Microsoft-Windows-AAD%4Operational.evtx   216
0xad818e2c8380  \$ConvertToNonresident  216
0xad818e2c8ce0  \$ConvertToNonresident  216
0xad818e2c9320  \Windows\System32\winevt\Logs\Microsoft-Client-License-Flexible-Platform%4Admin.evtx    216
0xad818e2c9960  \$ConvertToNonresident  216
0xad818e2c9c80  \$ConvertToNonresident  216
0xad818e2ca450  \$ConvertToNonresident  216
0xad818e2d0850  \Windows\System32\en-US\ole32.dll.mui   216
0xad818e364500  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\load_statistics.db-wal     216
0xad818e365310  \Program Files\AccessData\FTK Imager\boost_chrono-vc140-mt-1_59.dll     216
0xad818e367250  \Windows\System32\notepad.exe   216
0xad818e3673e0  \Windows\System32       216
0xad818e367700  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad818e367a20  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818e368380  \Windows\System32\winevt\Logs\Securit   216
0xad818e368b50  \ProgramData\Microsoft\Windows Defender\Definition Updates\{F749C225-0D8B-4F85-8AB3-4E79089A19FE}\mpengine.dll  216
0xad818e368ce0  \Windows\apppatch\sysmain.sdb   216
0xad818e369640  \Windows\System32\en-GB\StartTileData.dll.mui   216
0xad818e3697d0  \Windows\System32\en-GB\datamap.0809.dat        216
0xad818e369e10  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MpClient.dll     216
0xad818e36a2c0  \Windows\ShellExperiences\JumpViewUI.dll        216
0xad818e36a450  \Windows\System32\WinSync.dll   216
0xad818e36a770  edAccess        216
0xad818e36a900  \$Directory     216
0xad818e36ac20  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818e36adb0  \Windows\System32\WinMetadata\Windows.UI.winmd  216
0xad818e36b260  \Windows\System32\en-US\taskhostw.exe.mui       216
0xad818e36b710  \Windows\System32\dssvc.dll     216
0xad818e36bee0  \Windows\System32       216
0xad818e36c200  \Windows\System32\en-US\ESENT.dll.mui   216
0xad818e36c520  \$Directory     216
0xad818e36c840  \Windows\Registration\R000000000006.clb 216
0xad818e36c9d0  \Windows\System32\winevt\Logs\Microsoft-Windows-Windows Defender%4Operational.evtx      216
0xad818e36cb60  \Windows\System32\en-US\ntdll.dll.mui   216
0xad818e36ce80  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MpCommu.dll      216
0xad818e36d330  \Users\Tammam\AppData\Local\ConnectedDevicesPlatform\f89bdb6d2a86b2aa\ActivitiesCache.db        216
0xad818e36d4c0  \$Directory     216
0xad818e36d650  \$Directory     216
0xad818e36dc90  \Windows\Fonts\StaticCache.dat  216
0xad818e36de20  \Windows\System32\Dism\FfuProvider.dll  216
0xad818e36e2d0  \Windows\SysWOW64\vm3dum_loader.dll     216
0xad818e36e460  \Windows\System32\httpapi.dll   216
0xad818e36e5f0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.ShellExperienceHost_10.0.19041.1949_neutral_neutral_cw5n1h2txyewy\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep   216
0xad818e36e910  \$Directory     216
0xad818e36f0e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_WindowsStore_8wekyb3d8bbwe!App        216
0xad818e36f400  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818e36f590  \$Directory     216
0xad818e36f720  \Windows\SystemResources\notepad.exe.mun        216
0xad818e36fbd0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e36fd60  \Windows\System32\radarrs.dll   216
0xad818e370080  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e3703a0  \$Directory     216
0xad818e370530  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e3709e0  \Users\Tammam\AppData\Local\Temp\c3912af058     216
0xad818e370e90          216
0xad818e3714d0  \Windows\System32\en-US\MMDevAPI.dll.mui        216
0xad818e3717f0  \Windows\System32\en-US\radarrs.dll.mui 216
0xad818e371980  \Windows\System32\en-US\ntdll.dll.mui   216
0xad818e371ca0  ￇﾝ       216
0xad818e372600  \Users\Tammam\AppData\Local\Microsoft\Windows\Caches\{3DA71D5A-20CC-432F-A115-DFE92379E91F}.3.ver0x0000000000000017.db  216
0xad818e372ab0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Recent\CustomDestinations\7e4dca80246863e3.customDestinations-ms        216
0xad818e372c40  \Windows\System32\en-GB\wer.dll.mui     216
0xad818e373410  \$Directory     216
0xad818e3735a0  \Windows\System32       216
0xad818e373a50  \ProgramData\Microsoft\Windows Defender\Scans\MpDiag.bin        216
0xad818e373d70  \Users\Tammam\AppData\Local\ConnectedDevicesPlatform\f89bdb6d2a86b2aa\ActivitiesCache.db-wal    216
0xad818e374220  \Windows\SysWOW64\RTWorkQ.dll   216
0xad818e374540  \$ConvertToNonresident  216
0xad818e3746d0  \Windows\System32\ieframe.dll   216
0xad818e3754e0  \Windows\SysWOW64\MMDevAPI.dll  216
0xad818e375800  \Users\Tammam\AppData\Local\Packages\Microsoft.SkypeApp_kzf8qxf38zg5c\Settings\settings.dat.LOG1        216
0xad818e375990  \Users\Tammam\AppData\Local\Packages\Microsoft.SkypeApp_kzf8qxf38zg5c\Settings\settings.dat.LOG2        216
0xad818e375b20          216
0xad818e375e40  \Windows\System32\hnetcfg.dll   216
0xad818e376160  \$Directory     216
0xad818e3762f0  \$Directory     216
0xad818e376480  \Windows\SysWOW64\mfplat.dll    216
0xad818e376930  \$ConvertToNonresident  216
0xad818e376ac0  \$Directory     216
0xad818e376c50  \Windows\System32\dlnashext.dll 216
0xad818e377100  \Users\Tammam\AppData\Local\ConnectedDevicesPlatform\f89bdb6d2a86b2aa\ActivitiesCache.db-shm    216
0xad818e377130  ￧ﾆﾈ￨ﾸﾷ￪ﾶﾁ￯﾿﾿￧ﾆﾈ￨ﾸﾷ￪ﾶﾁ￯﾿﾿  0
0xad818e377290  \$Directory     216
0xad818e377420  \Program Files\AccessData\FTK Imager\icudt57.dll        216
0xad818e3778d0  \Windows\System32\en-US\kernel32.dll.mui        216
0xad818e377a60  \Windows\System32\MP3DMOD.DLL   216
0xad818e377bf0  \$Directory     216
0xad818e3780a0  \Windows\System32\mshtml.dll    216
0xad818e378230  \Windows\System32\MicrosoftAccountTokenProvider.dll     216
0xad818e3783c0  \Windows\rescache\_merged\2973751251\3010387234.pri     216
0xad818e378550  \Windows\System32\wpdshext.dll  216
0xad818e3786e0  \Windows\System32\en-GB\datamap.0809.dat        216
0xad818e378870  \Windows\System32\imgutil.dll   216
0xad818e378eb0  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MpRtp.dll        216
0xad818e3791d0  \Windows\System32\NapiNSP.dll   216
0xad818e3794f0  \Windows\System32\netcfgx.dll   216
0xad818e379680  \$ConvertToNonresident  216
0xad818e3799a0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e379b30  \$ConvertToNonresident  216
0xad818e379cc0  \Windows\Registration\R000000000006.clb 216
0xad818e37a170  \$Directory     216
0xad818e37a490  \Windows        216
0xad818e37a7b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_SecHealthUI_cw5n1h2txyewy!SecHealthUI 216
0xad818e37b110  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818e37b2a0  \$Directory     216
0xad818e37b5c0  \$Directory     216
0xad818e37b750  \Windows\System32\jscript9.dll  216
0xad818e37b8e0  \Windows\SysWOW64\AcLayers.dll  216
0xad818e37bc00  \Windows\System32\Windows.Security.Integrity.dll        216
0xad818e37bd90  \Windows\System32\msacm32.drv   216
0xad818e37c0b0  \Windows\SysWOW64\mfperfhelper.dll      216
0xad818e37c240  \Windows\SystemApps\Microsoft.Windows.SecHealthUI_cw5n1h2txyewy\pris\resources.en-GB.pri        216
0xad818e37c3d0  \Windows\System32\imm32.dll     216
0xad818e37c560  \Windows\Downloaded Program Files\desktop.ini   216
0xad818e37c6f0  \Windows\Prefetch\DLLHOST.EXE-4B6CB38A.pf       216
0xad818e37c880  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818e37cba0  Kernel-ProductI 216
0xad818e37cd30  \$Directory     216
0xad818e37db40  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_WF_msc   216
0xad818e37dcd0  \Windows\System32\midimap.dll   216
0xad818e37de60  ￨ﾖﾳ￠ﾽﾭￒﾦ￩ﾶﾐ￪ﾀﾀ￣﾿ﾚ￠ﾴﾧￄﾀ￤ﾚﾐ￧ﾨﾾ￧ﾐﾀ￠ﾠﾀ￈ﾂ    216
0xad818e37e180  \Registry\Machine\System\CurrentControlSet\Control\Cryptography\Configuration   216
0xad818e37e310  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MsMpEng.exe      216
0xad818e37e4a0  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\Drivers\WdFilter.sys     216
0xad818e37e7c0  \Windows\System32\rundll32.exe  216
0xad818e37ee00  \Windows\SysWOW64\duser.dll     216
0xad818e37f2b0  \Windows\System32\en-GB\smartscreen.exe.mui     216
0xad818e37f5d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DashTrackerDatabase        216
0xad818e37fda0  ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ￐ﾠ￣ﾵﾰ￪ﾝﾰ￪ﾶﾁ    216
0xad818e380250  \$Directory     216
0xad818e3803e0  \$Directory     216
0xad818e380570  \Users\Tammam\AppData\Local\Packages\Microsoft.SkypeApp_kzf8qxf38zg5c\LocalState\slimcore-aria-cache.data       216
0xad818e380700  \Windows\System32\svchost.exe   216
0xad818e380d40  \ProgramData\Microsoft\Windows\AppRepository\Packages\MicrosoftWindows.Client.CBS_120.2212.4180.0_x64__cw5n1h2txyewy\ActivationStore.dat        216
0xad818e380ed0  \CMNotify       216
0xad818e3811f0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818e381ce0  \Windows\System32\en-GB\mshtml.dll.mui  216
0xad818e381e70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\com_electron_outline-client     216
0xad818e382320  r￥ﾽﾭ￧ﾉﾡ￦ﾅﾲ￥ﾁﾹ￧ﾉﾴ￤ﾔﾀ￧ﾑﾮ￧ﾥﾲ￧ﾑﾐr￦ﾹﾥ￧ﾉﾴ￥ﾁﾹ￧ﾉﾴ￧ﾈﾀ￦ﾱﾥ￧ﾑﾡ￧ﾙﾩ￥ﾍﾥ￧ﾉﾴ￤ﾈﾀ￦ﾥﾵ￦ﾑﾬ￦ﾕﾒ￦ﾥﾶ￦ﾥﾳ￦ﾹﾯ￧ﾑﾓr￥ﾍﾰ￧ﾉﾴ￤ﾐﾀ￦ﾥﾡ￧ﾥﾬ￧ﾕﾂ￦ﾱﾩ￤ﾹﾤ￦ﾵﾵ￦ﾕﾢ￥ﾍﾲ￧ﾉﾴ￦ﾄﾀ￦ﾍﾣ￧ﾍﾥ￥ﾍﾳ￧ﾉﾴ￦ﾐﾀ￦ﾵﾵ￧ﾥﾭ￧ﾑﾓr￦ﾅﾍ￦ﾕﾫ￧ﾕﾑ￧ﾉﾥ￥ﾍﾹ￧ﾉﾴ￦ﾰﾀ￧ﾑﾰr￧ﾍﾟ￧ﾉﾴ￤ﾰﾀ￧ﾍﾤ￧ﾉﾴ￧ﾜﾀ￧ﾑﾳr￥ﾉﾣ￤ﾹﾄ￧ﾑﾁ￧ﾉﾴ￧ﾈﾀ￥ﾉﾧ￤ﾹﾄ￧ﾑﾁ￧ﾉﾴ￦ﾌﾀ￧ﾑﾁ￧ﾉﾴ￦ﾌﾀ￦ﾹﾕ￧ﾉﾰ￧ﾑﾯ￦ﾍﾥ￦ﾕﾴ￤ﾅﾤ￧ﾑﾴr￦ﾝﾲ￦ﾹﾕ￧ﾉﾰ￧ﾑﾯ￦ﾍﾥ￦ﾕﾴ￤ﾅﾤ￧ﾑﾴr￦ﾕﾤ￤ﾅﾦ￧ﾑﾴr￦ﾥﾢ￦ﾑﾮ￦ﾹﾩ￤ﾅﾧ￧ﾑﾴr￦ﾝﾲ￧ﾑﾁ￧ﾉﾴ￦ﾌﾀ￧ﾕﾁ￦ﾡﾴ￧ﾑﾁ￧ﾉﾴ    216
0xad818e3824b0  \Windows\System32\en-GB\UIRibbon.dll.mui        216
0xad818e3827d0  \Users\Tammam\Music\desktop.ini 216
0xad818e382960  \Users\Tammam\Pictures\desktop.ini      216
0xad818e382af0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDelet 216
0xad818e382e10  \Users\Tammam\Videos\desktop.ini        216
0xad818e383130  \$Directory     216
0xad818e3832c0          216
0xad818e383450  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Shell_RunDialog       216
0xad818e383a90  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818e3840d0  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818e384260  \Windows\System32\PlayToDevice.dll      216
0xad818e3848a0  \Program Files\Common Files\System\en-GB\wab32res.dll.mui       216
0xad818e384bc0  \Windows\SysWOW64\mpr.dll       216
0xad818e384d50  \$Directory     216
0xad818e385200  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818e3856b0  \$Directory     216
0xad818e385840  \Windows\System32       216
0xad818e3859d0  \$Directory     216
0xad818e385cf0  \Windows\Registration\R000000000006.clb 216
0xad818e385e80  \Windows\SysWOW64\avrt.dll      216
0xad818e3861a0  \$Directory     216
0xad818e3864c0  \$ConvertToNonresident  216
0xad818e3867e0  \CMApi  216
0xad818e386970  \Windows\SystemResources\ExplorerFrame.dll.mun  216
0xad818e386b00  \$Directory     216
0xad818e386c90  \Windows\SysWOW64\esent.dll     216
0xad818e386e20  \Windows\System32\wshom.ocx     216
0xad818e387140  \$Directory     216
0xad818e387460  \Windows\System32\Windows.UI.AppDefaults.dll    216
0xad818e387780  \$Directory     216
0xad818e387aa0  \Windows\SysWOW64\mfc42.dll     216
0xad818e387dc0  \CMApi  216
0xad818e3880e0  \$Directory     216
0xad818e388270  \Windows\System32\imageres.dll  216
0xad818e388400  \Windows\System32\en-US\imageres.dll.mui        216
0xad818e388720  \$Directory     216
0xad818e3888b0  \$Directory     216
0xad818e388a40  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818e388bd0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Recent\AutomaticDestinations\5f7b5f1e01b83767.automaticDestinations-ms  216
0xad818e388ef0  \$Directory     216
0xad818e389530  \Windows\SysWOW64\d3d9.dll      216
0xad818e389850  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818e3899e0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Recent\AutomaticDestinations\d06c94537ecaee12.automaticDestinations-ms  216
0xad818e389b70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818e389d00  \Windows\System32\audiodg.exe   216
0xad818e38a660  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Shortcuts  216
0xad818e38ab10  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818e38b150  \$Directory     216
0xad818e38b2e0  \Users\Tammam\AppData\Roaming\006700e5a2ab05\clip64.dll 216
0xad818e38b920  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818e38bab0  \$Directory     216
0xad818e38c280  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\TiWorker.exe      216
0xad818e38c410  \$Directory     216
0xad818e38c5a0  \Windows\System32\en-GB\Windows.UI.Immersive.dll.mui    216
0xad818e38c8c0  \Windows\System32\config\systemprofile\AppData\Local\DataSharing\Storage\DSS.loglog     216
0xad818e38ca50  ￢ﾱﾔ￥ﾬﾠ￧ﾉﾃ￦ﾅﾥ￦ﾕﾴ￤ﾥﾤ￤ﾍﾮ￦ﾽﾬ￦ﾑﾵ￢ﾁﾝ￤ﾅﾄ￤ﾕﾔ￤ﾥﾔ￤ﾕﾍ￥ﾍﾛ￦ﾅﾴ￧ﾑﾲ￦ﾥﾔ￦ﾕﾭ￢ﾁﾝ￤ﾅﾄ￤ﾕﾔ￤ﾥﾔ￤ﾕﾍ￤ﾸﾠ￥ﾑﾏ￤ﾸﾠ￤ﾱﾕ￢ﾱﾌ￥ﾬﾠ￦ﾹﾅ￥ﾑﾤ￦ﾵﾩ￥ﾵﾥ￤ﾐﾠ￥ﾑﾁ￥ﾑﾅ￤ﾵﾉ￢ﾱﾅ       216
0xad818e38cbe0  \$Directory     216
0xad818e38cd70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818e38d090  \Windows\System32\Windows.Networking.HostName.dll       216
0xad818e38d540  \Windows\System32\UIRibbon.dll  216
0xad818e38d860  \Windows\System32\en-GB\dui70.dll.mui   216
0xad818e38d9f0  \Windows\servicing\Packages\Microsoft-Windows-Client-Features-Package02~31bf3856ad364e35~amd64~en-GB~10.0.19041.906.mum 216
0xad818e38dd10  \Windows\System32\AudioEng.dll  216
0xad818e38e1c0  \$Directory     216
0xad818e38ee40  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818e38f160  \Windows\System32\audiodg.exe   216
0xad818e38f2f0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818e38f7a0  \$Directory     216
0xad818e390100  \Program Files\WindowsApps\Microsoft.WindowsAlarms_10.1906.2182.0_x64__8wekyb3d8bbwe\microsoft.system.package.metadata\S-1-5-21-840593280-79856485-2990465700-1000-MergedResources-1.pri        216
0xad818e390290  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818e3905b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818e3908d0  \Windows\System32\config\systemprofile\AppData\Local\DataSharing\Storage\DSTokenDB2.jfm 216
0xad818e390a60  \$Directory     216
0xad818e390d80  \Windows\ImmersiveControlPanel\resources.pri    216
0xad818e3916e0  \$Directory     216
0xad818e391b90  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818e391eb0          216
0xad818e3921d0  \$Directory     216
0xad818e392360  \$Directory     216
0xad818e392680  \Windows\System32\en-GB\AppResolver.dll.mui     216
0xad818e3929a0          216
0xad818e393620  \$Directory     216
0xad818e3942a0  \$Directory     216
0xad818e3945c0  \Windows\SysWOW64\mssprxy.dll   216
0xad818e3953d0  \Windows\Prefetch\SYSTEMSETTINGS.EXE-BE0858C5.pf        216
0xad818e395560  \Windows\System32\config\systemprofile\AppData\Local\DataSharing\Storage\DSStmp.log     216
0xad818e3956f0  \Windows\System32\config\systemprofile\AppData\Local\DataSharing\Storage\DSTokenDB2.dat 216
0xad818e3961e0  \Windows\Fonts\segoeuisl.ttf    216
0xad818e396500  ￦ﾵﾘￎﾑ￨ﾃﾴￍﾷ￦ﾶﾎ￦ﾗﾁ￧ﾩﾊ￨ﾠﾃ￩ﾁﾀￂﾻ￨ﾣﾠ￡ﾔﾀ￨ﾀﾀ;￧ﾔﾀￎﾑ￨ﾉﾔￍﾷ￦ﾶﾌ￦ﾗﾃ￧ﾮﾪ￨ﾠﾃ￨﾿ﾠￂﾻ￣ﾰﾠ￨ﾠﾁￃﾸ￨ﾎﾬￍﾷ￦ﾶﾊ      216
0xad818e396690          216
0xad818e3969b0  \$Directory     216
0xad818e396b40  \Windows\System32\Dism\en-US\FfuProvider.dll.mui        216
0xad818e396e60  \Windows\SysWOW64\wer.dll       216
0xad818e397630  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\ThumbCacheToDelet        216
0xad818e397950  \Windows\System32\svchost.exe   216
0xad818e397ae0  \Windows\System32\en-GB\searchfolder.dll.mui    216
0xad818e3993e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818e399570  \Windows\System32       216
0xad818e399700  \Windows\System32\en-US\windows.applicationmodel.datatransfer.dll.mui   216
0xad818e399bb0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\com_electron_outline-client     216
0xad818e399ed0  \$Directory     216
0xad818e39a830  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818e39a9c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818e39ab50  \$Directory     216
0xad818e39b640  \Windows\System32\swprv.dll     216
0xad818e39baf0  \$Directory     216
0xad818e39bc80  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818e39be10  \Users\Tammam\AppData\Local\Packages\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\Settings\settings.dat    216
0xad818e39c450  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818e39c770  \$Directory     216
0xad818e39ca90  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818e39cdb0  \$Directory     216
0xad818e39d0d0  \$Directory     216
0xad818e39d580  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_notepad_exe      216
0xad818e39dbc0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e39dd50  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818e39e390  \MmThread       216
0xad818e39e6b0  \lsass  216
0xad818e39f7e0  \$Directory     216
0xad818e39f970  \Windows\System32\DDORes.dll    216
0xad818e3a0140  \Windows\System32\en-GB\twinui.dll.mui  216
0xad818e3a0460  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818e3a0780  \Windows\System32       216
0xad818e3a0c30  \Windows\System32\devrtl.dll    216
0xad818e3a1a40  \Windows\System32\newdev.dll    216
0xad818e3a1d60  \$Directory     216
0xad818e3a2080  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.ContentDeliveryManager_cw5n1h2txyewy\AC\Microsoft\CryptnetUrlCache\MetaData      216
0xad818e3a2210  \Windows\SysWOW64\devobj.dll    216
0xad818e3a26c0  \Windows\System32\en-GB\newdev.dll.mui  216
0xad818e3a3b10  \$Directory     216
0xad818e484500  \Windows\System32\en-GB\ShutdownUX.dll.mui      216
0xad818e484690  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad818e4849b0  \Windows\SysWOW64\srvcli.dll    216
0xad818e485180  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Web Data-journal   216
0xad818e4854a0  \Windows\System32\shutdownux.dll        216
0xad818e485630  \Windows\System32\SettingsHandlers_AppControl.dll       216
0xad818e4857c0  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.A0   216
0xad818e485950  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.7C   216
0xad818e485ae0  ￦ﾴﾨ￠ﾲﾇ￫ﾺﾅ￯﾿﾿EM\Cￃﾀ     216
0xad818e485e00  \$Directory     216
0xad818e486a80  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\ThumbCacheToDelet        216
0xad818e486da0  ￣ﾁﾰ￥ﾯﾗ￧﾿ﾺ  216
0xad818e4870c0  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.79   216
0xad818e487570  ￧ﾺﾈ￠ﾩﾖ￫ﾺﾅ￯﾿﾿istrￃﾀ     216
0xad818e487700  \Windows\System32\avifil32.dll  216
0xad818e487890  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Session Storage\LOCK       216
0xad818e487a20  \Windows\System32\ContactApis.dll       216
0xad818e487bb0  \LOCAL\mojo.5328.968.10173715270504549740       216
0xad818e4881f0  \Windows\System32\RstrtMgr.dll  216
0xad818e488510  \Windows\System32\dmwappushsvc.dll      216
0xad818e4886a0  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818e488830  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.A0   216
0xad818e4889c0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e488b50  \Windows\System32\en-GB\user32.dll.mui  216
0xad818e489320  \Windows\System32\prntvpt.dll   216
0xad818e4894b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818e489640  \Windows\System32       216
0xad818e489960  \CMApi  216
0xad818e489e10  \Windows\System32\en-US\netmsg.dll.mui  216
0xad818e48a130  \Windows\System32\Dism\en-US\WimProvider.dll.mui        216
0xad818e48a160  ￪ﾆﾸ￨ﾹﾈ￪ﾶﾁ￯﾿﾿￪ﾆﾸ￨ﾹﾈ￪ﾶﾁ￯﾿﾿  0
0xad818e48a2c0  \Windows\System32\msvfw32.dll   216
0xad818e48a450  \Windows\SysWOW64\sfc.dll       216
0xad818e48a5e0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\ThumbCacheToDelet        216
0xad818e48ac20  \Windows\System32       216
0xad818e48adb0  \LOCAL\mojo.5328.968.4808269077389063161        216
0xad818e48b0d0  \LOCAL\mojo.5328.968.4808269077389063161        216
0xad818e48b3f0  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818e48b710  \$Directory     216
0xad818e48ba30  \$Directory     216
0xad818e48bee0  \CMApi  216
0xad818e48c390  \LOCAL\mojo.5328.968.10173715270504549740       216
0xad818e48c520  \Windows\System32\Dism\en-US\DismProv.dll.mui   216
0xad818e48c6b0  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MsMpEng.exe      216
0xad818e48c9d0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e48ccf0  \$Directory     216
0xad818e48d1a0  \CMApi  216
0xad818e48d7e0  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.7E   216
0xad818e48de20  \LOCAL\mojo.5328.5452.802782437233703104        216
0xad818e48e140  \LOCAL\mojo.5328.5452.802782437233703104        216
0xad818e48e2d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818e48e460          216
0xad818e48e5f0  \$Directory     216
0xad818e48e780          216
0xad818e48eaa0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818e48f0e0  \$Directory     216
0xad818e48f400  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818e48f8b0  SessionGUID     216
0xad818e48fa40  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818e48fd60  \Windows\System32\SpeechPal.dll 216
0xad818e48fef0          216
0xad818e4903a0  \Windows\System32\CapabilityAccessManagerClient.dll     216
0xad818e490e90  \$ConvertToNonresident  216
0xad818e4911b0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818e491340  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_200_percent.pak    216
0xad818e491980  \LOCAL\mojo.5328.5452.12408025376107559900      216
0xad818e491ca0  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.80   216
0xad818e491e30  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.7E   216
0xad818e4922e0  \Windows\System32\rdpcorets.dll 216
0xad818e493280  \LOCAL\mojo.5328.5452.12408025376107559900      216
0xad818e493410  \Windows\System32\loadperf.dll  216
0xad818e4938c0  \Windows\System32\MP4SDECD.DLL  216
0xad818e493d70  \$Directory     216
0xad818e4946d0  \Windows\System32\COLORCNV.DLL  216
0xad818e494860  ￈ﾌMS5415~1.MAN   216
0xad818e4949f0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDele  216
0xad818e494d10  \Windows\System32\imapi2fs.dll  216
0xad818e495800  \$Directory     216
0xad818e495990  \Windows\System32\lsmproxy.dll  216
0xad818e495b20  \Windows\System32\filemgmt.dll  216
0xad818e4967a0  \Windows\System32\certprop.dll  216
0xad818e496930  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\RtmMediaManager.dll 216
0xad818e496ac0  \Windows\System32\mycomput.dll  216
0xad818e497740  \Windows\Fonts\StaticCache.dat  216
0xad818e497a60  \$Directory     216
0xad818e4986e0  \Windows\System32\ContactActivation.dll 216
0xad818e498870  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818e498b90  \Windows\System32\en-US\wbiosrvc.dll.mui        216
0xad818e498eb0  \Windows\Registration\R000000000006.clb 216
0xad818e4994f0  \$Directory     216
0xad818e499680  \Windows\System32\en-US\msvfw32.dll.mui 216
0xad818e4999a0  \$Directory     216
0xad818e49a300  \CMApi  216
0xad818e49a490  \ProgramData\Microsoft\Windows Defender\Scans\mpcache-06DB9886AB8B689105FDFC5E2094335DD4F16B4D.bin.DB   216
0xad818e49b110  \$Directory     216
0xad818e49c240  ￨ﾤﾖ￯ﾡﾅ￥ﾖﾍ￪ﾇﾸ￪ﾴﾼ￧ﾜﾷ￤ﾶﾍ￨ﾧﾴ￯ﾑﾅ￢ﾋﾨￜﾒ￨ﾐﾀ￧ﾓﾛ￨ﾬﾕ￡ﾡﾎ￣ﾦﾃ￧ﾔﾁ￮ﾠﾍ￨ﾓﾝ￨ﾭﾐ￮ﾣﾎ￡ﾸﾦ￤ﾶﾋ￥ﾻﾼ￬ﾴﾳ￮ﾡﾛ￫ﾣﾴ￬ﾏﾉ￮ﾢﾡ￣ﾝﾤ￣ﾍﾷ￥ﾏﾉ￥ﾝﾖ￤ﾂﾋ￨ﾔﾔ￧ﾓﾀ￨ﾬﾲ￨ﾬﾘ￨ﾏﾹ￡ﾣ﾿￢ﾍﾽ￡ﾗ﾿￥ﾌﾼ￧ﾜﾸ￨ﾭﾓￜﾌ￨ﾭﾑ￨ﾬﾁ￤ﾱﾰ￬ﾺﾋ￡ﾗ﾿￫ﾋﾠ￧ﾜﾷ￭ﾛ﾿￬ﾢﾋ￬ﾞﾃ￨ﾔﾄ￧ﾧﾉ￥﾿ﾘ￨ﾭﾞ￥ﾯﾁ￨ﾯﾃ￮ﾯﾙ￨ﾯﾌ￥ﾗ﾿￮ﾲﾋ￥ﾙﾑ￣ﾖﾋ￦ﾓﾨ￧ﾜﾷ￧ﾛ﾿￨ﾴﾜ￡ﾑﾎ￧ﾗ﾿￮ﾠﾈ)    216
0xad818e49cec0  \$Directory     216
0xad818e49d370  \Windows\System32\Windows.System.Profile.SystemId.dll   216
0xad818e49d690  \Windows\System32\Windows.System.Profile.HardwareId.dll 216
0xad818e49db40  \Windows\SystemApps\ShellExperienceHost_cw5n1h2txyewy\resources.pri     216
0xad818e49e180  \$Directory     216
0xad818e49eae0  \Windows\System32\SensorsApi.dll        216
0xad818e49ee00  \Windows\System32\wbem\wbemdisp.dll     216
0xad818e49f5d0  \Windows\Fonts\segoeui.ttf      216
0xad818e49f760  \Windows\SystemApps\ShellExperienceHost_cw5n1h2txyewy\Windows.UI.ActionCenter.dll       216
0xad818e4a0250  \$Directory     216
0xad818e4a0700  \$Directory     216
0xad818e4a0890  \Windows\System32\wercplsupport.dll     216
0xad818e4a11f0  \Windows\System32\PlayToManager.dll     216
0xad818e4a2320  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\ssScreenVVS2.dll    216
0xad818e4a24b0  \Windows\System32\PortableDeviceClassExtension.dll      216
0xad818e4a3a90  \$Directory     216
0xad818e4a4580  \$Directory     216
0xad818e4a5390  \Windows\System32\Windows.Internal.ShellCommon.Broker.dll       216
0xad818e4a59d0  \$Directory     216
0xad818e4a5cf0  \$Directory     216
0xad818e4a6330  \$Directory     216
0xad818e4a6650  \$Directory     216
0xad818e4a7aa0  \$Directory     216
0xad818e4a8270  \$Directory     216
0xad818e4a8400  \ProgramData\Microsoft\Windows Defender\Scans\mpenginedb.db     216
0xad818e4a8d60  \$Directory     216
0xad818e4a8ef0  \ProgramData\Microsoft\Windows Defender\Scans\mpenginedb.db     216
0xad818e4a93a0  \ProgramData\Microsoft\Windows Defender\Scans\mpenginedb.db-wal 216
0xad818e4a9850  \ProgramData\Microsoft\Windows Defender\Scans\mpenginedb.db-shm 216
0xad818e4aa340  \$Directory     216
0xad818e4aae30  \LOCAL\mojo.5328.5452.7493133835496347986       216
0xad818e4ac280  \$Directory     216
0xad818e4ac730  \$Directory     216
0xad818e4ac8c0  \$Directory     216
0xad818e4acd70  \LOCAL\mojo.5328.5452.13715698613574701588      216
0xad818e4ad090  \$Directory     216
0xad818e4ad220  \LOCAL\mojo.5328.5452.2660268585426434039       216
0xad818e4ad3b0  \LOCAL\mojo.5328.5452.14977757654772893925      216
0xad818e4ad540  \LOCAL\mojo.5328.5452.7493133835496347986       216
0xad818e4ad6d0  \AsyncSelectHlp 216
0xad818e4ad860  \LOCAL\mojo.5328.5452.15735251068455024457      216
0xad818e4ad9f0  \LOCAL\mojo.5328.5452.3850825954687423784       216
0xad818e4adb80  \LOCAL\mojo.5328.5452.6145350715293099392       216
0xad818e4add10  \LOCAL\mojo.5328.5452.15735251068455024457      216
0xad818e4adea0  \LOCAL\mojo.5328.5452.13715698613574701588      216
0xad818e4ae1c0  \LOCAL\mojo.5328.5452.3850825954687423784       216
0xad818e4ae4e0  \LOCAL\mojo.5328.5452.6145350715293099392       216
0xad818e4ae800  \LOCAL\mojo.5328.5452.7266508383242807999       216
0xad818e4aeb20  \Windows\System32\en-GB\StartTileData.dll.mui   216
0xad818e4aecb0  \LOCAL\mojo.5328.5452.14977757654772893925      216
0xad818e4af160  \LOCAL\mojo.5328.5452.2660268585426434039       216
0xad818e4af2f0  \CMNotify       216
0xad818e4af930  \LOCAL\mojo.5328.5452.7266508383242807999       216
0xad818e4afac0  \AsyncConnectHlp        216
0xad818e4b0290  \Windows\System32\hgcpl.dll     216
0xad818e4b05b0  \$Directory     216
0xad818e4b10a0  \Windows\SysWOW64\UIAutomationCore.dll  216
0xad818e4b1550  \Program Files (x86)\Outline\Newtonsoft.Json.dll        216
0xad818e4b1870  \Windows\SysWOW64\DWrite.dll    216
0xad818e4b1d20  \Windows\SysWOW64\msimg32.dll   216
0xad818e4b29a0  \Windows\SysWOW64\winspool.drv  216
0xad818e4b3ad0  \Windows\System32\ieframe.dll   216
0xad818e4b3c60  \Windows\System32\en-GB\ieframe.dll.mui 216
0xad818e4b3df0  \Windows\System32\en-GB\urlmon.dll.mui  216
0xad818e4b45c0  \Windows\System32\stdole2.tlb   216
0xad818e4b48e0  \Windows\System32\en-GB\mshtml.dll.mui  216
0xad818e4b5880  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDelet 216
0xad818e4b5d30  \CMNotify       216
0xad818e4b61e0  \Windows\System32\WinBioPlugIns\FaceBootstrapAdapter.dll        216
0xad818e4b6690  \CMNotify       216
0xad818e4b6e60  \$Directory     216
0xad818e4b7180  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDele  216
0xad818e4b71b0  ￧ﾈﾈ￨ﾹﾋ￪ﾶﾁ￯﾿﾿￧ﾈﾈ￨ﾹﾋ￪ﾶﾁ￯﾿﾿  0
0xad818e4b7ae0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\IconCacheToDele  216
0xad818e4b7c70  \CMNotify       216
0xad818e4b7e00  \Windows\System32\msls31.dll    216
0xad818e4b8120  \$Directory     216
0xad818e4b8da0  \CMNotify       216
0xad818e4b9700  \$Directory     216
0xad818e4b9bb0  \Windows\SysWOW64\DataExchange.dll      216
0xad818e4b9d40  \Windows\SysWOW64\coloradapterclient.dll        216
0xad818e4b9ed0  \Windows\SysWOW64\dcomp.dll     216
0xad818e4bab50  \Windows\SysWOW64\mscms.dll     216
0xad818e4bb960  \$Directory     216
0xad818e4bc2c0  \$Directory     216
0xad818e4bca90  \$Directory     216
0xad818e4be840  \Windows\SysWOW64\Windows.Globalization.dll     216
0xad818e4bf970  \Windows\System32\en-GB\user32.dll.mui  216
0xad818e4c05f0  \$Directory     216
0xad818e4c0c30  \Windows\SysWOW64\Windows.Media.dll     216
0xad818e4c10e0  \Program Files\WindowsApps\Microsoft.WindowsCalculator_10.1906.55.0_x64__8wekyb3d8bbwe\microsoft.system.package.metadata\S-1-5-21-840593280-79856485-2990465700-1000-MergedResources-1.pri      216
0xad818e4c1270  \Program Files\WindowsApps\Microsoft.WindowsCalculator_10.1906.55.0_x64__8wekyb3d8bbwe\resources.pri    216
0xad818e4c1400  \Program Files\WindowsApps\Microsoft.WindowsFeedbackHub_1.1907.3152.0_neutral_split.scale-100_8wekyb3d8bbwe\resources.pri       216
0xad818e4c1590  \$Directory     216
0xad818e4c1720  \$Directory     216
0xad818e4c1bd0  \Program Files\WindowsApps\Microsoft.Microsoft3DViewer_6.1908.2042.0_x64__8wekyb3d8bbwe\resources.pri   216
0xad818e4c1ef0  \Windows\SysWOW64\twinapi.dll   216
0xad818e4c29e0  \Windows\System32\normnfc.nls   216
0xad818e4c31b0  \Program Files\WindowsApps\Microsoft.WindowsFeedbackHub_1.1907.3152.0_neutral_split.scale-100_8wekyb3d8bbwe\Assets\InsiderHubAppList.scale-100.png      216
0xad818e4c34d0  \$Directory     216
0xad818e4c37f0  \Program Files\WindowsApps\Microsoft.ZuneMusic_10.19071.19011.0_neutral_split.scale-100_8wekyb3d8bbwe\resources.pri     216
0xad818e4c3ca0  \$Directory     216
0xad818ef02690  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\edb.log  216
0xad818ef02e60  \Windows\System32\en-GB\newdev.dll.mui  216
0xad818ef042b0  \Users\Tammam\Desktop   216
0xad818ef04c10  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy   216
0xad818ef053e0  ￣ﾏﾨ￡ﾉﾌ￫ﾺﾅ￯﾿﾿  216
0xad818ef05700  \Program Files (x86)\Outline\smartdnsblock.exe  216
0xad818ef05bb0          216
0xad818ef05d40  \Windows\servicing\Packages\Microsoft-Windows-SecureStartup-Subsystem-WOW64-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum       216
0xad818ef07640  \$Directory     216
0xad818ef07e10  \Program Files\AccessData\FTK Imager\LMS.dll    216
0xad818ef08900  \ProgramData\Microsoft\Windows\AppRepository\Packages\MicrosoftWindows.Client.CBS_120.2212.4180.0_x64__cw5n1h2txyewy\ActivationStore.dat.LOG1   216
0xad818ef08a90  \$Directory     216
0xad818ef08c20  \ProgramData\Microsoft\Windows\AppRepository\Packages\MicrosoftWindows.Client.CBS_120.2212.4180.0_x64__cw5n1h2txyewy\ActivationStore.dat.LOG2   216
0xad818ef090d0  \Windows\System32\msimg32.dll   216
0xad818ef098a0  \Users\Tammam\AppData\Local\Microsoft\Internet Explorer\CacheStorage\edb.loglog 216
0xad818ef09a30  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818ef0b1a0  \ProgramData\Microsoft\Windows\AppRepository\Packages\MicrosoftWindows.Client.CBS_120.2212.4180.0_x64__cw5n1h2txyewy\ActivationStore.dat        216
0xad818ef0b4c0  \$Directory     216
0xad818ef0b970  \Windows\System32\en-US\rundll32.exe.mui        216
0xad818ef0bc90  \$Directory     216
0xad818ef0c460  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\IndexedDB.edb    216
0xad818ef0c910  \Windows\SysWOW64\rundll32.exe  216
0xad818ef0caa0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\IndexedDB.jfm    216
0xad818ef0d400  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Shortcuts-journal  216
0xad818ef0da40  \Dev\Query      216
0xad818ef0e3a0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\edb.log  216
0xad818ef0e6c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\IndexedDB.edb    216
0xad818ef0e850  \Windows\SysWOW64\rundll32.exe  216
0xad818ef0fca0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\icudtl.dat        216
0xad818ef10150  \MsFteWds       216
0xad818ef10600          216
0xad818ef10790  \$Directory     216
0xad818ef11410  \LOCAL\mojo.5328.968.15801741051542822142       216
0xad818ef11d70  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_dfrgui_exe       216
0xad818ef126d0  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818ef12b80  \LOCAL\mojo.5328.968.15801741051542822142       216
0xad818ef12d10  \$Directory     216
0xad818ef12ea0  \Windows\System32\ulib.dll      216
0xad818ef13cb0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_dfrgui_exe       216
0xad818ef13e40  \Windows\System32\MicrosoftAccountWAMExtension.dll      216
0xad818ef14160  \$Directory     216
0xad818ef14480  \$Directory     216
0xad818ef14610  \$Directory     216
0xad818ef14ac0  \$Directory     216
0xad818ef15d80  \Program Files\Common Files\microsoft shared\ink\tiptsf.dll     216
0xad818ef16230  \$Directory     216
0xad818ef16550  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818ef171d0  \$Directory     216
0xad818ef174f0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818ef17810  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818ef18170  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_200_percent.pak    216
0xad818ef18490  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\icudtl.dat        216
0xad818ef18620  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818ef187b0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818ef18940  \Windows\System32\Unistore.dll  216
0xad818ef18ad0  \$Directory     216
0xad818ef18c60  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818ef198e0  \$Directory     216
0xad818ef19d90  \Windows\Registration\R000000000006.clb 216
0xad818ef1a0b0  \Users\Tammam\AppData\Local\Temp\c3912af058\oneetx.exe  216
0xad818ef1a560  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\resources.pak     216
0xad818ef1a880  \Windows\System32       216
0xad818ef1aba0  \Windows\System32\cryptui.dll   216
0xad818ef1b1e0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_RemoteDesktop 216
0xad818ef1b500  \Windows\SysWOW64\linkinfo.dll  216
0xad818ef1bb40  \$Directory     216
0xad818ef1c180  \$Directory     216
0xad818ef1c4a0  \Users\Tammam\AppData\Local\Comms\UnistoreDB\USS.jtx    216
0xad818ef1c7c0  \$Directory     216
0xad818ef1c950  \Users\Tammam\AppData\Local\Comms\UnistoreDB\store.jfm  216
0xad818ef1d120  \$Directory     216
0xad818ef1d8f0  \Windows\Fonts\verdanab.ttf     216
0xad818ef1fb50  \$Directory     216
0xad818ef201c0  ￈ﾘ￨ﾻﾲ￪ﾶﾁ￯﾿﾿￈ﾘ￨ﾻﾲ￪ﾶﾁ￯﾿﾿    0
0xad818ef204b0  \$Directory     216
0xad818ef20e10  \$Directory     216
0xad818ef21130  \Windows\SysWOW64\edputil.dll   216
0xad818ef21770  \$Directory     216
0xad818ef21db0  \$Directory     216
0xad818ef223f0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\v8_context_snapshot.bin   216
0xad818ef22710  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_100_percent.pak    216
0xad818ef23390  \$Directory     216
0xad818ef23520  \$Directory     216
0xad818ef236b0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\msedge_200_percent.pak    216
0xad818ef239d0  \Windows\SysWOW64\netutils.dll  216
0xad818ef23b60  \Windows\System32\sxshared.dll  216
0xad818ef23cf0  \$Directory     216
0xad818ef25780  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\Locales\en-GB.pak 216
0xad818ef25c30  \Windows\System32\LocationFrameworkInternalPS.dll       216
0xad818ef25dc0  \Windows\System32\ifsutil.dll   216
0xad818ef260e0  \$Directory     216
0xad818ef26720  \Users\Tammam\AppData\Local\ConnectedDevicesPlatform\f89bdb6d2a86b2aa\ActivitiesCache.db-shm    216
0xad818ef268b0  \$Directory     216
0xad818ef26a40  \$Directory     216
0xad818ef26ef0  \Windows\servicing\Packages\Microsoft-Windows-SearchEngine-Client-Package-onecoreuap-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum      216
0xad818ef276c0  \Windows\System32\LicenseManager.dll    216
0xad818ef27b70  \$Directory     216
0xad818ef27e90  \$Directory     216
0xad818ef284d0  \$Directory     216
0xad818ef28ca0  \$Directory     216
0xad818ef29600  ￤ﾵﾸ￦ﾄﾫ￣ﾀﾏ￣ﾻﾀ￣ﾙﾣ￣ﾜﾹ￦ﾑﾡ￯﾿ﾽ￣ﾠﾂ￡﾿ﾠ￦ﾔﾱ￣ﾁﾦ￪ﾡﾣ￦ﾄﾆ￦ﾆﾴ￣ﾐﾈ￢ﾢﾹ￤ﾴﾐ1￤ﾈﾄ￫ﾢﾂ￦ﾄﾛ￣ﾌﾱ￧ﾥﾸ￤ﾐﾩ￣ﾌﾃ￦ﾅﾀ￣ﾠﾅ￣ﾈﾵ￠ﾦﾘ￡ﾪﾖ￠ﾹﾐ￧ﾛﾢ￣ﾜﾶ￣ﾥﾡ￦ﾕﾥ￦ﾌﾶ￤ﾳﾈ￨ﾄﾠ￨ﾁﾀￜﾩ￣ﾐﾳ￤ﾐﾑ￦ﾐﾁ￠ﾰﾑ￣ﾌﾳ￦ﾅﾣ￡ﾋﾺ￣ﾀﾵ￣ﾌﾷ￡ﾅﾀ￯﾿ﾽ￣ﾑﾚ￦ﾙﾵ￝ﾹd￤ﾀﾃ￦ﾔﾀ￦ﾝﾲ￣ﾕﾪ￣ﾐﾸ￥ﾫﾺ￠ﾻﾺ￧ﾀﾴ￣ﾤﾇ￦ﾝﾸ￦ﾵﾷ￧ﾥﾥ       216
0xad818ef2a410  \$Directory     216
0xad818ef2a730  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50\resources.pak     216
0xad818ef2b090  \$Directory     216
0xad818ef2b9f0  \$Directory     216
0xad818ef2bb80  \Windows\System32\bidispl.dll   216
0xad818ef2c350  \$Directory     216
0xad818ef2cb20  \Windows\System32\FXSRESM.dll   216
0xad818ef2ce40  \$Directory     216
0xad818ef2d2f0  \$Directory     216
0xad818ef2d930  \$Directory     216
0xad818ef2dde0  \$Directory     216
0xad818ef2e290  \$Directory     216
0xad818ef2e8d0  \$Directory     216
0xad818ef2f870  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-shm    216
0xad818ef30360  \SwDevice       216
0xad818ef30680  \Windows\System32\spool\V4Dirs\84667324-9C5D-4559-BF83-93DDBC1589CD\5b120a24.BUD        216
0xad818ef30e50  \$Directory     216
0xad818ef31300  \Users\Tammam\AppData\Local\Temp\c3912af058     216
0xad818ef31490  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818ef31620  \$Directory     216
0xad818ef31c60  \Windows\System32\PrinterCleanupTask.dll        216
0xad818ef32110  \$Directory     216
0xad818ef325c0  \$Directory     216
0xad818ef32d90  \Windows        216
0xad818ef33240  \$Directory     216
0xad818ef333d0  \$Directory     216
0xad818ef33560  \Windows\System32\en-US\wbiosrvc.dll.mui        216
0xad818ef33d30  \Windows\System32\mfasfsrcsnk.dll       216
0xad818ef34370  \Windows\System32\wdmaud.drv    216
0xad818ef34e60  \Windows\WinSxS\amd64_microsoft.windows.gdiplus_6595b64144ccf1df_1.1.19041.2006_none_919e9136cc8d4791   216
0xad818ef35c70  \Windows\System32\en-GB\duser.dll.mui   216
0xad818ef35e00  \Windows\System32\defragsvc.dll 216
0xad818ef362b0  \CMApi  216
0xad818ef365d0  \Windows\System32\provsvc.dll   216
0xad818ef368f0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818ef36a80  \Windows\System32\en-US\wdmaud.drv.mui  216
0xad818ef36c10  \$Directory     216
0xad818ef3b0d0  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818ef3c390  \Windows\servicing\Packages\Microsoft-Client-License-Platform-Device-Licensing-Service-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1865.mum 216
0xad818ef3c840  \Windows\servicing\Packages\Microsoft-Windows-Client-Desktop-Required-Package0110~31bf3856ad364e35~amd64~en-GB~10.0.19041.1889.mum      216
0xad818ef3c9d0  \Windows\servicing\Packages\Microsoft-Windows-TerminalServices-AppServerClient-Opt-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum        216
0xad818ef3e460  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818ef3e780  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818ef3e910  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818ef3eaa0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818ef3ec30  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818ef3edc0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\windows_immersivecontrolpanel_cw5n1h2txyewy!microsoft_windows_immersivecontrolpanel     216
0xad818ef3f8b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_WindowsCalculator_8wekyb3d8bbwe!App   216
0xad818ef3fbd0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\com_electron_outline-client     216
0xad818ef3fd60  \Windows\System32       216
0xad818ef40210  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818ef406c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818f648530  \Users\Tammam\AppData\Local\Temp\ad_driver.10.sys       216
0xad818f648810  \Users\Tammam\AppData\Local\Temp\ad_driver.sys  216
0xad818f80ba30  \Windows\System32\LogFiles\WMI\RtBackup\EtwRTDefenderApiLogger.etl      216
0xad818f80fae0  \$PrepareToShrinkFileSize       216
0xad818f8841e0  \$Directory     216
0xad818f884370  \Windows\Fonts\segoeuil.ttf     216
0xad818f884690  \Windows\SystemResources\Chakra.dll.mun 216
0xad818f8849b0  \Windows\System32\en-US\Geolocation.dll.mui     216
0xad818f884cd0          216
0xad818f8854a0  ￣ﾢﾈ￡ﾆﾬ￫ﾺﾅ￯﾿﾿￭ﾚﾰ￠ﾴﾧ￫ﾺﾅ￯﾿﾿￣ﾢﾠ￡ﾆﾬ￫ﾺﾅ￯﾿﾿￣ﾢﾠ￡ﾆﾬ￫ﾺﾅ￯﾿﾿        216
0xad818f885950  ￬ﾞﾨ￫ﾺﾅ￯﾿﾿￭ﾋﾰ￠ﾴﾧ￫ﾺﾅ￯﾿﾿     216
0xad818f885e00          216
0xad818f8862b0  \Windows\Microsoft.NET\Framework\v4.0.30319\clr.dll     216
0xad818f8865d0  \Windows\SysWOW64\vcruntime140_clr0400.dll      216
0xad818f886760  ￯ﾤﾀ￧ﾈﾇe￡ﾈﾘR￟﾿￯ﾠﾀￔﾑ￯﾿ﾽ￧ﾐﾁ￦ﾕﾩ￯ﾽﾳ￩ﾀﾅ￣ﾬﾘ￬ﾾﾫ￯ﾥﾻ￯ﾼﾍ￫ﾸﾋ￢ﾶﾐ   216
0xad818f886c10  \Windows\SysWOW64\ucrtbase_clr0400.dll  216
0xad818f8870c0  \Windows\SysWOW64\netmsg.dll    216
0xad818f8873e0  \LOCAL\mojo.5328.5452.5703955029399248833       216
0xad818f887a20  \Program Files (x86)\Outline\OutlineService.exe 216
0xad818f887ed0  ￨ﾂﾃￛﾾ￝ﾹ￪ﾁﾰ￩ﾈﾄ￧ﾝﾀ￝﾿￪ﾺﾛ￦ﾊﾖ￥ﾜﾀￅ﾿￭ﾁﾀ￯ﾾﾉ￡ﾀﾈ￧ﾽﾶ￐ﾁ￪ﾺﾘ￦ﾊﾓ￥ﾠﾀￅ﾿￨ﾁﾰￅ﾿￫ﾁﾔ￠ﾩ﾿￪ﾺﾕ￦ﾊﾜ￬ﾀﾀ￨ﾊﾈ￥ﾤﾂ￩ﾀﾀL￣ﾁﾏ￢ﾀﾃ￠ﾫﾐIG￡ﾁﾈ￥ﾌﾈￖﾀe￮ﾁﾟ￥ﾈﾆ       216
0xad818f8881f0  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\Microsoft.Graphics.Canvas.dll       216
0xad818f888380  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818f888510  \$Directory     216
0xad818f8886a0  ￕﾰ￣ﾑﾾ￦ﾟﾠ￣ﾷﾝ￡ﾟ﾿￡ﾁﾒ￪ﾻﾡ￦ﾋﾨ￣ﾐﾠ￡ﾍ﾿￠ﾨﾏ￝ﾻ￪ﾻﾾ￦ﾋﾵ￧ﾘﾀ￝﾿￪ﾃﾰ￠ﾵ﾿￭ﾁﾄ￠ﾲﾐ￤ﾁﾤ￧ﾽﾻ￯ﾬﾇ￯ﾚﾮbw￠ﾩ﾿Oￚﾽ￯ﾒﾘￋﾻ￪ﾻﾸ￦ﾋﾳ￧ﾠﾀￋﾻￃﾙ￮ﾽﾠ￡ﾫ﾿￯ﾅﾀ￢ﾳ﾿￯ﾗﾴ       216
0xad818f8889c0  \Windows\System32\shacct.dll    216
0xad818f889640  \$Directory     216
0xad818f8897d0  \LOCAL\mojo.5328.5452.5703955029399248833       216
0xad818f889c80  \LOCAL\mojo.5328.5452.16199535016049581842      216
0xad818f889e10  ￧ﾌﾅ￡ﾩﾀ￬ﾡﾮ￩ﾬﾐ￯ﾤﾁ1￠ﾼﾀ￯ﾪﾮb￧ﾥﾻ￤ﾰﾥ￤ﾔﾀ￣ﾟﾀ￡ﾡﾁ￤ﾤﾒ￣ﾍﾘ￩ﾑﾎￄﾥ￥ﾢﾫ￤ﾼﾧ￣ﾊﾸ￣ﾡﾉ￥ﾤﾔￆﾃ*￪ﾸﾌ￦ﾈﾇ￧ﾰﾀ￧ﾼﾀ￠ﾠﾓ￯ﾘﾕ￝ﾻ￪ﾸﾉ￡ﾒﾀ￧ﾭﾽ￯ﾤﾇ￭ﾀﾠ￧ﾾﾢ￥ﾐﾊ￧ﾾﾐ￘ﾺￊﾮ  216
0xad818f88a770  \Windows\SysWOW64\OnDemandConnRouteHelper.dll   216
0xad818f88adb0  \Windows\System32\mssph.dll     216
0xad818f88b0d0  \Windows\System32\en-US\twinapi.appcore.dll.mui 216
0xad818f88b8a0  \$Directory     216
0xad818f88c390  \$Directory     216
0xad818f88c520  \$Directory     216
0xad818f88c9d0  \Endpoint       216
0xad818f88d970  \$Directory     216
0xad818f88e780  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818f88e910  \$Directory     216
0xad818f88f590  \$Directory     216
0xad818f88f720  \$Directory     216
0xad818f890210  \$Directory     216
0xad818f890530  \$Directory     216
0xad818f8906c0  \Users\Tammam\AppData\Local\Packages\microsoft.windowscommunicationsapps_8wekyb3d8bbwe\AC\Microsoft\CryptnetUrlCache\MetaData   216
0xad818f890850  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818f890d00  \Windows\System32\en-GB\NPSMDesktopProvider.dll.mui     216
0xad818f8911b0  \Endpoint       216
0xad818f8911e0  ￡ﾈﾸ￨ﾾﾉ￪ﾶﾁ￯﾿﾿￡ﾈﾸ￨ﾾﾉ￪ﾶﾁ￯﾿﾿    -1
0xad818f891340  \Windows\SysWOW64\urlmon.dll    216
0xad818f8917f0  \Windows\System32\mfcore.dll    216
0xad818f891ca0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818f892470  ￧ﾉﾯ￦ﾅﾭ￤ﾅﾴs￦ﾍﾰ￤ﾽﾢ￤ﾑﾉs￦ﾝﾲ￤ﾽﾨ￤ﾑﾉs￤ﾹﾣ￦ﾵﾵ￤ﾥﾏ￧ﾍﾄ￦ﾰﾀ￦ﾍﾯ￦ﾱﾡ￦ﾽﾈ￧ﾑﾳ￧ﾉﾏ￦ﾽﾄ￦ﾅﾭ￦ﾹﾩ￧ﾍﾉ￦ﾐﾀ￧ﾍﾮ￦ﾽﾄ￦ﾅﾭ￦ﾹﾩ￧ﾍﾉ￤ﾌﾀ￦ﾽﾬ￦ﾕﾳ￧ﾍﾁ￧ﾍﾉ￤ﾌﾀ￧ﾕﾯ￧ﾑﾮ￧ﾉﾥ￧ﾕﾍ￧ﾑﾬ￥ﾑﾩ￦ﾵﾩ￧ﾉﾥ￣ﾀﾱ￤ﾸﾰs￦ﾕﾧ￥ﾽﾴ￦ﾥﾄ￦ﾅﾳ￦ﾱﾢ￤ﾍﾥ￧ﾉﾥ￦ﾥﾴ￦ﾥﾦ￦ﾅﾣ￦ﾕﾴ￤ﾭﾅ￧ﾍﾕ￧ﾌﾀ￦ﾑﾟ￧ﾍﾩ￦ﾉﾡ        216
0xad818f8930f0  \Dev\Query      216
0xad818f894860  \$Directory     216
0xad818f895350  \Windows\System32\SettingsHandlers_nt.dll       216
0xad818f8954e0  \$Directory     216
0xad818f895990  \Windows\System32       216
0xad818f896480  \$ConvertToNonresident  216
0xad818f896930  \Users\Tammam\Desktop   216
0xad818f897bf0  \Windows\System32\mssvp.dll     216
0xad818f898870  \Dev\Query      216
0xad818f8999a0  \Windows\System32\SearchFolder.dll      216
0xad818f89a170  \Users\Tammam\AppData\Local\Temp\B60B5853-16AC-4C55-A341-5CE283D17D26\LogProvider.dll   216
0xad818f89a490  \Windows\System32\ntdll.dll     216
0xad818f89a7b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_WFS_exe  216
0xad818f89a940  ￨ﾍﾈ￤ﾃﾬ￨ﾭﾈ￤ﾔﾅ￤ﾛﾩ￤ﾠﾀ￬ﾐﾳ￨ﾥﾈ￢ﾑﾄ￤ﾤﾸ￯ﾦﾋ￨ﾭﾁ￤ﾣﾰ￮ﾪﾋ￨ﾵﾈ￯﾿﾿￤ﾧ﾿￦ﾎﾃￃﾨ￨ﾵﾉ￮ﾡﾋ￯﾿ﾽ￤ﾳ﾿￤ﾒﾍ￣ﾀﾤ￨ﾵﾈ￨ﾬﾕ￣ﾠﾰ￤ﾠﾀ￬ﾮﾋￏﾨ￯﾿ﾽ￨ﾯ﾿￨ﾗﾘ￧ﾣﾀ￤ﾠﾝ￤ﾲﾋ￣ﾀﾤ￨ﾭﾈ￤ﾰﾁ￬ﾾﾋ￨ﾭﾄ￤ﾣﾆ￭ﾖﾋ￨ﾭﾈ￥ﾁﾀ￡ﾗ﾿￦ﾽﾚ6￯﾿ﾽ￨ﾵﾈ￢ﾑﾌ￮ﾠﾰ￬ﾍﾪ￯﾿ﾛ￬ﾎﾋ￨ﾭﾈ￢ﾑﾌ￤ﾠﾸ￬ﾰﾳ￡﾿ﾨ￯ﾄﾅ￤ﾣ﾿￥ﾲﾋ￥ﾠﾤ￨ﾭﾈ￢ﾑﾬ￤ﾡﾠ￧ﾒﾋ￦ﾠﾤ￨ﾍﾈ￤ﾃﾄ￬ﾍﾟ￤ﾣﾌ￨ﾪﾍ0   216
0xad818f89aad0  \Users\Tammam\AppData\Local\Temp\B60B5853-16AC-4C55-A341-5CE283D17D26\OSProvider.dll    216
0xad818f89ac60  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_SecHealthUI_cw5n1h2txyewy!SecHealthUI 216
0xad818f89adf0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818f89b5c0  \$Directory     216
0xad818f89b750  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_Computer      216
0xad818f89c3d0  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\wdscore.dll       216
0xad818f89d1e0  \$Directory     216
0xad818f89d500  \Windows\System32\DriverStore\en-US\pci.inf_loc 216
0xad818f89d9b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_mspaint_exe      216
0xad818f89db40  \Windows\SysWOW64\iertutil.dll  216
0xad818f89de60  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd     216
0xad818f89e310  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-wal 216
0xad818f89e4a0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-shm    216
0xad818f89eae0  \Windows\Registration\R000000000006.clb 216
0xad818f89ec70  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd-wal    216
0xad818f89f120  \$Directory     216
0xad818f89f2b0  \$Directory     216
0xad818f89f5d0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd        216
0xad818f89f760  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-wal 216
0xad818f89f8f0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-shm 216
0xad818f89fc10  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-shm 216
0xad818f8a0250  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd     216
0xad818f8a03e0  \Windows\servicing\CbsApi.dll   216
0xad818f8a0bb0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_dfrgui_exe       216
0xad818f8a11f0  \$CachedWriteThrough    216
0xad818f8a1e70  \Windows\servicing\TrustedInstaller.exe 216
0xad818f8a24b0  \Windows\Registration\R000000000006.clb 216
0xad818f8a2640  \Windows\System32\WinMetadata\Windows.Foundation.winmd  216
0xad818f8a27d0  \Windows\System32       216
0xad818f8a3130  \Windows\Logs\CBS\CBS.log       216
0xad818f8a32c0  \Windows\servicing\en-US\TrustedInstaller.exe.mui       216
0xad818f8a3450  ￧ﾈﾆ￦ﾽﾰ￦ﾕﾳxￂ﾿￥ﾠﾇ￥ﾈﾭ￧ﾅﾥ￦ﾕﾵ￤ﾡﾳ￢ﾵﾌ￦ﾥﾗ￦ﾡﾴ￣ﾬﾀ￧ﾠﾂ￤ﾌﾇ￦ﾥﾬ￦ﾹﾥ￧ﾭﾴ￧ﾀﾌ￫ﾺﾎ￯﾿ﾽ￝ﾻ￢﾿﾿￯ﾯﾶ￥ﾈﾻ￯ﾼﾀ￯ﾼﾯￅﾵ￡ﾏﾴ7ￅﾷ￦ﾤﾯ￭ﾈﾷ￢ﾝﾫ￬ﾝﾤ￨ﾐﾀ  216
0xad818f8a3770  \Windows\System32\SecurityHealthAgent.dll       216
0xad818f8a40d0  \Windows\System32\twext.dll     216
0xad818f8a4a30  \Windows\System32\ngcsvc.dll    216
0xad818f8a4ee0  \Windows\System32\en-GB\twext.dll.mui   216
0xad818f8a5200  \$Directory     216
0xad818f8a5b60  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818f8a5cf0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\index     216
0xad818f8a5e80  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db        216
0xad818f8a64c0  \Windows\System32\WinMetadata\Windows.UI.winmd  216
0xad818f8a6650  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_32.db 216
0xad818f8a67e0  \Users\Tammam\AppData\Local\Microsoft\Internet Explorer\CacheStorage\edb.loglog 216
0xad818f8a6b00  \Windows\System32\en-GB\ntshrui.dll.mui 216
0xad818f8a6e20          216
0xad818f8a72d0  \Windows\System32\adtschema.dll 216
0xad818f8a75f0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818f8a7910  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818f8a8720  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_32.db  216
0xad818f8a8bd0  \Windows\System32\en-GB\urlmon.dll.mui  216
0xad818f8a9210  \Windows\System32\NgcCtnrSvc.dll        216
0xad818f8a9850  \Windows\System32\NgcCtnr.dll   216
0xad818f8a99e0  \Windows\Logs\CBS\CBS.log       216
0xad818f8a9b70  \Windows\servicing\Packages\Microsoft-Windows-LanguageFeatures-Basic-en-gb-Package~31bf3856ad364e35~amd64~~10.0.19041.1.mum     216
0xad818f8a9d00  \Windows\Registration\R000000000006.clb 216
0xad818f8a9e90  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\wcp.dll   216
0xad818f8aa4d0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\index     216
0xad818f8aa660  \Windows\servicing\CbsMsg.dll   216
0xad818f8aab10  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\dpx.dll   216
0xad818f8aae30  \Program Files\Windows Defender\en-GB\shellext.dll.mui  216
0xad818f8ab150  \Windows\System32       216
0xad818f8ab2e0  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\CbsCore.dll       216
0xad818f8ab470  \CMApi  216
0xad818f8abab0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_0    216
0xad818f8abc40  \Windows\WinSxS\amd64_microsoft-windows-servicingstack_31bf3856ad364e35_10.0.19041.1940_none_7dd80d767cb5c7b0\drupdate.dll      216
0xad818f8abdd0  \Windows\System32\srclient.dll  216
0xad818f8ac410  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_0    216
0xad818f8ac8c0  \Program Files\Windows Defender\shellext.dll    216
0xad818f8acd70  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_0   216
0xad818f8ad090  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_0   216
0xad818f8ad220  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_2   216
0xad818f8ad540  \Windows\System32\en-GB\mpr.dll.mui     216
0xad818f8ad9f0  \Windows\System32\ntlanman.dll  216
0xad818f8adb80  \Windows\System32\drprov.dll    216
0xad818f8add10  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_2    216
0xad818f8adea0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\index    216
0xad818f8ae1c0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_1   216
0xad818f8ae4e0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_2   216
0xad818f8ae670  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_3   216
0xad818f8ae800  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_3   216
0xad818f8ae990  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_1    216
0xad818f8aeb20  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\data_1   216
0xad818f8aecb0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_1    216
0xad818f8aee40  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\DawnCache\index    216
0xad818f8af480  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_3    216
0xad818f8af930  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_2    216
0xad818f8afac0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\GPUCache\data_3    216
0xad818f8b0130  ￆﾈ￨ﾾﾋ￪ﾶﾁ￯﾿﾿ￆﾈ￨ﾾﾋ￪ﾶﾁ￯﾿﾿    0
0xad818f8b13c0  \Windows\System32\davclnt.dll   216
0xad818f8b1b90  \Sessions\1\AppContainerNamedObjects\S-1-15-2-3251537155-1984446955-2931258699-841473695-1938553385-924012159-129201922 216
0xad818f8b90c0  \$Directory     216
0xad818f8b9250  \Windows\servicing\Packages\Microsoft-Windows-Client-Features-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1806.mum  216
0xad818f8b93e0  \Windows\servicing\Packages\Microsoft-Windows-HyperV-OptionalFeature-HypervisorPlatform-Disabled-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum  216
0xad818f8b9570  \Windows\servicing\Packages\HyperV-HypervisorPlatform-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum     216
0xad818f8b9700  \Windows\servicing\Packages\Microsoft-OneCore-VirtualizationBasedSecurity-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum 216
0xad818f8b9890  \Windows\servicing\Packages\HyperV-VID-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum    216
0xad818f8b9a20  \Windows\servicing\Packages\Microsoft-Windows-HyperV-OptionalFeature-VirtualMachinePlatform-Disabled-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1766.mum   216
0xad818f8b9bb0  \Windows\servicing\Packages\HyperV-Compute-System-VmDirect-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.488.mum      216
0xad818f8b9d40  \Windows\servicing\Packages\HyperV-DynamicMemory-VirtualDevice-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum    216
0xad818f8b9ed0  \Windows\servicing\Packages\HyperV-IntegrationComponents-VirtualDevice-Core-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum       216
0xad818f8c0140  \Windows\servicing\Packages\Multimedia-RestrictedCodecsCore-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum       216
0xad818f8c0170  ￇﾈ￨ﾾﾌ￪ﾶﾁ￯﾿﾿ￇﾈ￨ﾾﾌ￪ﾶﾁ￯﾿﾿    0
0xad818f8c02d0  \Windows\servicing\Packages\Microsoft-Media-Foundation-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum    216
0xad818f8c0460  \Windows\servicing\Packages\Microsoft-Windows-Multimedia-MF-merged-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum        216
0xad818f8c05f0  SYSTEM\CurrentControlSet\Services\Eventlog\Security     216
0xad818f8c0780          216
0xad818f8c0910  ￣ﾐﾹ￣ﾘﾷ￣ﾁﾥ￣ﾤﾲ￦ﾔﾸ￦ﾘﾱ2   216
0xad818f8c0c30  \Windows\servicing\Packages\Microsoft-Windows-Media-Format-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum        216
0xad818f8c0dc0  \Windows\servicing\Packages\Microsoft-Windows-Multimedia-RestrictedCodecs-merged-Package~31bf3856ad364e35~amd64~en-GB~10.0.19041.1.mum  216
0xad818fb021d0  \$MapAttributeValue     216
0xad818fb024b0  \$MapAttributeValue     216
0xad818fb02790  \$MapAttributeValue     216
0xad818fb035f0  \$MapAttributeValue     216
0xad818fb06b20  \$MapAttributeValue     216
0xad818fb070e0  \$MapAttributeValue     216
0xad818fc02370  \Windows\System32\en-GB\winnlsres.dll.mui       216
0xad818fc02500  \ProgramData\Microsoft\Windows Defender\Definition Updates\{F749C225-0D8B-4F85-8AB3-4E79089A19FE}\mpavbase.vdm  216
0xad818fc02820  \$ConvertToNonresident  216
0xad818fc02e60  \ProgramData\Microsoft\Windows Defender\Definition Updates\{F749C225-0D8B-4F85-8AB3-4E79089A19FE}\mpasbase.vdm  216
0xad818fc03310  \Windows\System32\en-US\audiodg.exe.mui 216
0xad818fc034a0  \Windows\System32\LogonUI.exe   216
0xad818fc03630  \$Directory     216
0xad818fc03ae0  \Windows\System32\dmdskmgr.dll  216
0xad818fc03c70  \Windows\System32\inetcomm.dll  216
0xad818fc03e00  \LOCAL\mojo.5328.5452.2022698000015995379       216
0xad818fc04120  \ProgramData\Microsoft\Windows Defender\Definition Updates\{F749C225-0D8B-4F85-8AB3-4E79089A19FE}\mpasdlta.vdm  216
0xad818fc042b0  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MpOAV.dll        216
0xad818fc04440  \Windows\System32\Windows.Devices.WiFi.dll      216
0xad818fc045d0  \LOCAL\mojo.5328.5452.7376219535895819545       216
0xad818fc04760  \Windows\System32\jscript.dll   216
0xad818fc048f0  \Windows\System32\fdPnp.dll     216
0xad818fc04a80  \LOCAL\mojo.5328.5452.7376219535895819545       216
0xad818fc04da0  ￠ﾯ﾿￧ﾠﾏ￪ﾀﾨ￫ﾭﾞ￧ﾀﾸ￡ﾊﾤ￡ﾖﾺ￧ﾻﾀ￯ﾬﾍ￥ﾀﾈ￧ﾶﾧ￯ﾴﾳ￮ﾀﾹ￬ﾶﾣ￡ﾉﾐ￧ﾯﾱ￧ﾴﾁ￯﾿ﾽ￡ﾡﾃ￡ﾀﾌ￨ﾮﾤￅ﾿￩ﾐﾰ￯ﾫﾏ￡ﾀﾒ￧ﾭﾧ￪ﾀﾍ￣ﾭﾁ
                                                            ￣ﾯﾼ￧ﾧﾀ￧ﾑﾅ￣ﾩ﾿￧ﾷﾢ￩ﾀﾂ￧ﾮ﾿￧ﾴﾁ    216
0xad818fc050c0  \Windows\System32\browcli.dll   216
0xad818fc053e0  \Windows\System32\EdgeContent.dll       216
0xad818fc05890  \Users\Tammam\OneDrive  216
0xad818fc05a20  \Windows\System32\NetSetupShim.dll      216
0xad818fc05d40  \Windows\System32\dot3mm.dll    216
0xad818fc061f0  \Windows\System32\scrrun.dll    216
0xad818fc06380  \Windows\System32\en-GB\shell32.dll.mui 216
0xad818fc06830  \Windows\System32\Windows.UI.Logon.dll  216
0xad818fc07190  \Users\Tammam\Searches  216
0xad818fc07320  \Windows\System32\msidle.dll    216
0xad818fc074b0  \Windows\System32\BioCredProv.dll       216
0xad818fc07640  \Users\Tammam\OneDrive  216
0xad818fc07af0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\WebAssistDatabase-journal  216
0xad818fc08130  \Windows\System32\UserDataTimeUtil.dll  216
0xad818fc08450  \LOCAL\mojo.5328.5452.2022698000015995379       216
0xad818fc085e0  \Windows\Fonts\consola.ttf      216
0xad818fc08900  \Windows\Fonts\consolab.ttf     216
0xad818fc08c20  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Subresource Filter\Indexed Rules\36\10.34.0.47\Ruleset Data        216
0xad818fc08db0  \Windows\System32\mfc42u.dll    216
0xad818fc090d0  \Users\Tammam\AppData\Roaming\Microsoft\Internet Explorer\Quick Launch\User Pinned      216
0xad818fc093f0  \Windows\System32\dmcsps.dll    216
0xad818fc09710  \Windows\System32\cmdext.dll    216
0xad818fc098a0  \Windows\System32\comuid.dll    216
0xad818fc09a30  \LOCAL\mojo.5328.5452.3574056388261222268       216
0xad818fc09d50  \Users\Tammam\Searches  216
0xad818fc09ee0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Libraries       216
0xad818fc0a200  \LOCAL\mojo.5328.5452.3574056388261222268       216
0xad818fc0a390  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Libraries       216
0xad818fc0a520  \LOCAL\mojo.5328.5452.1822105648022415575       216
0xad818fc0a840  \Users\Tammam\AppData\Local\Microsoft\Windows\Burn      216
0xad818fc0ae80  \Users\Tammam\AppData\Local\Microsoft\Windows\Burn      216
0xad818fc0b1a0  \Windows\System32\MSAudDecMFT.dll       216
0xad818fc0b330  \Windows\System32\CertPolEng.dll        216
0xad818fc0b4c0  \LOCAL\mojo.5328.5452.1822105648022415575       216
0xad818fc0b970  \ProgramData\Microsoft\Windows\Start Menu\Programs      216
0xad818fc0bb00  \$ConvertToNonresident  216
0xad818fc0bc90  \Windows\Fonts\consolai.ttf     216
0xad818fc0be20  \Windows\Fonts\consolaz.ttf     216
0xad818fc0c2d0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Start Menu\Programs     216
0xad818fc0c460  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818fc0c5f0          216
0xad818fc0c910  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Start Menu      216
0xad818fc0caa0  \Windows\Fonts\segoeui.ttf      216
0xad818fc0cc30  ￃﾼ￢ﾐﾍ￤ﾎﾵ￪ﾐﾒ￤ﾾﾂ￫ﾅﾅ￐ﾰ￤ﾐﾀ￤ﾃﾀ￤ﾽﾱ￡ﾈﾃ￤ﾸﾑ￪ﾨﾃ￣ﾁﾼ￈ﾐ￯ﾎﾋ￯﾿ﾽ￫ﾩﾍ￡ﾭﾒ￧ﾃﾦ￦ﾲﾋ￤ﾠﾤ￤ﾕﾫ￡ﾟﾲ￤ﾡﾥ￦ﾑﾂ￢ﾥﾘ￥ﾜﾳ￬ﾰﾏ￩ﾩﾈ￤ﾠﾮ￮ﾲﾃ￤ﾙﾠ￢ﾑﾤ@￠ﾫﾘ￬ﾘﾡ￠ﾫﾟ￦ﾰﾁ￯﾿ﾽ￤ﾀﾊ￮ﾫﾨ￪ﾣﾋ￥ﾴﾊ￪ﾵﾍ￯ﾨﾯ￪ﾘﾈ1￬ﾍﾖ￨ﾀﾤ￯ﾙﾟ￡ﾱﾁ￧ﾐﾁ￫ﾩﾙ￣ﾬﾆ￡ﾡﾈ￤ﾁﾊ￬ﾦﾺ￢ﾌﾊ￣ﾠﾅ￡ﾗ﾿        216
0xad818fc0d0e0          216
0xad818fc0d270  \Users\Public\Desktop   216
0xad818fc0d400  \Users\Public\Desktop   216
0xad818fc0d720  \$ConvertToNonresident  216
0xad818fc0d8b0  \Windows\System32\mfc42.dll     216
0xad818fc0da40  \Users\Tammam\Desktop   216
0xad818fc0dbd0  \Users\Tammam\Desktop   216
0xad818fc0dd60          216
0xad818fc0def0          216
0xad818fc0e080          216
0xad818fc0e3a0  ￣ﾰﾐ￩ﾹﾕ￈ﾸ   216
0xad818fc0e530  \ProgramData\Microsoft\Windows\Start Menu       216
0xad818fc0e6c0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Start Menu      216
0xad818fc0e850  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\SkypeProxiesAndStubs.dll    216
0xad818fc0ee90  \Windows\Fonts\seguisb.ttf      216
0xad818fc0f660  \Windows\Fonts\seguisli.ttf     216
0xad818fc0fb10  \$Directory     216
0xad818fc0fca0  \Windows\Fonts\seguisbi.ttf     216
0xad818fc0fe30  \$Directory     216
0xad818fc10150  \Windows\Fonts\segoeuisl.ttf    216
0xad818fc10470  \$Directory     216
0xad818fc10600  \Windows\System32\en-GB\AppResolver.dll.mui     216
0xad818fc10790          216
0xad818fc10920          216
0xad818fc10ab0  tsSet   216
0xad818fc10c40          216
0xad818fc10dd0  \Windows\System32\mstask.dll    216
0xad818fc11280  \Windows\System32\Windows.UI.Search.dll 216
0xad818fc12090  \Windows\SystemResources\shell32.dll.mun        216
0xad818fc126d0  \Windows\System32\chartv.dll    216
0xad818fc12d10  \Windows\Fonts\sserife.fon      216
0xad818fc13670  \Windows\System32\ReAgent.dll   216
0xad818fc13990  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818fc13e40  \Windows\System32\scrobj.dll    216
0xad818fc14160  \Windows\System32\rasplap.dll   216
0xad818fc14480  \Windows\System32\rtutils.dll   216
0xad818fc14610  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\WebStorage\QuotaManager-journal    216
0xad818fc14ac0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy\Settings\settings.dat  216
0xad818fc15100  \Windows\System32\termsrv.dll   216
0xad818fc15290  \Windows\System32\sensrsvc.dll  216
0xad818fc15420  \Windows\System32\seclogon.dll  216
0xad818fc155b0  \Windows\Fonts\timesbd.ttf      216
0xad818fc16550  \Windows\System32\C_1255.NLS    216
0xad818fc166e0  \$Directory     216
0xad818fc16a00  \Windows\System32\C_874.NLS     216
0xad818fc16eb0  \Windows\System32\C_1258.NLS    216
0xad818fc174f0  \Windows\System32\pnrpnsp.dll   216
0xad818fc17680  \$Directory     216
0xad818fc17810  ￪ﾡﾰ￨ﾥﾤ￉ﾋ    216
0xad818fc18300  \Windows\Fonts\seguisb.ttf      216
0xad818fc195c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_AutoGenerated_{BB044BFD-25B7-2FAA-22A8-6371A93E0456}  216
0xad818fc1aa10  \Windows\Fonts\seguiemj.ttf     216
0xad818fc1aba0  \Windows\Fonts\cambria.ttc      216
0xad818fc1b500  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\MSEdge  216
0xad818fc1b690  \$Directory     216
0xad818fc1b9b0  \Windows\System32\en-GB\QuietHours.dll.mui      216
0xad818fc1bb40  \Windows\SystemApps\ShellExperienceHost_cw5n1h2txyewy   216
0xad818fc1bcd0  ￣ﾍﾤ￣ﾐﾶ￣ﾍﾥ￥ﾼﾵ￧ﾕﾨ￦ﾠﾭ￥ﾽﾵ￦ﾌﾵ￣ﾌﾴ￣ﾜﾳ￣ﾘﾵ￣ﾀﾹ￣ﾀﾵ￣ﾤﾷ￣ﾤﾷ  216
0xad818fc1be60  \$Directory     216
0xad818fc1c7c0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy\Settings\settings.dat.LOG1     216
0xad818fc1d2b0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.ShellExperienceHost_10.0.19041.1949_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat   216
0xad818fc1d440  \Sessions\1\AppContainerNamedObjects\S-1-15-2-155514346-2573954481-755741238-1654018636-1233331829-3075935687-2861478708        216
0xad818fc1d760  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{F38BF404-1D43-42F2-9305-67DE0B28FC23}_regedit_exe      216
0xad818fc1dc10  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.ShellExperienceHost_cw5n1h2txyewy\Settings\settings.dat.LOG2     216
0xad818fc1f1f0  \$Directory     216
0xad818fc1f6a0  \Windows\SysWOW64\mfsvr.dll     216
0xad818fc1fe70  \Windows\SysWOW64\mlang.dll     216
0xad818fc201c0  ￈ﾘ￨﾿ﾂ￪ﾶﾁ￯﾿﾿￈ﾘ￨﾿ﾂ￪ﾶﾁ￯﾿﾿    0
0xad818fc204b0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.ShellExperienceHost_10.0.19041.1949_neutral_neutral_cw5n1h2txyewy\ActivationStore.dat   216
0xad818fc20640  \Windows\System32\WUDFx.dll     216
0xad818fc20960  \$Directory     216
0xad818fc20c80  \$Directory     216
0xad818fc21130  \$Directory     216
0xad818fc21a90  \$Directory     216
0xad818fc21c20  \$Directory     216
0xad818fc220d0  \Windows\System32\WSDApi.dll    216
0xad818fc22260  \Windows\SysWOW64\msimtf.dll    216
0xad818fc223f0  \$Directory     216
0xad818fc22d50  \$Directory     216
0xad818fc23200  \$Directory     216
0xad818fc23390  \Windows\SysWOW64\ninput.dll    216
0xad818fc23520  \$Directory     216
0xad818fc23b60  \$Directory     216
0xad818fc23cf0  \$Directory     216
0xad818fc23e80  \Windows\SysWOW64\mshtml.dll    216
0xad818fc24330  \$Directory     216
0xad818fc244c0  \$Directory     216
0xad818fc24650  \Windows\SysWOW64\msv1_0.dll    216
0xad818fc24970  \$Directory     216
0xad818fc255f0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_SnippingTool_exe 216
0xad818fc25780  ￥ﾀﾨ5￪ﾨﾀ￮ﾴﾛ￯ﾽﾘ￯﾿﾿￦ﾭﾮ ￢ﾗﾷ￯ﾞﾮ￬ﾌﾰￇﾘ        216
0xad818fc26bd0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Getstarted_8wekyb3d8bbwe!App  216
0xad818fc27210  \Windows\SysWOW64\devrtl.dll    216
0xad818fc276c0  \$Directory     216
0xad818fc27d00  \$Directory     216
0xad818fc27e90  \$Directory     216
0xad818fc28e30  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Session Storage\LOG        216
0xad818fc292e0  \$Directory     216
0xad818fc2a280  \$Directory     216
0xad818fc2b3b0  \$Directory     216
0xad818fc2bea0  \$Directory     216
0xad818fc2c670  \$Directory     216
0xad818fc2ce40  \$Directory     216
0xad818fc30200  ￉ﾘ￨﾿ﾃ￪ﾶﾁ￯﾿﾿￉ﾘ￨﾿ﾃ￪ﾶﾁ￯﾿﾿    0
0xad818fc3aa90  \$Extend\$RmMetadata\$Txf:$I30:$INDEX_ALLOCATION        216
0xad818fd431e0  \Windows\System32\en-US\msxml6r.dll.mui 216
0xad818fd43370  \$Directory     216
0xad818fd43500  \Windows\SystemApps\Microsoft.Windows.FileExplorer_cw5n1h2txyewy\resources.pri  216
0xad818fd43690  \Windows\rescache\_merged\2160404660\3331332884.pri     216
0xad818fd43820  \Windows\System32\NPSMDesktopProvider.dll       216
0xad818fd439b0  \Windows\System32\en-GB\zipfldr.dll.mui 216
0xad818fd43b40  \Windows\System32\WinRtTracing.dll      216
0xad818fd43cd0  \ProgramData\Microsoft\Windows\AppRepository\Packages\c5e2524a-ea46-4f67-841f-6a9465d9d515_10.0.19041.1949_neutral_neutral_cw5n1h2txyewy\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep    216
0xad818fd44180  \$Directory     216
0xad818fd444a0  \Windows\Registration\R000000000006.clb 216
0xad818fd44ae0  \ProgramData\Microsoft\Windows Defender\Support\MPLog-20230521-000512.log       216
0xad818fd44e00  \Windows\System32\licmgr10.dll  216
0xad818fd45760  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818fd458f0  \Windows\System32\en-US\dnsapi.dll.mui  216
0xad818fd45da0  ￧ﾥﾥ￦ﾽﾔ￦ﾕﾫ￣ﾵﾮ￣ﾌﾢ￦ﾈﾱ￣ﾍﾦ￣ﾔﾸ￦ﾄﾶ￣ﾍﾤ￣ﾐﾶ￣ﾍﾥ￢ﾈﾵ￢ﾼﾠ￢ﾀﾊ￢ﾀﾠ￢ﾀﾠ￣ﾰﾠ￧ﾀﾯ￦ﾍﾡ￦ﾅﾫ￦ﾕﾧ￢ﾀﾊ￢ﾀﾠ￣ﾰﾠ￧ﾔﾯ￦ﾑﾰ￧ﾑﾡ￣ﾹﾥ￠ﾨﾍ￢ﾀﾠ￢ﾀﾠ￧ﾔﾼ￦ﾑﾰ￧ﾑﾡ￢ﾁﾥ￦ﾅﾮ￦ﾕﾭ￢ﾈﾽ￧ﾉﾐ￦ﾹﾩ￦ﾥﾴ￦ﾝﾮ￤ﾘﾭ￧ﾕﾯ￦ﾑﾮ￧ﾑﾡ￦ﾽﾩ￢ﾵﾮ￥ﾁﾌ￥ﾁﾄ￦ﾥﾲ￧ﾑﾮ￦ﾕﾓ￧ﾙﾲ￦ﾍﾩ￢ﾉﾥ￦ﾐﾠ￧ﾍﾩ￦ﾱﾰ￧ﾥﾡ￦ﾅﾎ￦ﾕﾭ￢ﾈﾽ￥ﾁﾌ￢ﾁﾄ￧ﾉﾐ￦ﾹﾩ￢ﾁﾴ￦ﾕﾓ￧ﾙﾲ￦ﾍﾩ￢ﾉﾥ￦ﾐﾠ￧ﾍﾥ￧ﾉﾣ￧ﾁﾩ￦ﾥﾴ￦ﾹﾯ￢ﾈﾽ￦ﾅﾍ￦ﾕﾫ￢ﾁﾳ￦ﾽﾹ￧ﾉﾵ￥ﾜﾠ￦ﾹﾩ￦ﾽﾤ￧ﾍﾷ￦ﾌﾠ￦ﾵﾯ￧ﾕﾰ￦ﾕﾴ￢ﾁﾲ￦ﾽﾷ￦ﾭﾲ￦ﾄﾠ￢ﾁﾳ￦ﾥﾌ￦ﾕﾮ￥ﾀﾠ￦ﾥﾲ￧ﾑﾮ￧ﾉﾥ￤ﾐﾠ￦ﾕﾡ 216
0xad818fd460c0  \Windows\System32\UserDataAccessRes.dll 216
0xad818fd463e0  \Windows\System32\WinMetadata\Windows.UI.winmd  216
0xad818fd46570  \Windows\System32\POSyncServices.dll    216
0xad818fd46700  \Windows\System32\mfmp4srcsnk.dll       216
0xad818fd46a20  \$Directory     216
0xad818fd471f0  \Windows\System32\Windows.Energy.dll    216
0xad818fd47220  ￧ﾉﾸ￨﾿ﾔ￪ﾶﾁ￯﾿﾿￧ﾉﾸ￨﾿ﾔ￪ﾶﾁ￯﾿﾿  0
0xad818fd476a0  \Users\Tammam\AppData\Local\Packages\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\Settings\settings.dat    216
0xad818fd479c0  \Users\Tammam\AppData\Local\Packages\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\Settings\settings.dat.LOG1       216
0xad818fd48190  \ProgramData\Microsoft\Windows Defender\Support\MPDeviceControl-20230522-000947.log     216
0xad818fd48320  \ProgramData\Microsoft\Windows Defender\Support\MpWppTracing-20230522-001001-00000003-ffffffff.bin      216
0xad818fd48640  \ProgramData\Microsoft\Windows Defender\Support\MpWppTracing-20230522-001001-00000003-ffffffff.bin      216
0xad818fd48c80  \ProgramData\Microsoft\Windows Defender\Support\MPDetection-20230521-000512.log 216
0xad818fd49450  \Windows\SysWOW64\sxs.dll       216
0xad818fd495e0  \ProgramData\Microsoft\Windows Defender\Platform\4.18.2304.8-0\MpSvc.dll        216
0xad818fd49770  \Windows\System32\taskhostw.exe 216
0xad818fd49a90  \$ConvertToNonresident  216
0xad818fd49c20  \Windows\System32\VSSVC.exe     216
0xad818fd49db0  \Windows\System32\ConhostV1.dll 216
0xad818fd4a3f0  \Windows\System32\en-US\ESENT.dll.mui   216
0xad818fd4a580  \Users\Tammam\AppData\Local\Packages\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\Settings\settings.dat.LOG2       216
0xad818fd4a710  hCwva2HXDwi3VnQ2aOabPuGKYYGBpLz1TVyJHclDk=!10.0.19041.1#￯﾿ﾸ￯﾿﾿￥ﾢﾀ5￯ﾾﾠ￯﾿﾿￦ﾭﾮ ￯﾿ﾽ￯ﾇﾍ    216
0xad818fd4ad50  \Windows\System32\WinMetadata\Windows.UI.Xaml.winmd     216
0xad818fd4aee0  \$Directory     216
0xad818fd4b390  \$Directory     216
0xad818fd4b520  \ProgramData\Microsoft\Windows\AppRepository\Packages\microsoft.windowscommunicationsapps_16005.11629.20316.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep    216
0xad818fd4b6b0  \Windows\en-GB\hh.exe.mui       216
0xad818fd4b840  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_WindowsStore_8wekyb3d8bbwe!App        216
0xad818fd4b9d0  \Windows\System32\occache.dll   216
0xad818fd4bb60  \Windows\System32\RoamingSecurity.dll   216
0xad818fd4bcf0  \Windows\System32\svchost.exe   216
0xad818fd4be80  ￫ﾩﾓ￯ﾖﾊ￩ﾎﾋ￧ﾈﾂ 216
0xad818fd4c1a0  \Windows\System32\en-GB\fontext.dll.mui 216
0xad818fd4c4c0  \ProgramData\Microsoft\Windows Defender\Scans\History\CacheManager\BA807B41-EA86-4B66-A021-E9DE7700A076-0.bin   216
0xad818fd4c650  \Windows\write.exe      216
0xad818fd4c7e0  \Windows\System32\mfh264enc.dll 216
0xad818fd4c970  \$Directory     216
0xad818fd4cb00  \Windows\bfsvc.exe      216
0xad818fd4cc90  \Windows\System32\webcheck.dll  216
0xad818fd4ce20  \Windows\ImmersiveControlPanel\SystemSettings.dll       216
0xad818fd4d460  \$Directory     216
0xad818fd4dc30  \$Directory     216
0xad818fd4ddc0  \Users\Tammam\AppData\Local\Microsoft\Internet Explorer\CacheStorage\edb.loglog 216
0xad818fd4e400  \$Directory     216
0xad818fd4e590  \$Directory     216
0xad818fd4e8b0  \$Directory     216
0xad818fd4ea40  ￢ﾂﾄ       216
0xad818fd4ebd0  \$Directory     216
0xad818fd4ed60  \Users\Tammam\AppData\Local\Comms\UnistoreDB\store.vol  216
0xad818fd4f6c0  \Windows\System32\WinMetadata\Windows.Foundation.winmd  216
0xad818fd4fb70  \$Directory     216
0xad818fd501e0  ￈ﾸ￨﾿ﾕ￪ﾶﾁ￯﾿﾿￈ﾸ￨﾿ﾕ￪ﾶﾁ￯﾿﾿    0
0xad818fd50340  \Windows\System32\MFMediaEngine.dll     216
0xad818fd50660  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818fd507f0  \Windows\Fonts\tahomabd.ttf     216
0xad818fd50980  ￩ﾗﾼ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾛﾺ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾛﾺ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾛﾺ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾗﾼ￯ﾼﾂ￩ﾛﾽ￯ﾼﾁ￩ﾛﾼ￯ﾼﾁ￩ﾟﾸ￯ﾼﾁ￩ﾣﾸ￯ﾼﾀ￩ﾟﾼ￯ﾼﾀ￩ﾗﾼ    216
0xad818fd50b10  \Windows\System32\EhStorAPI.dll 216
0xad818fd51150  \$Directory     216
0xad818fd51470  \$Directory     216
0xad818fd51600  \Windows\System32\MbaeApiPublic.dll     216
0xad818fd51920  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad818fd51c40  \Windows\System32\unenrollhook.dll      216
0xad818fd51dd0  \Windows\System32\browser_broker.exe    216
0xad818fd520f0  \Windows\WinSxS\amd64_microsoft.windows.c..-controls.resources_6595b64144ccf1df_6.0.19041.1_en-gb_c3d871e478025c14      216
0xad818fd52280  \$Directory     216
0xad818fd525a0  \$Directory     216
0xad818fd52730  \Users\Tammam\AppData\Local\Comms\UnistoreDB\tmp.edb    216
0xad818fd52a50  \Windows\System32\umrdp.dll     216
0xad818fd52be0  \Windows\System32\LogonController.dll   216
0xad818fd53090  \$Directory     216
0xad818fd53540  \$Directory     216
0xad818fd536d0  \Windows\System32\CredProvDataModel.dll 216
0xad818fd53860  \Windows\SysWOW64\Wpc.dll       216
0xad818fd539f0  \$Directory     216
0xad818fd53b80  \Windows\System32\LockAppBroker.dll     216
0xad818fd53d10  \$Directory     216
0xad818fd53ea0  \Program Files\Common Files\microsoft shared\ink\tabskb.dll     216
0xad818fd541c0  \Program Files\Common Files\microsoft shared\ink\tipskins.dll   216
0xad818fd54350  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818fd54670  \Program Files\Common Files\microsoft shared\ink\TabTip.exe     216
0xad818fd54800  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad818fd54b20  \Windows\System32\LockController.dll    216
0xad818fd54cb0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db        216
0xad818fd54e40  \$Directory     216
0xad818fd55160  \$Directory     216
0xad818fd552f0  \$Directory     216
0xad818fd557a0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\edb.log  216
0xad818fd55930  \Windows\System32\MFCaptureEngine.dll   216
0xad818fd55ac0  \Windows\ShellExperiences\NetworkUX.dll 216
0xad818fd55c50  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818fd55de0  \Windows\System32\en-GB\svchost.exe.mui 216
0xad818fd56100  \Windows\Registration\R000000000006.clb 216
0xad818fd56290  \Windows\rescache\_merged\2328038140\4051645567.pri     216
0xad818fd56420  \Program Files\WindowsApps\Microsoft.549981C3F5F10_1.1911.21713.0_x64__8wekyb3d8bbwe\AppxManifest.xml   216
0xad818fd56740  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.BingWeather_4.25.20211.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep 216
0xad818fd56a60  \Windows\System32\en-US\odbcint.dll.mui 216
0xad818fd56bf0  \Windows\System32\MessagingDataModel2.dll       216
0xad818fd56d80  \Windows\System32\VAN.dll       216
0xad818fd57a00  \$Directory     216
0xad818fd57b90  \Windows\Fonts\StaticCache.dat  216
0xad818fd57eb0  \$Directory     216
0xad818fd584f0  \Windows\System32       216
0xad818fd58680  \Windows\System32\BthAvctpSvc.dll       216
0xad818fd58b30  \Windows\Registration\R000000000006.clb 216
0xad818fd59300  \Windows\System32\UserDataService.dll   216
0xad818fd59ad0  \$Directory     216
0xad818fd5a2a0  \$Directory     216
0xad818fd5aa70  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad818fd5ac00  \$Directory     216
0xad818fd5b0b0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd        216
0xad818fd5b880  \$Directory     216
0xad818fd5ba10  \LOCAL\mojo.5328.968.18281510829454694507       216
0xad818fd5bba0  \LOCAL\mojo.5328.968.18281510829454694507       216
0xad818fd5c1e0  \$Directory     216
0xad818fd5c9b0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_WF_msc   216
0xad818fd5cb40  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad818fd5ce60  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad818fd5d180  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\IndexedDB.edb    216
0xad818fd5d310  \Windows\System32\en-GB\windows.storage.dll.mui 216
0xad818fd5d630  \$Directory     216
0xad818fd5e2b0  \Windows\regedit.exe    216
0xad818fd5e760  \$Directory     216
0xad818fd5ea80  \Windows\System32\wsecedit.dll  216
0xad818fd5ec10  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\AppData\Indexed DB\IndexedDB.jfm    216
0xad818fd5eda0  \Program Files (x86)\Microsoft\Edge\Application\msedge.exe      216
0xad818fd601f0  \Windows\System32\IconCodecService.dll  216
0xad818fd60220  ￉ﾸ￨﾿ﾖ￪ﾶﾁ￯﾿﾿￉ﾸ￨﾿ﾖ￪ﾶﾁ￯﾿﾿    0
0xad818fd60380  \$Directory     216
0xad818fd60830  \$Directory     216
0xad818fd61640  \Users\Tammam\AppData\Local\Microsoft\Internet Explorer\CacheStorage\edbtmp.log 216
0xad818fd617d0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_Windows_SecHealthUI_cw5n1h2txyewy!SecHealthUI 216
0xad818fd61af0          216
0xad818fd61c80  \Windows\Prefetch\SMARTSCREEN.EXE-EACC1250.pf   216
0xad818fd625e0  \$Directory     216
0xad818fd62770  \Windows\SysWOW64\wbemcomn.dll  216
0xad818fd62900  \$Directory     216
0xad818fd62a90  \Windows\System32\wmsgapi.dll   216
0xad818fd62db0  \$Directory     216
0xad818fd630d0  \$Directory     216
0xad818fd63260  \Windows\SysWOW64\Windows.Networking.Connectivity.dll   216
0xad818fd63580  \$Directory     216
0xad818fd63a30  \$Directory     216
0xad818fd63bc0  ￧ﾤﾀ￭ﾀﾀ￮ﾢﾬ￦ﾢﾄ￦ﾀﾀ￪ﾥﾶￃﾺ￪ﾽﾐ￧ﾱﾈￂﾹ￨ﾫﾠ￬ﾀﾍ￡ﾠﾁ￨ﾩﾑￅﾽ￣ﾦﾐ￡ﾨﾂ￨ﾋﾴ}ￏﾓ￣ﾈﾈ￯ﾤﾃ￦ﾘﾂ￦ﾹﾡ￦ﾅﾴ￧ﾥﾳ￢ﾰﾠ￯ﾬﾲ￬ﾄﾂ￯ﾴﾀ￧ﾰﾪ￦ﾙﾦ￢ﾁﾸ￦ﾈﾃ￠ﾤﾅ￣ﾤﾲ￠ﾨﾱￅﾺ￮ﾜﾇ￥ﾄﾄ￧ﾱﾜ￧ﾤﾁ￢ﾌﾄ￣ﾀﾀ8D￫ﾨﾷ￤ﾤﾄ￢ﾤﾀ￦ﾰﾀ￦ﾕﾩ￧ﾑﾮ￫ﾄﾐ￉ﾀ￧ﾲﾌ￡ﾄﾁ￥ﾬﾂ￥ﾴﾀ￉ﾊl￣ﾩﾬ￦ﾠﾀ￡ﾀﾀ￥﾿ﾬ￉ﾹ￢ﾹﾐ￨ﾗﾝￕﾹ￣ﾽﾘ 216
0xad818fd63ee0  \$Directory     216
0xad818fd64390  \$Directory     216
0xad818fd64520  \$Directory     216
0xad818fd64b60  \$Directory     216
0xad818fd64cf0  \Windows\System32\VaultRoaming.dll      216
0xad818fd651a0  \$Directory     216
0xad818fd65330  \Program Files\7-Zip\7-zip.dll  216
0xad818fd654c0  \$Directory     216
0xad818fd65b00  \Windows\System32\PimIndexMaintenanceClient.dll 216
0xad818fd65e20  \$Directory     216
0xad818fd66140  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818fd662d0  \Program Files (x86)\Microsoft\Edge\Application\113.0.1774.50   216
0xad818fd66460  \Users\Tammam\AppData\Local\Packages\Microsoft.SkypeApp_kzf8qxf38zg5c\AC\Microsoft\CryptnetUrlCache\MetaData    216
0xad818fd66780  \$Directory     216
0xad818fd66c30  \$Directory     216
0xad818fd670e0  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad818fd67590  \$Directory     216
0xad818fd67bd0  \Users\Tammam\AppData\Local\Microsoft\Windows\Safety\shell\remote\script_96032244749497702726114603847611723578.rel.v2  216
0xad818fd68080  \Windows\System32\smartscreen.exe       216
0xad818fd686c0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Deployment.srd-shm 216
0xad818fd689e0  \$Directory     216
0xad818fd68b70  \$Directory     216
0xad818fd691b0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\load_statistics.db 216
0xad818fd69340  \$Directory     216
0xad818fd694d0  \Windows\System32\PimIndexMaintenance.dll       216
0xad818fd697f0  \$Directory     216
0xad818fd69980  \Windows\System32\smartscreen.exe       216
0xad818fd69ca0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_48.db 216
0xad818fd6a150  \$Directory     216
0xad818fd6a470  \$Directory     216
0xad818fd6a600  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db        216
0xad818fd6a920  \$Directory     216
0xad818fd6aab0  \$Directory     216
0xad818fd6b730  \Windows\SysWOW64\atl.dll       216
0xad818fd6ba50  \$Directory     216
0xad818fd6bd70  \$Directory     216
0xad818fd6c090  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad818fd6c220  \$Directory     216
0xad818fd6c3b0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad818fd6c540  \Users\Tammam\AppData\Local\Microsoft\Windows\Safety\shell\remote\script        216
0xad818fd6c6d0  \Windows\System32\en-GB\fvewiz.dll.mui  216
0xad818fd6c860  \Windows\System32\bdeunlock.exe 216
0xad818fd6c9f0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad818fd6cb80  \$Directory     216
0xad818fd6cd10  \$Directory     216
0xad818fd6cea0  \Users\Tammam\AppData\Local\Microsoft\Edge\User Data\Default\Network Action Predictor-journal   216
0xad818fd6d350  \$Directory     216
0xad818fd6d4e0  \$Directory     216
0xad818fd6d800  \$Directory     216
0xad818fd6d990  \Windows\SysWOW64\d2d1.dll      216
0xad818fd6db20  \$Directory     216
0xad818fd6dcb0  \$Directory     216
0xad818fd6de40  \Windows\System32\appmgmts.dll  216
0xad818fd6e160  \Windows\System32\en-GB\OpenWith.exe.mui        216
0xad818fd6e2f0  \Users\Tammam\AppData\Local\Microsoft\Windows\WebCache\V01.chk  216
0xad818fd6e480  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.CloudExperienceHost_cw5n1h2txyewy\AC\Microsoft\CryptnetUrlCache\MetaData 216
0xad818fd6e610  \$Directory     216
0xad818fd6e7a0  \Windows\System32\weretw.dll    216
0xad818fd6e930  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad818fd6eac0  \Windows\SysWOW64\oleaut32.dll  216
0xad818fd6ec50  \$Directory     216
0xad818fd6ede0  \Windows\assembly\NativeImages_v4.0.30319_32\System\920e3d1d70447c3c10e69e6df0766568\System.ni.dll      216
0xad818fd6fbf0          216
0xad818fd703c0  \$Directory     216
0xad818fd70d20  \$Directory     216
0xad818fd70eb0  \Windows\System32       216
0xad818fd71810  \$Directory     216
0xad818fd719a0  \$Directory     216
0xad818fd71cc0  \$Directory     216
0xad818fd73110  \Windows\System32\en-US\VSSVC.exe.mui   216
0xad818fd73430  \Windows\Registration\R000000000006.clb 216
0xad818fd735c0  \$Directory     216
0xad818fd73a70  \Windows\System32\en-US\vsstrace.dll.mui        216
0xad818fd73c00  \CMApi  216
0xad818fd73d90          216
0xad818fd743d0  \$Directory     216
0xad818fd74a10  \$Directory     216
0xad818fd75b40  \$Directory     216
0xad818fd772b0  \$Directory     216
0xad818fd77760  \Windows\System32\cellulardatacapabilityhandler.dll     216
0xad818fd77c10  \$Directory     216
0xad818fd78250  \$Directory     216
0xad818fd78570  \Windows\System32\wifidatacapabilityhandler.dll 216
0xad818fd78a20  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\Microsoft_WindowsStore_8wekyb3d8bbwe!App        216
0xad818fd791f0  \Users\Tammam\AppData\Local\Packages\Microsoft.Windows.Search_cw5n1h2txyewy\LocalState\AppIconCache\100\{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}_psr_exe  216
0xad818fd796a0  \Windows\System32\VSSVC.exe     216
0xad818fd7ae10  \TaskIndex      216
0xad818fd7b2c0  \Endpoint       216
0xad818fd7d390  \Windows\System32\en-US\VSSVC.exe.mui   216
0xad818fd7d520  \Windows\servicing\Packages\Microsoft-OneCore-Containers-Guest-Shared-Package~31bf3856ad364e35~amd64~~10.0.19041.1741.mum       216
0xad818fd7d840  \Windows\System32\en-US\mswsock.dll.mui 216
0xad818fd7d9d0  \Windows\System32\vss_ps.dll    216
0xad818fd7dcf0  \Windows\Registration\R000000000006.clb 216
0xad818fd7e1a0  \CMApi  216
0xad818fd7e4c0  \Windows\System32\en-US\vsstrace.dll.mui        216
0xad818fd7f140  \Windows\System32\msoert2.dll   216
0xad818fd7fdc0  \Windows\System32\en-GB\propsys.dll.mui 216
0xad818fd808b0  \CMNotify       216
0xad818fd80d60  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_32.db  216
0xad818fd82340  \Dev\Query      216
0xad818fd82980  \Dev\Query      216
0xad818fd82b10  \Windows\System32\DefaultDeviceManager.dll      216
0xad818fd82ca0  \Dev\Query      216
0xad8190db01c0  ￈ﾘ￩ﾃﾛ￪ﾶﾁ￯﾿﾿￈ﾘ￩ﾃﾛ￪ﾶﾁ￯﾿﾿    0
0xad8190db1130  \Windows\servicing\Packages\Microsoft-OneCoreUAP-AppRuntime-RemoteAppLifetimeManager-Package~31bf3856ad364e35~amd64~~10.0.19041.746.mum 216
0xad8190db3840  \Windows\servicing\Packages\Microsoft-Windows-ClientForNFS-Infrastructure-OptGroup-Package~31bf3856ad364e35~amd64~~10.0.19041.1865.mum  216
0xad8190db41d0  ￤ﾈﾨ￩ﾃﾛ￪ﾶﾁ￯﾿﾿￤ﾈﾨ￩ﾃﾛ￪ﾶﾁ￯﾿﾿  0
0xad8190dc0200  ￉ﾘ￩ﾃﾜ￪ﾶﾁ￯﾿﾿￉ﾘ￩ﾃﾜ￪ﾶﾁ￯﾿﾿    0
0xad8190dcd7e0  \$Directory     216
0xad8190dd4220  \$Directory     216
0xad8190dd43b0  \$Directory     216
0xad8190dd6160  \Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_neutral_split.scale-100_kzf8qxf38zg5c\Assets\Images\SkypeAppList.scale-100.png 216
0xad8190dd62f0  \Program Files\WindowsApps\Microsoft.XboxApp_48.49.31001.0_x64__8wekyb3d8bbwe\resources.pri     216
0xad8190dd6480  \Program Files\WindowsApps\Microsoft.XboxGamingOverlay_2.34.28001.0_neutral_split.scale-100_8wekyb3d8bbwe\resources.pri 216
0xad8190dd6610  \Program Files\WindowsApps\Microsoft.XboxGamingOverlay_2.34.28001.0_neutral_split.scale-100_8wekyb3d8bbwe\Assets\GameBar_AppList.scale-100.png  216
0xad8190dd67a0  \$Directory     216
0xad8190dd6c50  \$Directory     216
0xad8190dd7100          216
0xad8190dd86e0  \Endpoint       216
0xad8190dd9360  \$Directory     216
0xad8190dd9680  \$Directory     216
0xad8190dd9e50  \Endpoint       216
0xad8190e021e0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_1920.db        216
0xad8190e02500  \Windows\System32\ClipSVC.dll   216
0xad8190e02690  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_256.db        216
0xad8190e02b40  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_sr.db  216
0xad8190e03180  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_48.db  216
0xad8190e03630  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_768.db        216
0xad8190e03ae0  \$ConvertToNonresident  216
0xad8190e03c70  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_32.db  216
0xad8190e03e00  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_48.db 216
0xad8190e04120  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_256.db 216
0xad8190e042b0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_32.db 216
0xad8190e04440  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_1280.db        216
0xad8190e045d0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_16.db 216
0xad8190e04760  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_2560.db       216
0xad8190e048f0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad8190e04a80  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad8190e04c10  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_1920.db       216
0xad8190e050c0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_1280.db       216
0xad8190e05250  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_2560.db        216
0xad8190e053e0  \$Directory     216
0xad8190e05570  \$Directory     216
0xad8190e05890  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_wide_alternate.db      216
0xad8190e05bb0  \ProgramData\Microsoft\Windows\ClipSVC\tokens.dat       216
0xad8190e05d40  \$Directory     216
0xad8190e05ed0  \$Directory     216
0xad8190e06510  \Windows\System32\en-GB\AppXDeploymentServer.dll.mui    216
0xad8190e069c0  \$Directory     216
0xad8190e06ce0  \$Directory     216
0xad8190e06e70  \$Directory     216
0xad8190e07190  \Users\Tammam\AppData\Local\Temp\_iu14D2N.tmp   216
0xad8190e071c0  ￧ﾈﾘ￩ﾃﾠ￪ﾶﾁ￯﾿﾿￧ﾈﾘ￩ﾃﾠ￪ﾶﾁ￯﾿﾿  0
0xad8190e07320  \ProgramData\regid.1991-06.com.microsoft\regid.1991-06.com.microsoft_Windows-10-Pro.swidtag     216
0xad8190e07640  \$Directory     216
0xad8190e077d0  \$Directory     216
0xad8190e07c80  \$Directory     216
0xad8190e07e10  \Windows\System32\WindowsCodecsExt.dll  216
0xad8190e08130  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_custom_stream.db       216
0xad8190e082c0  \$PrepareToShrinkFileSize       216
0xad8190e08450  \$Directory     216
0xad8190e08c20  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8190e0cc30  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8190e0e080  \Users\Tammam\AppData\Local\Temp\~nsuA.tmp\Un_A.exe     216
0xad8190e0e210  \Windows\System32\quickassist.exe       216
0xad8190e0e3a0  \Windows\System32\en-GB\quickassist.exe.mui     216
0xad8190e0e530  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.XboxSpeechToTextOverlay_1.17.29001.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep     216
0xad8190e0e6c0  \Windows\SystemApps\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\AppxManifest.xml  216
0xad8190e0e850  \Windows\System32\mstsc.exe     216
0xad8190e0e9e0  ￤ﾠﾀￚﾉ￯﾿ﾽ￨ﾥﾉ￤ﾠﾀￖﾍ￮ﾳﾼ
￨ﾥﾉ￥ﾁﾆ￨ﾵﾈ￭ﾄﾅ￠ﾫﾬ￤ﾤﾀ￨ﾚﾉￂﾨ  216
0xad8190e0eb70  \Windows\System32\en-GB\psr.exe.mui     216
0xad8190e0ed00  \Windows\System32\SnippingTool.exe      216
0xad8190e0ee90  \ProgramData\Microsoft\Network\Downloader\edb.log       216
0xad8190e10180  ￇﾘ￩ﾃﾡ￪ﾶﾁ￯﾿﾿ￇﾘ￩ﾃﾡ￪ﾶﾁ￯﾿﾿    0
0xad8190e110f0  \Windows\System32\comres.dll    216
0xad8190e11280  \Windows\System32\WindowsPowerShell\v1.0\powershell.exe 216
0xad8190e11410  \Windows\System32\WindowsPowerShell\v1.0\en-US\powershell.exe.mui       216
0xad8190e115a0  \Windows\System32\FXSRESM.dll   216
0xad8190e11730  \Windows\System32\en-US\comres.dll.mui  216
0xad8190e11a50  \Windows\System32\miguiresource.dll     216
0xad8190e11be0  \Windows\System32\en-US\Windows.Web.Http.dll.mui        216
0xad8190e123b0  \Windows\System32\WsmAuto.dll   216
0xad8190e12860  \Windows\System32\pcwum.dll     216
0xad8190e12d10  \Endpoint       216
0xad8190e13350  \Windows\System32\WsmSvc.dll    216
0xad8190e13670  \Windows\System32\en-GB\smartscreen.exe.mui     216
0xad8190e13800  \ProgramData\Microsoft\Network\Downloader\edb.chk       216
0xad8190e13990  \Windows\System32\en-GB\crypt32.dll.mui 216
0xad8190e13e40  \Windows\System32\WsmRes.dll    216
0xad8190e14ac0  \ProgramData\Microsoft\Network\Downloader\qmgr.db       216
0xad8190e14de0  \Endpoint       216
0xad8190e16a00  \Endpoint       216
0xad8190e17360  \Users\Tammam\AppData\Local\Microsoft\Windows\WebCache\V01tmp.log       216
0xad8190e18300  \Endpoint       216
0xad8190e187b0  \$Directory     216
0xad8190e18940  \Endpoint       216
0xad8190e18ad0  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad8190e19110  \Windows\System32\ieframe.dll   216
0xad8190e19140  ￩ﾆﾘ￩ﾃﾡ￪ﾶﾁ￯﾿﾿￩ﾆﾘ￩ﾃﾡ￪ﾶﾁ￯﾿﾿  -30286
0xad8190e19430  \Windows\System32\en-US\KernelBase.dll.mui      216
0xad8190e19750  \Endpoint       216
0xad8190e19a70  \Windows\System32\stdole2.tlb   216
0xad8190e19d90  \Windows\WinSxS\amd64_microsoft.windows.common-controls_6595b64144ccf1df_6.0.19041.1110_none_60b5254171f9507e   216
0xad8190e1a0b0  \Windows\System32\en-US\mswsock.dll.mui 216
0xad8190e1a560  \Endpoint       216
0xad8190e1a880  \Endpoint       216
0xad8190e1aec0  \Windows\System32\en-US\msvfw32.dll.mui 216
0xad8190e1b1e0  ￦ﾈﾠ￯ﾭﾐ￢ﾇﾀ￯ﾭﾐ￦ﾌﾰ￯ﾭﾛ￪ﾉﾠ￯ﾭﾠ￫ﾎﾐ￯ﾭﾢ￉ﾀ￯ﾭﾖ￤ﾲﾰ￯ﾭﾘ￫ﾐﾐ￯ﾭﾢ￫ﾧﾰ￯ﾭﾬ￫ﾥﾠ￯ﾮﾟ￩ﾒﾐ￯ﾭﾜ￥ﾳﾐ￯ﾭﾒ￬ﾅﾠ￯ﾭﾥ￤ﾳﾠ￯ﾭﾘ￫ﾝﾰ￯ﾭﾯ￨ﾶﾰ￯ﾭﾐ￩ﾖﾠ￯ﾭﾐ￨ﾷﾰ￯ﾭﾐ￦ﾛﾰ￯ﾭﾐ￠ﾮﾰ￯ﾭﾠ￦ﾭﾐ￯ﾭﾢ￤ﾍﾰ￯ﾭﾝ￤ﾏﾠ￯ﾭﾝ￩ﾍﾀ￯ﾭﾬ￣ﾧﾠ￯ﾭﾚ￥ﾧﾰ￯ﾭﾡ￬ﾀﾐ￯ﾯﾊ￤ﾽﾐ￯ﾮﾍ￬ﾀﾰ￯ﾯﾊ￬ﾩﾰ￯ﾮﾗ￡ﾕﾰ￯ﾮﾍ￦ﾠﾐ￯ﾯ﾿￢ﾥﾰ￯ﾭﾯ￢ﾔﾐ￯ﾮﾎ￥ﾸﾐ￯ﾮﾹ￢ﾤﾐ￯ﾭﾐ￪ﾡﾠ￯ﾮﾕ￡ﾛﾰ￯ﾮﾥ￫ﾴﾐ￯ﾭﾬ￪ﾀﾐ￯ﾭﾬ￤ﾬﾰ￯ﾮﾍ￨ﾚﾸ￯ﾰﾂ￡ﾘﾀ￯ﾮﾎ￩ﾪﾐ￯ﾭﾬ￦ﾬﾀ￯ﾮﾑ￬ﾏﾀ￯ﾮﾘ￯ﾟﾠ￯ﾮﾞ￣ﾌﾰ￯ﾮﾢ￯ﾫﾀ￯ﾭﾟ￪ﾞﾰ￯ﾭﾬ      216
0xad8190e1b690  \Windows\System32\en-GB\mshtml.dll.mui  216
0xad8190e1b820  \Windows\System32\en-US\winmm.dll.mui   216
0xad8190e1bcd0  \Windows\System32\drivers\FWPKCLNT.SYS  216
0xad8190e1c310  \Windows\System32\en-GB\shell32.dll.mui 216
0xad8190e1c7c0  \Windows\System32\en-GB\ieframe.dll.mui 216
0xad8190e20320  \$Directory     216
0xad8190e204b0  \Windows\WinSxS\FileMaps\$$_systemapps_microsoft.creddialoghost_cw5n1h2txyewy_eb70173831f35b36.cdf-ms   216
0xad8190e20640  \$Directory     216
0xad8190e20960  \Windows\WinSxS\FileMaps\$$_systemapps_microsoft.windows.callingshellapp_cw5n1h2txyewy_c0246e5a4e3e550c.cdf-ms  216
0xad8190e20c80  \Windows\SystemApps\Microsoft.Windows.CapturePicker_cw5n1h2txyewy\CapturePicker.exe     216
0xad8190e2ea60  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad8190e31170  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_48.db  216
0xad8190e32110  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_48.db 216
0xad8190e330b0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_256.db        216
0xad8190e33240  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_idx.db        216
0xad8190e333d0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_32.db  216
0xad8190e33a10  \Windows\Prefetch\NET1.EXE-091D8149.pf  216
0xad8190e33ba0  \Windows\SysWOW64\samcli.dll    216
0xad8190e370c0  \Program Files\WindowsApps\Microsoft.MSPaint_6.1907.29027.0_x64__8wekyb3d8bbwe\PaintStudio.View.exe     216
0xad8190e37570          216
0xad8190e37890  \Program Files\WindowsApps\Microsoft.StorePurchaseApp_11811.1001.18.0_x64__8wekyb3d8bbwe\StoreExperienceHost.exe        216
0xad8190e38510  \Windows\System32\en-GB\user32.dll.mui  216
0xad8190e3a2c0  \Users\Tammam\AppData\Local\Microsoft\Windows\Caches\{3DA71D5A-20CC-432F-A115-DFE92379E91F}.3.ver0x000000000000001a.db  216
0xad8190e3bbc0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd        216
0xad8190e3e5f0  \Users\Tammam\Desktop\memdump.mem       216
0xad8190e3e910  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_idx.db 216
0xad8190e3fbd0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\iconcache_16.db  216
0xad8190e40080  \$ConvertToNonresident  216
0xad8190e40210  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Libraries\desktop.ini   216
0xad8190e431e0  \Windows\servicing\Packages\Package_4_for_KB5016705~31bf3856ad364e35~amd64~~19041.1940.1.0.mum  216
0xad8190e43370  \Windows\servicing\Packages\Package_5_for_KB5016705~31bf3856ad364e35~amd64~~19041.1940.1.0.mum  216
0xad8190e43500  \Windows\servicing\Packages\Package_15_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e43690  \Registry\Machine\System\CurrentControlSet\Control\     216
0xad8190e439b0  \Windows\servicing\Packages\Package_16_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e43b40  ￣ﾹﾸ￡ﾊﾀ￫ﾺﾅ￯﾿﾿ISTRￃﾀ     216
0xad8190e43cd0  ￧ﾜﾀ￠ﾲﾇ￫ﾺﾅ￯﾿﾿ice\PhysicalMemory        216
0xad8190e43e60  \Windows\servicing\Packages\Package_18_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e44180  ￤ﾊﾸ￡ﾊﾀ￫ﾺﾅ￯﾿﾿EM\Cￃﾀ     216
0xad8190e44310  \Windows\servicing\Packages\Package_12_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e444a0  System\CurrentControlSet\Services\Tcpip6\Parameters\Interfaces\{fc9074c9-f76a-11ed-9cee-806e6f  216
0xad8190e44630  \Windows\servicing\Packages\Package_21_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e447c0  \Windows\servicing\Packages\Package_14_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e44950  \Windows\servicing\Packages\Package_10_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e44ae0  \Windows\servicing\Packages\Package_11_for_KB5014032~31bf3856ad364e35~amd64~~19041.1704.1.4.mum 216
0xad8190e44c70          216
0xad8190e44e00  ￢ﾏﾨ￡ﾊﾀ￫ﾺﾅ￯﾿﾿ISTRￃﾀ      216
0xad8190e46570  \wkssvc 216
0xad8190e46700  \$Directory     216
0xad8190e476a0  \$Directory     216
0xad8190e484b0  \$Directory     216
0xad8190e49770  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.ECApp_10.0.19041.1023_neutral__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep        216
0xad8190e49900  \$Directory     216
0xad8190e49a90  \$Directory     216
0xad8190e49c20  \Windows\System32\Windows.UI.CredDialogController.dll   216
0xad8190e49db0  \Windows\System32\en-GB\Windows.UI.CredDialogController.dll.mui 216
0xad8190e4a0d0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd        216
0xad8190e4a3f0  \$Directory     216
0xad8190e4a580  \$Directory     216
0xad8190e4a710  \$Directory     216
0xad8190e4a8a0  \$Directory     216
0xad8190e4aa30  \$Directory     216
0xad8190e4ad50  \$Directory     216
0xad8190e4b520  \$Directory     216
0xad8190e4b6b0  \$Directory     216
0xad8190e4b840  \$Directory     216
0xad8190e4b9d0  \$Directory     216
0xad8190e4d140  \Windows\rescache\_merged\3246022523\3520149031.pri     216
0xad8190e4d2d0  \Windows\System32\Windows.UI.Cred.dll   216
0xad8190e4d460  \Windows\System32\FontGlyphAnimator.dll 216
0xad8190e4d5f0  \ProgramData\Microsoft\Windows\Start Menu\Programs\Administrative Tools\desktop.ini     216
0xad8190e4d780  \ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp\desktop.ini  216
0xad8190e4d910  \Windows\System32\Windows.Internal.UI.Logon.ProxyStub.dll       216
0xad8190e4dc30  \Windows\System32\Windows.UI.XamlHost.dll       216
0xad8190e4ddc0  \$Directory     216
0xad8190e4e8b0  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_48.db 216
0xad8190e4f210  \Windows\ServiceProfiles\LocalService\AppData\Local\FontCache\FontCache-S-1-5-18.datt   216
0xad8190e4f3a0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Getstarted_8.2.22942.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep   216
0xad8190e4f530  \Windows\SystemResources\Windows.UI.Cred\pris\Windows.UI.Cred.en-GB.pri 216
0xad8190e4f6c0  \Windows\SystemResources\Windows.UI.Cred\Windows.UI.Cred.pri    216
0xad8190e4f9e0  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.CloudExperienceHost_10.0.19041.1266_neutral_neutral_cw5n1h2txyewy\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep   216
0xad8190e4fb70  \Windows\SystemApps\Microsoft.Windows.CloudExperienceHost_cw5n1h2txyewy\AppxManifest.xml        216
0xad8190e4fe90  \$Directory     216
0xad8190e501e0  ￈ﾸ￩ﾃﾥ￪ﾶﾁ￯﾿﾿￈ﾸ￩ﾃﾥ￪ﾶﾁ￯﾿﾿    0
0xad8190e520f0  \Program Files\WindowsApps\Microsoft.ScreenSketch_10.1907.2471.0_x64__8wekyb3d8bbwe\AppxManifest.xml    216
0xad8190e52280  \$Directory     216
0xad8190e52410  \Program Files\WindowsApps\Microsoft.MixedReality.Portal_2000.19081.1301.0_x64__8wekyb3d8bbwe\AppxManifest.xml  216
0xad8190e52730  \Windows\SystemApps\Microsoft.Windows.AppRep.ChxApp_cw5n1h2txyewy\appxmanifest.xml      216
0xad8190e528c0  \Windows\System32\Windows.Devices.Bluetooth.dll 216
0xad8190e52a50  \Program Files\WindowsApps\Microsoft.Microsoft3DViewer_6.1908.2042.0_x64__8wekyb3d8bbwe\AppxManifest.xml        216
0xad8190e52be0  \$Directory     216
0xad8190e52d70  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.Windows.OOBENetworkCaptivePortal_10.0.19041.1023_neutral__cw5n1h2txyewy\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep     216
0xad8190e541c0  \ProgramData\Microsoft\Windows\AppRepository\StateRepository-Machine.srd        216
0xad8190e54b20  \Windows\System32\Windows.Networking.Vpn.dll    216
0xad8190e55160  \Windows\SystemApps\Microsoft.Windows.OOBENetworkCaptivePortal_cw5n1h2txyewy\AppxManifest.xml   216
0xad8190e552f0  \Windows\rescache\_merged\263715782\3173778026.pri      216
0xad8190e55480  \CMApi  216
0xad8190e55610  \Windows\System32\CapabilityAccessHandlers.dll  216
0xad8190e557a0  \$Directory     216
0xad8190e55ac0  \Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\AppxManifest.xml     216
0xad8190e56100  \Program Files\WindowsApps\microsoft.windowscommunicationsapps_16005.11629.20316.0_x64__8wekyb3d8bbwe\images\HxMailAppList.targetsize-24_altform-unplated.png   216
0xad8190e56290  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.WindowsCalculator_10.1906.55.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep   216
0xad8190e565b0  \Users\Tammam\AppData\Roaming\Microsoft\Windows\Start Menu\desktop.ini  216
0xad8190e56740  \Program Files\WindowsApps\Microsoft.WindowsCalculator_10.1906.55.0_x64__8wekyb3d8bbwe\AppxManifest.xml 216
0xad8190e568d0  \Windows\System32\rundll32.exe  216
0xad8190e56d80  \ProgramData\Microsoft\Windows\AppRepository\Packages\Microsoft.WindowsCamera_2018.826.98.0_x64__8wekyb3d8bbwe\S-1-5-21-840593280-79856485-2990465700-1000.pckgdep      216
0xad8190e5c500  \Users\Tammam\AppData\Local\Microsoft\Windows\Explorer\thumbcache_256.db        216
0xad8190e60220  ￉ﾸ￩ﾃﾦ￪ﾶﾁ￯﾿﾿￉ﾸ￩ﾃﾦ￪ﾶﾁ￯﾿﾿    0
0xad8190e64e80  ￤ﾅﾞ￤ﾅﾝ￥ﾽﾜ￥ﾭﾞ￬ﾍﾝ￨ﾍﾈ￢ﾣﾬ￨ﾵﾈ￨ﾈﾅ￯﾿﾿￤ﾣ﾿￬ﾒﾃ￬ﾌﾨ￬ﾳﾌ￬ﾳﾌ￬ﾳﾌ￤ﾡﾓ￮ﾲﾃ￤ﾠﾠￆﾋ￫ﾥﾈ  216
0xbe8508d041a0  \$ConvertToNonresident  216
0xbe8508d04650  \$Directory     216
0xbe8508d04970  \Windows\System32\SecurityCenterBrokerPS.dll    216
0xbe8508d04b00  \$Directory     216
0xbe8508d04c90  \$Directory     216
0xbe8508d04e20  \Windows\System32       216
0xbe850e1e01e0  ￨ﾈﾸ￨﾿ﾂ￪ﾶﾁ￯﾿﾿￨ﾈﾸ￨﾿ﾂ￪ﾶﾁ￯﾿﾿  0

┌──(kali㉿kali)-[~/Downloads]
└─$ strings MemoryDump.mem > test.txt 

┌──(kali㉿kali)-[~/Downloads]
└─$ grep 77.91.124.20 test.txt  
http://77.91.124.20/ E
77.91.124.20/stor 
http://77.91.124.20/store/gamel
ttp://77.91.124.20/store/games/i
77.91.124.20
http://77.91.124.20/ E
http://77.91.124.20/DSC01491/
77.91.124.20
http://77.91.124.20/DSC01491/
http://77.91.124.20/store/games/index.php
77.91.124.20
77.91.124.20
77.91.124.20
77.91.124.20
77.91.124.20
http://77.91.124.20/store/games/index.php
http://77.91.124.20/store/games/index.php
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

 - https://www.virustotal.com/gui/file/8d5d5bbdccb82a10ac28e2779ba0821f12da3e1f08f03ec467ce213a6fccf38c
     - 32 / 75
     - Popular threat label: trojan.mars/stealer
 - https://www.virustotal.com/gui/ip-address/77.91.124.20/detection
     - 13 / 94
     - Activity related to REDLINE - according to source Cluster25 - 1 year ago - This IPV4 is used by REDLINE

1. What is the name of the suspicious process ? oneetx.exe
2. What is the child process name of the suspicious process ? rundll32.exe
3. What is the memory protection applied to the suspicious process memory region ? PAGE_EXECUTE_READWRITE
4. What is the name of the process responsible for the VPN connection ? outline.exe
5. What is the attacker's IP address ? 77.91.124.20
6. Based on the previous artifacts. What is the name of the malware family ? RedLine Stealer
7. What is the full URL of the PHP file that the attacker visited ? http://77.91.124.20/store/games/index.php
8. What is the full path of the malicious executable ? C:\Users\Tammam\AppData\Local\Temp\c3912af058\oneetx.exe