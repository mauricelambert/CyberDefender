# Ramnit

```
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.info
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Variable        Value

Kernel Base     0xf80049400000
DTB     0x1ad000
Symbols file:///home/kali/.local/lib/python3.11/site-packages/volatility3/symbols/windows/ntkrnlmp.pdb/68A17FAF3012B7846079AEECDBE0A583-1.json.xz
Is64Bit True
IsPAE   False
layer_name      0 WindowsIntel32e
memory_layer    1 WindowsCrashDump64Layer
base_layer      2 FileLayer
KdDebuggerDataBlock     0xf8004a000b20
NTBuildLab      19041.1.amd64fre.vb_release.1912
CSDVersion      0
KdVersionBlock  0xf8004a00f398
Major/Minor     15.19041
MachineType     34404
KeNumberProcessors      4
SystemTime      2024-02-01 19:54:11
NtSystemRoot    C:\Windows
NtProductType   NtProductWinNt
NtMajorVersion  10
NtMinorVersion  0
PE MajorOperatingSystemVersion  10
PE MinorOperatingSystemVersion  0
PE Machine      34404
PE TimeDateStamp        Wed Jun 28 04:14:26 1995
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.pstree
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime

4       0       System  0xca82b0e88040  165     -       N/A     False   2024-02-01 19:48:22.000000      N/A
* 320   4       smss.exe        0xca82b1a95040  2       -       N/A     False   2024-02-01 19:48:22.000000      N/A
* 108   4       Registry        0xca82b0eeb080  4       -       N/A     False   2024-02-01 19:48:15.000000      N/A
* 1828  4       MemCompression  0xca82b39b9040  34      -       N/A     False   2024-02-01 19:48:24.000000      N/A
448     440     csrss.exe       0xca82b1f68080  11      -       0       False   2024-02-01 19:48:23.000000      N/A
524     440     wininit.exe     0xca82b2843080  2       -       0       False   2024-02-01 19:48:23.000000      N/A
* 676   524     lsass.exe       0xca82b2923080  10      -       0       False   2024-02-01 19:48:23.000000      N/A
* 660   524     services.exe    0xca82b28e9080  8       -       0       False   2024-02-01 19:48:23.000000      N/A
** 2564 660     spoolsv.exe     0xca82b3c5b200  8       -       0       False   2024-02-01 19:48:25.000000      N/A
** 5132 660     svchost.exe     0xca82b7752280  9       -       0       False   2024-02-01 19:48:28.000000      N/A
** 3104 660     svchost.exe     0xca82b7229080  12      -       0       False   2024-02-01 19:48:26.000000      N/A
** 1068 660     svchost.exe     0xca82b3115300  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2092 660     svchost.exe     0xca82b0f38080  13      -       0       False   2024-02-01 19:48:25.000000      N/A
*** 7272        2092    audiodg.exe     0xca82b8308080  5       -       0       False   2024-02-01 19:48:49.000000      N/A
** 2612 660     svchost.exe     0xca82b3ca22c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3128 660     svchost.exe     0xca82b3e6b080  7       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3160 660     svchost.exe     0xca82b3e9f2c0  2       -       0       False   2024-02-01 19:48:25.000000      N/A
** 5220 660     svchost.exe     0xca82b77792c0  5       -       1       False   2024-02-01 19:48:28.000000      N/A
** 1644 660     svchost.exe     0xca82b38c7300  3       -       0       False   2024-02-01 19:48:24.000000      N/A
** 3692 660     svchost.exe     0xca82b7061280  6       -       0       False   2024-02-01 19:48:25.000000      N/A
*** 3936        3692    ctfmon.exe      0xca82b7107240  11      -       1       False   2024-02-01 19:48:25.000000      N/A
** 6252 660     SearchIndexer.  0xca82b7daa0c0  16      -       0       False   2024-02-01 19:48:30.000000      N/A
*** 8696        6252    SearchProtocol  0xca82b8c08300  9       -       0       False   2024-02-01 19:53:28.000000      N/A
*** 3004        6252    SearchFilterHo  0xca82b1c74300  4       -       0       False   2024-02-01 19:53:28.000000      N/A
** 1136 660     svchost.exe     0xca82b313e300  8       -       0       False   2024-02-01 19:48:24.000000      N/A
** 1144 660     svchost.exe     0xca82b313f300  12      -       0       False   2024-02-01 19:48:24.000000      N/A
*** 3152        1144    taskhostw.exe   0xca82b7681280  7       -       1       False   2024-02-01 19:48:27.000000      N/A
*** 3116        1144    taskhostw.exe   0xca82b3e6a300  8       -       1       False   2024-02-01 19:48:25.000000      N/A
*** 7500        1144    MicrosoftEdgeU  0xca82b79e5080  3       -       0       True    2024-02-01 19:51:24.000000      N/A
** 1156 660     svchost.exe     0xca82b3140080  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 3208 660     svchost.exe     0xca82b3ed6280  3       -       0       False   2024-02-01 19:48:25.000000      N/A
** 1164 660     svchost.exe     0xca82b3153280  3       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2704 660     svchost.exe     0xca82b3cbb300  5       -       0       False   2024-02-01 19:48:25.000000      N/A
** 1172 660     svchost.exe     0xca82b3152080  4       -       0       False   2024-02-01 19:48:24.000000      N/A
** 1684 660     svchost.exe     0xca82b390c300  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 4760 660     svchost.exe     0xca82b7757280  4       -       0       False   2024-02-01 19:48:28.000000      N/A
** 3228 660     svchost.exe     0xca82b7682080  3       -       0       False   2024-02-01 19:48:28.000000      N/A
** 3248 660     VGAuthService.  0xca82b3edd300  3       -       0       False   2024-02-01 19:48:25.000000      N/A
** 4276 660     dllhost.exe     0xca82b7320280  15      -       0       False   2024-02-01 19:48:26.000000      N/A
** 1716 660     svchost.exe     0xca82b39042c0  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 3256 660     vm3dservice.ex  0xca82b3edb0c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A
*** 3544        3256    vm3dservice.ex  0xca82b3fce200  6       -       1       False   2024-02-01 19:48:25.000000      N/A
** 1724 660     svchost.exe     0xca82b3920080  6       -       0       False   2024-02-01 19:48:24.000000      N/A
** 4796 660     svchost.exe     0xca82b758d300  7       -       0       False   2024-02-01 19:48:26.000000      N/A
** 2244 660     svchost.exe     0xca82b0e970c0  10      -       0       False   2024-02-01 19:48:25.000000      N/A
** 1740 660     svchost.exe     0xca82b3907080  4       -       0       False   2024-02-01 19:48:24.000000      N/A
** 7380 660     svchost.exe     0xca82b79841c0  5       -       0       False   2024-02-01 19:49:00.000000      N/A
** 2776 660     svchost.exe     0xca82b3d1c2c0  7       -       1       False   2024-02-01 19:48:25.000000      N/A
** 3288 660     wlms.exe        0xca82b3ef1240  3       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3296 660     vmtoolsd.exe    0xca82b3ef4280  12      -       0       False   2024-02-01 19:48:25.000000      N/A
** 740  660     svchost.exe     0xca82b30c7240  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 4836 660     msdtc.exe       0xca82b75a7280  12      -       0       False   2024-02-01 19:48:26.000000      N/A
** 2280 660     svchost.exe     0xca82b0fc0080  3       -       0       False   2024-02-01 19:48:25.000000      N/A
** 1260 660     svchost.exe     0xca82b318f2c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2288 660     svchost.exe     0xca82b0fbe080  5       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3832 660     svchost.exe     0xca82b8b352c0  6       -       1       False   2024-02-01 19:50:05.000000      N/A
** 3852 660     svchost.exe     0xca82b1c90240  13      -       0       False   2024-02-01 19:48:25.000000      N/A
** 2328 660     svchost.exe     0xca82b0fb1080  9       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3356 660     svchost.exe     0xca82b3efa240  8       -       0       False   2024-02-01 19:48:25.000000      N/A
** 7968 660     svchost.exe     0xca82b8ba72c0  4       -       0       False   2024-02-01 19:50:05.000000      N/A
** 808  660     svchost.exe     0xca82b299a240  15      -       0       False   2024-02-01 19:48:24.000000      N/A
*** 4492        808     WmiPrvSE.exe    0xca82b7424280  13      -       0       False   2024-02-01 19:48:26.000000      N/A
*** 7948        808     RuntimeBroker.  0xca82b87e5200  3       -       1       False   2024-02-01 19:49:08.000000      N/A
*** 8848        808     RuntimeBroker.  0xca82b8bd5080  1       -       1       False   2024-02-01 19:49:36.000000      N/A
*** 5912        808     WWAHost.exe     0xca82b8b86080  34      -       1       False   2024-02-01 19:49:19.000000      N/A
*** 8728        808     WinStore.App.e  0xca82b7df4080  11      -       1       False   2024-02-01 19:49:34.000000      N/A
*** 7068        808     RuntimeBroker.  0xca82b81d42c0  7       -       1       False   2024-02-01 19:48:31.000000      N/A
*** 5676        808     StartMenuExper  0xca82b78c4080  12      -       1       False   2024-02-01 19:48:30.000000      N/A
*** 2220        808     RuntimeBroker.  0xca82b896d340  6       -       1       False   2024-02-01 19:52:27.000000      N/A
*** 2608        808     ShellExperienc  0xca82b880b340  18      -       1       False   2024-02-01 19:52:26.000000      N/A
*** 6964        808     LockApp.exe     0xca82b7dca080  12      -       1       False   2024-02-01 19:48:31.000000      N/A
*** 4792        808     SkypeApp.exe    0xca82b88020c0  13      -       1       False   2024-02-01 19:49:06.000000      N/A
*** 7484        808     smartscreen.ex  0xca82b82d0340  17      -       1       False   2024-02-01 19:48:41.000000      N/A
*** 5948        808     RuntimeBroker.  0xca82b7a9b080  7       -       1       False   2024-02-01 19:48:30.000000      N/A
*** 6216        808     RuntimeBroker.  0xca82b7b14240  15      -       1       False   2024-02-01 19:48:30.000000      N/A
*** 6984        808     WmiPrvSE.exe    0xca82b8046080  7       -       0       False   2024-02-01 19:48:46.000000      N/A
*** 7112        808     ApplicationFra  0xca82b8ba2080  3       -       1       False   2024-02-01 19:49:19.000000      N/A
*** 2128        808     SearchApp.exe   0xca82b7b10080  35      -       1       False   2024-02-01 19:48:30.000000      N/A
*** 8420        808     dllhost.exe     0xca82b8e7b300  6       -       1       False   2024-02-01 19:49:21.000000      N/A
*** 2928        808     RuntimeBroker.  0xca82b82d80c0  6       -       1       False   2024-02-01 19:48:32.000000      N/A
*** 5624        808     RuntimeBroker.  0xca82b8b182c0  1       -       1       False   2024-02-01 19:49:19.000000      N/A
** 5932 660     svchost.exe     0xca82b7b0a0c0  10      -       0       False   2024-02-01 19:48:30.000000      N/A
** 2864 660     svchost.exe     0xca82b3d432c0  6       -       1       False   2024-02-01 19:48:25.000000      N/A
** 1844 660     svchost.exe     0xca82b39bb240  3       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2872 660     svchost.exe     0xca82b3e68240  7       -       0       False   2024-02-01 19:48:25.000000      N/A
** 2876 660     svchost.exe     0xca82b3d55240  22      -       0       False   2024-02-01 19:48:25.000000      N/A
*** 2964        2876    WMIADAP.exe     0xca82b8b0f340  4       -       0       False   2024-02-01 19:52:25.000000      N/A
** 4416 660     svchost.exe     0xca82b7406240  34      -       0       False   2024-02-01 19:48:26.000000      N/A
** 2384 660     svchost.exe     0xca82b0f69080  4       -       0       False   2024-02-01 19:48:25.000000      N/A
** 3420 660     svchost.exe     0xca82b3f8f2c0  4       -       0       False   2024-02-01 19:48:25.000000      N/A
** 2912 660     svchost.exe     0xca82b3d8e240  5       -       0       False   2024-02-01 19:48:25.000000      N/A
** 6500 660     svchost.exe     0xca82b84cc080  3       -       0       False   2024-02-01 19:48:49.000000      N/A
** 1384 660     svchost.exe     0xca82b38042c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2920 660     svchost.exe     0xca82b3d90300  5       -       0       False   2024-02-01 19:48:25.000000      N/A
** 6504 660     svchost.exe     0xca82b7b16240  4       -       0       False   2024-02-01 19:48:30.000000      N/A
** 1916 660     svchost.exe     0xca82b3a30280  4       -       0       False   2024-02-01 19:48:24.000000      N/A
** 7040 660     SgrmBroker.exe  0xca82b8f85340  8       -       0       False   2024-02-01 19:50:26.000000      N/A
** 1420 660     svchost.exe     0xca82b3817240  5       -       0       False   2024-02-01 19:48:24.000000      N/A
*** 2760        1420    sihost.exe      0xca82b3d1a280  11      -       1       False   2024-02-01 19:48:25.000000      N/A
** 1932 660     svchost.exe     0xca82b3a322c0  7       -       0       False   2024-02-01 19:48:25.000000      N/A
** 1944 660     svchost.exe     0xca82b3a362c0  8       -       0       False   2024-02-01 19:48:25.000000      N/A
** 2972 660     svchost.exe     0xca82b3dae300  7       -       0       False   2024-02-01 19:48:25.000000      N/A
** 7580 660     SecurityHealth  0xca82b8586240  14      -       0       False   2024-02-01 19:48:41.000000      N/A
** 928  660     svchost.exe     0xca82b29be2c0  7       -       0       False   2024-02-01 19:48:24.000000      N/A
** 1452 660     svchost.exe     0xca82b3855300  6       -       0       False   2024-02-01 19:48:24.000000      N/A
** 2988 660     svchost.exe     0xca82b3dd8240  11      -       0       False   2024-02-01 19:48:25.000000      N/A
** 2484 660     svchost.exe     0xca82b3b382c0  17      -       0       False   2024-02-01 19:48:25.000000      N/A
** 2996 660     svchost.exe     0xca82b3dda2c0  15      -       0       False   2024-02-01 19:48:25.000000      N/A
** 6080 660     svchost.exe     0xca82b742b340  0       -       0       False   2024-02-01 19:51:24.000000      2024-02-01 19:51:30.000000 
** 2500 660     svchost.exe     0xca82b3be80c0  12      -       0       False   2024-02-01 19:48:25.000000      N/A
** 2004 660     svchost.exe     0xca82b3b2c300  3       -       0       False   2024-02-01 19:48:25.000000      N/A
** 984  660     svchost.exe     0xca82b3038240  5       -       0       False   2024-02-01 19:48:24.000000      N/A
** 5592 660     svchost.exe     0xca82b81ef2c0  4       -       0       False   2024-02-01 19:48:31.000000      N/A
** 3040 660     svchost.exe     0xca82b3df5080  6       -       0       False   2024-02-01 19:48:25.000000      N/A
** 2544 660     svchost.exe     0xca82b8e84340  9       -       0       False   2024-02-01 19:50:26.000000      N/A
* 844   524     fontdrvhost.ex  0xca82b299d080  6       -       0       False   2024-02-01 19:48:24.000000      N/A
532     516     csrss.exe       0xca82b287f140  13      -       1       False   2024-02-01 19:48:23.000000      N/A
624     516     winlogon.exe    0xca82b28cb080  4       -       1       False   2024-02-01 19:48:23.000000      N/A
* 364   624     LogonUI.exe     0xca82b30a2080  0       -       1       False   2024-02-01 19:48:24.000000      2024-02-01 19:48:37.000000 
* 372   624     dwm.exe 0xca82b30a3080  14      -       1       False   2024-02-01 19:48:24.000000      N/A
* 4508  624     userinit.exe    0xca82b7426340  0       -       1       False   2024-02-01 19:48:26.000000      2024-02-01 19:48:52.000000 
** 4568 4508    explorer.exe    0xca82b7440340  55      -       1       False   2024-02-01 19:48:26.000000      N/A
*** 7780        4568    OneDrive.exe    0xca82b814a0c0  21      -       1       True    2024-02-01 19:48:42.000000      N/A
*** 7540        4568    SecurityHealth  0xca82b7858080  3       -       1       False   2024-02-01 19:48:41.000000      N/A
*** 7684        4568    vmtoolsd.exe    0xca82b7dbe080  8       -       1       False   2024-02-01 19:48:41.000000      N/A
*** 4628        4568    ChromeSetup.ex  0xca82b830a300  4       -       1       True    2024-02-01 19:48:50.000000      N/A
* 836   624     fontdrvhost.ex  0xca82b299c140  6       -       1       False   2024-02-01 19:48:24.000000      N/A
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.pslist
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4       0       System  0xca82b0e88040  165     -       N/A     False   2024-02-01 19:48:22.000000      N/A     Disabled
108     4       Registry        0xca82b0eeb080  4       -       N/A     False   2024-02-01 19:48:15.000000      N/A     Disabled
320     4       smss.exe        0xca82b1a95040  2       -       N/A     False   2024-02-01 19:48:22.000000      N/A     Disabled
448     440     csrss.exe       0xca82b1f68080  11      -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
524     440     wininit.exe     0xca82b2843080  2       -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
532     516     csrss.exe       0xca82b287f140  13      -       1       False   2024-02-01 19:48:23.000000      N/A     Disabled
624     516     winlogon.exe    0xca82b28cb080  4       -       1       False   2024-02-01 19:48:23.000000      N/A     Disabled
660     524     services.exe    0xca82b28e9080  8       -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
676     524     lsass.exe       0xca82b2923080  10      -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
808     660     svchost.exe     0xca82b299a240  15      -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
836     624     fontdrvhost.ex  0xca82b299c140  6       -       1       False   2024-02-01 19:48:24.000000      N/A     Disabled
844     524     fontdrvhost.ex  0xca82b299d080  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
928     660     svchost.exe     0xca82b29be2c0  7       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
984     660     svchost.exe     0xca82b3038240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
364     624     LogonUI.exe     0xca82b30a2080  0       -       1       False   2024-02-01 19:48:24.000000      2024-02-01 19:48:37.000000      Disabled
372     624     dwm.exe 0xca82b30a3080  14      -       1       False   2024-02-01 19:48:24.000000      N/A     Disabled
740     660     svchost.exe     0xca82b30c7240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1068    660     svchost.exe     0xca82b3115300  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1136    660     svchost.exe     0xca82b313e300  8       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1144    660     svchost.exe     0xca82b313f300  12      -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1156    660     svchost.exe     0xca82b3140080  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1164    660     svchost.exe     0xca82b3153280  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1172    660     svchost.exe     0xca82b3152080  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1260    660     svchost.exe     0xca82b318f2c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1384    660     svchost.exe     0xca82b38042c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1420    660     svchost.exe     0xca82b3817240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1452    660     svchost.exe     0xca82b3855300  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1644    660     svchost.exe     0xca82b38c7300  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1684    660     svchost.exe     0xca82b390c300  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1716    660     svchost.exe     0xca82b39042c0  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1724    660     svchost.exe     0xca82b3920080  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1740    660     svchost.exe     0xca82b3907080  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1828    4       MemCompression  0xca82b39b9040  34      -       N/A     False   2024-02-01 19:48:24.000000      N/A     Disabled
1844    660     svchost.exe     0xca82b39bb240  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1916    660     svchost.exe     0xca82b3a30280  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1932    660     svchost.exe     0xca82b3a322c0  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
1944    660     svchost.exe     0xca82b3a362c0  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2004    660     svchost.exe     0xca82b3b2c300  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2092    660     svchost.exe     0xca82b0f38080  13      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2244    660     svchost.exe     0xca82b0e970c0  10      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2280    660     svchost.exe     0xca82b0fc0080  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2288    660     svchost.exe     0xca82b0fbe080  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2328    660     svchost.exe     0xca82b0fb1080  9       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2384    660     svchost.exe     0xca82b0f69080  4       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2484    660     svchost.exe     0xca82b3b382c0  17      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2500    660     svchost.exe     0xca82b3be80c0  12      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2564    660     spoolsv.exe     0xca82b3c5b200  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2612    660     svchost.exe     0xca82b3ca22c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2704    660     svchost.exe     0xca82b3cbb300  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2760    1420    sihost.exe      0xca82b3d1a280  11      -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2776    660     svchost.exe     0xca82b3d1c2c0  7       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2864    660     svchost.exe     0xca82b3d432c0  6       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2876    660     svchost.exe     0xca82b3d55240  22      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2912    660     svchost.exe     0xca82b3d8e240  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2920    660     svchost.exe     0xca82b3d90300  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2972    660     svchost.exe     0xca82b3dae300  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2988    660     svchost.exe     0xca82b3dd8240  11      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2996    660     svchost.exe     0xca82b3dda2c0  15      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3040    660     svchost.exe     0xca82b3df5080  6       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2872    660     svchost.exe     0xca82b3e68240  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3116    1144    taskhostw.exe   0xca82b3e6a300  8       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3128    660     svchost.exe     0xca82b3e6b080  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3160    660     svchost.exe     0xca82b3e9f2c0  2       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3208    660     svchost.exe     0xca82b3ed6280  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3248    660     VGAuthService.  0xca82b3edd300  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3256    660     vm3dservice.ex  0xca82b3edb0c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3288    660     wlms.exe        0xca82b3ef1240  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3296    660     vmtoolsd.exe    0xca82b3ef4280  12      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3356    660     svchost.exe     0xca82b3efa240  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3420    660     svchost.exe     0xca82b3f8f2c0  4       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3544    3256    vm3dservice.ex  0xca82b3fce200  6       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3692    660     svchost.exe     0xca82b7061280  6       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3852    660     svchost.exe     0xca82b1c90240  13      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3936    3692    ctfmon.exe      0xca82b7107240  11      -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3104    660     svchost.exe     0xca82b7229080  12      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4276    660     dllhost.exe     0xca82b7320280  15      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4416    660     svchost.exe     0xca82b7406240  34      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4492    808     WmiPrvSE.exe    0xca82b7424280  13      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4508    624     userinit.exe    0xca82b7426340  0       -       1       False   2024-02-01 19:48:26.000000      2024-02-01 19:48:52.000000      Disabled
4568    4508    explorer.exe    0xca82b7440340  55      -       1       False   2024-02-01 19:48:26.000000      N/A     Disabled
4796    660     svchost.exe     0xca82b758d300  7       -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4836    660     msdtc.exe       0xca82b75a7280  12      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
3152    1144    taskhostw.exe   0xca82b7681280  7       -       1       False   2024-02-01 19:48:27.000000      N/A     Disabled
3228    660     svchost.exe     0xca82b7682080  3       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
4760    660     svchost.exe     0xca82b7757280  4       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
5132    660     svchost.exe     0xca82b7752280  9       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
5220    660     svchost.exe     0xca82b77792c0  5       -       1       False   2024-02-01 19:48:28.000000      N/A     Disabled
5676    808     StartMenuExper  0xca82b78c4080  12      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
5932    660     svchost.exe     0xca82b7b0a0c0  10      -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
5948    808     RuntimeBroker.  0xca82b7a9b080  7       -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
2128    808     SearchApp.exe   0xca82b7b10080  35      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
6216    808     RuntimeBroker.  0xca82b7b14240  15      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
6252    660     SearchIndexer.  0xca82b7daa0c0  16      -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
6504    660     svchost.exe     0xca82b7b16240  4       -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
6964    808     LockApp.exe     0xca82b7dca080  12      -       1       False   2024-02-01 19:48:31.000000      N/A     Disabled
7068    808     RuntimeBroker.  0xca82b81d42c0  7       -       1       False   2024-02-01 19:48:31.000000      N/A     Disabled
5592    660     svchost.exe     0xca82b81ef2c0  4       -       0       False   2024-02-01 19:48:31.000000      N/A     Disabled
2928    808     RuntimeBroker.  0xca82b82d80c0  6       -       1       False   2024-02-01 19:48:32.000000      N/A     Disabled
7484    808     smartscreen.ex  0xca82b82d0340  17      -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
7540    4568    SecurityHealth  0xca82b7858080  3       -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
7580    660     SecurityHealth  0xca82b8586240  14      -       0       False   2024-02-01 19:48:41.000000      N/A     Disabled
7684    4568    vmtoolsd.exe    0xca82b7dbe080  8       -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
7780    4568    OneDrive.exe    0xca82b814a0c0  21      -       1       True    2024-02-01 19:48:42.000000      N/A     Disabled
6984    808     WmiPrvSE.exe    0xca82b8046080  7       -       0       False   2024-02-01 19:48:46.000000      N/A     Disabled
6500    660     svchost.exe     0xca82b84cc080  3       -       0       False   2024-02-01 19:48:49.000000      N/A     Disabled
7272    2092    audiodg.exe     0xca82b8308080  5       -       0       False   2024-02-01 19:48:49.000000      N/A     Disabled
4628    4568    ChromeSetup.ex  0xca82b830a300  4       -       1       True    2024-02-01 19:48:50.000000      N/A     Disabled
7380    660     svchost.exe     0xca82b79841c0  5       -       0       False   2024-02-01 19:49:00.000000      N/A     Disabled
4792    808     SkypeApp.exe    0xca82b88020c0  13      -       1       False   2024-02-01 19:49:06.000000      N/A     Disabled
7948    808     RuntimeBroker.  0xca82b87e5200  3       -       1       False   2024-02-01 19:49:08.000000      N/A     Disabled
5624    808     RuntimeBroker.  0xca82b8b182c0  1       -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
7112    808     ApplicationFra  0xca82b8ba2080  3       -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
5912    808     WWAHost.exe     0xca82b8b86080  34      -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
8420    808     dllhost.exe     0xca82b8e7b300  6       -       1       False   2024-02-01 19:49:21.000000      N/A     Disabled
8728    808     WinStore.App.e  0xca82b7df4080  11      -       1       False   2024-02-01 19:49:34.000000      N/A     Disabled
8848    808     RuntimeBroker.  0xca82b8bd5080  1       -       1       False   2024-02-01 19:49:36.000000      N/A     Disabled
3832    660     svchost.exe     0xca82b8b352c0  6       -       1       False   2024-02-01 19:50:05.000000      N/A     Disabled
7968    660     svchost.exe     0xca82b8ba72c0  4       -       0       False   2024-02-01 19:50:05.000000      N/A     Disabled
7040    660     SgrmBroker.exe  0xca82b8f85340  8       -       0       False   2024-02-01 19:50:26.000000      N/A     Disabled
2544    660     svchost.exe     0xca82b8e84340  9       -       0       False   2024-02-01 19:50:26.000000      N/A     Disabled
7500    1144    MicrosoftEdgeU  0xca82b79e5080  3       -       0       True    2024-02-01 19:51:24.000000      N/A     Disabled
6080    660     svchost.exe     0xca82b742b340  0       -       0       False   2024-02-01 19:51:24.000000      2024-02-01 19:51:30.000000      Disabled
2964    2876    WMIADAP.exe     0xca82b8b0f340  4       -       0       False   2024-02-01 19:52:25.000000      N/A     Disabled
2608    808     ShellExperienc  0xca82b880b340  18      -       1       False   2024-02-01 19:52:26.000000      N/A     Disabled
2220    808     RuntimeBroker.  0xca82b896d340  6       -       1       False   2024-02-01 19:52:27.000000      N/A     Disabled
8696    6252    SearchProtocol  0xca82b8c08300  9       -       0       False   2024-02-01 19:53:28.000000      N/A     Disabled
3004    6252    SearchFilterHo  0xca82b1c74300  4       -       0       False   2024-02-01 19:53:28.000000      N/A     Disabled

┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.psscan
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     PPID    ImageFileName   Offset(V)       Threads Handles SessionId       Wow64   CreateTime      ExitTime        File output

4       0       System  0xca82b0e88040  165     -       N/A     False   2024-02-01 19:48:22.000000      N/A     Disabled
2244    660     svchost.exe     0xca82b0e970c0  10      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
108     4       Registry        0xca82b0eeb080  4       -       N/A     False   2024-02-01 19:48:15.000000      N/A     Disabled
2092    660     svchost.exe     0xca82b0f38080  13      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2384    660     svchost.exe     0xca82b0f69080  4       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2328    660     svchost.exe     0xca82b0fb1080  9       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2288    660     svchost.exe     0xca82b0fbe080  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2280    660     svchost.exe     0xca82b0fc0080  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
320     4       smss.exe        0xca82b1a95040  2       -       N/A     False   2024-02-01 19:48:22.000000      N/A     Disabled
3004    6252    SearchFilterHo  0xca82b1c74300  4       -       0       False   2024-02-01 19:53:28.000000      N/A     Disabled
3852    660     svchost.exe     0xca82b1c90240  13      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
448     440     csrss.exe       0xca82b1f68080  11      -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
524     440     wininit.exe     0xca82b2843080  2       -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
532     516     csrss.exe       0xca82b287f140  13      -       1       False   2024-02-01 19:48:23.000000      N/A     Disabled
624     516     winlogon.exe    0xca82b28cb080  4       -       1       False   2024-02-01 19:48:23.000000      N/A     Disabled
660     524     services.exe    0xca82b28e9080  8       -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
676     524     lsass.exe       0xca82b2923080  10      -       0       False   2024-02-01 19:48:23.000000      N/A     Disabled
808     660     svchost.exe     0xca82b299a240  15      -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
836     624     fontdrvhost.ex  0xca82b299c140  6       -       1       False   2024-02-01 19:48:24.000000      N/A     Disabled
844     524     fontdrvhost.ex  0xca82b299d080  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
928     660     svchost.exe     0xca82b29be2c0  7       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
984     660     svchost.exe     0xca82b3038240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
364     624     LogonUI.exe     0xca82b30a2080  0       -       1       False   2024-02-01 19:48:24.000000      2024-02-01 19:48:37.000000      Disabled
372     624     dwm.exe 0xca82b30a3080  14      -       1       False   2024-02-01 19:48:24.000000      N/A     Disabled
740     660     svchost.exe     0xca82b30c7240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1068    660     svchost.exe     0xca82b3115300  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1136    660     svchost.exe     0xca82b313e300  8       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1144    660     svchost.exe     0xca82b313f300  12      -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1156    660     svchost.exe     0xca82b3140080  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1172    660     svchost.exe     0xca82b3152080  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1164    660     svchost.exe     0xca82b3153280  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1260    660     svchost.exe     0xca82b318f2c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1384    660     svchost.exe     0xca82b38042c0  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1420    660     svchost.exe     0xca82b3817240  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1452    660     svchost.exe     0xca82b3855300  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1644    660     svchost.exe     0xca82b38c7300  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1716    660     svchost.exe     0xca82b39042c0  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1740    660     svchost.exe     0xca82b3907080  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1684    660     svchost.exe     0xca82b390c300  5       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1724    660     svchost.exe     0xca82b3920080  6       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1828    4       MemCompression  0xca82b39b9040  34      -       N/A     False   2024-02-01 19:48:24.000000      N/A     Disabled
1844    660     svchost.exe     0xca82b39bb240  3       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1916    660     svchost.exe     0xca82b3a30280  4       -       0       False   2024-02-01 19:48:24.000000      N/A     Disabled
1932    660     svchost.exe     0xca82b3a322c0  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
1944    660     svchost.exe     0xca82b3a362c0  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2004    660     svchost.exe     0xca82b3b2c300  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2484    660     svchost.exe     0xca82b3b382c0  17      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2500    660     svchost.exe     0xca82b3be80c0  12      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2564    660     spoolsv.exe     0xca82b3c5b200  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2612    660     svchost.exe     0xca82b3ca22c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2704    660     svchost.exe     0xca82b3cbb300  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2760    1420    sihost.exe      0xca82b3d1a280  11      -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2776    660     svchost.exe     0xca82b3d1c2c0  7       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2864    660     svchost.exe     0xca82b3d432c0  6       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
2876    660     svchost.exe     0xca82b3d55240  22      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2912    660     svchost.exe     0xca82b3d8e240  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2920    660     svchost.exe     0xca82b3d90300  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2972    660     svchost.exe     0xca82b3dae300  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2988    660     svchost.exe     0xca82b3dd8240  11      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2996    660     svchost.exe     0xca82b3dda2c0  15      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3040    660     svchost.exe     0xca82b3df5080  6       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
2872    660     svchost.exe     0xca82b3e68240  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3116    1144    taskhostw.exe   0xca82b3e6a300  8       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3128    660     svchost.exe     0xca82b3e6b080  7       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3160    660     svchost.exe     0xca82b3e9f2c0  2       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3208    660     svchost.exe     0xca82b3ed6280  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3256    660     vm3dservice.ex  0xca82b3edb0c0  5       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3248    660     VGAuthService.  0xca82b3edd300  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3288    660     wlms.exe        0xca82b3ef1240  3       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3296    660     vmtoolsd.exe    0xca82b3ef4280  12      -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3356    660     svchost.exe     0xca82b3efa240  8       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3420    660     svchost.exe     0xca82b3f8f2c0  4       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3544    3256    vm3dservice.ex  0xca82b3fce200  6       -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3692    660     svchost.exe     0xca82b7061280  6       -       0       False   2024-02-01 19:48:25.000000      N/A     Disabled
3936    3692    ctfmon.exe      0xca82b7107240  11      -       1       False   2024-02-01 19:48:25.000000      N/A     Disabled
3104    660     svchost.exe     0xca82b7229080  12      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4276    660     dllhost.exe     0xca82b7320280  15      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4416    660     svchost.exe     0xca82b7406240  34      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4492    808     WmiPrvSE.exe    0xca82b7424280  13      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4508    624     userinit.exe    0xca82b7426340  0       -       1       False   2024-02-01 19:48:26.000000      2024-02-01 19:48:52.000000      Disabled
6080    660     svchost.exe     0xca82b742b340  0       -       0       False   2024-02-01 19:51:24.000000      2024-02-01 19:51:30.000000      Disabled
4568    4508    explorer.exe    0xca82b7440340  55      -       1       False   2024-02-01 19:48:26.000000      N/A     Disabled
4796    660     svchost.exe     0xca82b758d300  7       -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
4836    660     msdtc.exe       0xca82b75a7280  12      -       0       False   2024-02-01 19:48:26.000000      N/A     Disabled
3152    1144    taskhostw.exe   0xca82b7681280  7       -       1       False   2024-02-01 19:48:27.000000      N/A     Disabled
3228    660     svchost.exe     0xca82b7682080  3       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
5132    660     svchost.exe     0xca82b7752280  9       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
4760    660     svchost.exe     0xca82b7757280  4       -       0       False   2024-02-01 19:48:28.000000      N/A     Disabled
5220    660     svchost.exe     0xca82b77792c0  5       -       1       False   2024-02-01 19:48:28.000000      N/A     Disabled
7540    4568    SecurityHealth  0xca82b7858080  3       -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
5676    808     StartMenuExper  0xca82b78c4080  12      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
7380    660     svchost.exe     0xca82b79841c0  5       -       0       False   2024-02-01 19:49:00.000000      N/A     Disabled
7500    1144    MicrosoftEdgeU  0xca82b79e5080  3       -       0       True    2024-02-01 19:51:24.000000      N/A     Disabled
5948    808     RuntimeBroker.  0xca82b7a9b080  7       -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
5932    660     svchost.exe     0xca82b7b0a0c0  10      -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
2128    808     SearchApp.exe   0xca82b7b10080  35      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
6216    808     RuntimeBroker.  0xca82b7b14240  15      -       1       False   2024-02-01 19:48:30.000000      N/A     Disabled
6504    660     svchost.exe     0xca82b7b16240  4       -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
6252    660     SearchIndexer.  0xca82b7daa0c0  16      -       0       False   2024-02-01 19:48:30.000000      N/A     Disabled
7684    4568    vmtoolsd.exe    0xca82b7dbe080  8       -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
6964    808     LockApp.exe     0xca82b7dca080  12      -       1       False   2024-02-01 19:48:31.000000      N/A     Disabled
8728    808     WinStore.App.e  0xca82b7df4080  11      -       1       False   2024-02-01 19:49:34.000000      N/A     Disabled
6984    808     WmiPrvSE.exe    0xca82b8046080  7       -       0       False   2024-02-01 19:48:46.000000      N/A     Disabled
7780    4568    OneDrive.exe    0xca82b814a0c0  21      -       1       True    2024-02-01 19:48:42.000000      N/A     Disabled
7068    808     RuntimeBroker.  0xca82b81d42c0  7       -       1       False   2024-02-01 19:48:31.000000      N/A     Disabled
5592    660     svchost.exe     0xca82b81ef2c0  4       -       0       False   2024-02-01 19:48:31.000000      N/A     Disabled
7484    808     smartscreen.ex  0xca82b82d0340  17      -       1       False   2024-02-01 19:48:41.000000      N/A     Disabled
2928    808     RuntimeBroker.  0xca82b82d80c0  6       -       1       False   2024-02-01 19:48:32.000000      N/A     Disabled
7272    2092    audiodg.exe     0xca82b8308080  5       -       0       False   2024-02-01 19:48:49.000000      N/A     Disabled
4628    4568    ChromeSetup.ex  0xca82b830a300  4       -       1       True    2024-02-01 19:48:50.000000      N/A     Disabled
6500    660     svchost.exe     0xca82b84cc080  3       -       0       False   2024-02-01 19:48:49.000000      N/A     Disabled
7580    660     SecurityHealth  0xca82b8586240  14      -       0       False   2024-02-01 19:48:41.000000      N/A     Disabled
7948    808     RuntimeBroker.  0xca82b87e5200  3       -       1       False   2024-02-01 19:49:08.000000      N/A     Disabled
4792    808     SkypeApp.exe    0xca82b88020c0  13      -       1       False   2024-02-01 19:49:06.000000      N/A     Disabled
2608    808     ShellExperienc  0xca82b880b340  18      -       1       False   2024-02-01 19:52:26.000000      N/A     Disabled
2220    808     RuntimeBroker.  0xca82b896d340  6       -       1       False   2024-02-01 19:52:27.000000      N/A     Disabled
2964    2876    WMIADAP.exe     0xca82b8b0f340  4       -       0       False   2024-02-01 19:52:25.000000      N/A     Disabled
5624    808     RuntimeBroker.  0xca82b8b182c0  1       -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
3832    660     svchost.exe     0xca82b8b352c0  6       -       1       False   2024-02-01 19:50:05.000000      N/A     Disabled
5912    808     WWAHost.exe     0xca82b8b86080  34      -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
7112    808     ApplicationFra  0xca82b8ba2080  3       -       1       False   2024-02-01 19:49:19.000000      N/A     Disabled
7968    660     svchost.exe     0xca82b8ba72c0  4       -       0       False   2024-02-01 19:50:05.000000      N/A     Disabled
8848    808     RuntimeBroker.  0xca82b8bd5080  1       -       1       False   2024-02-01 19:49:36.000000      N/A     Disabled
8696    6252    SearchProtocol  0xca82b8c08300  9       -       0       False   2024-02-01 19:53:28.000000      N/A     Disabled
8420    808     dllhost.exe     0xca82b8e7b300  6       -       1       False   2024-02-01 19:49:21.000000      N/A     Disabled
2544    660     svchost.exe     0xca82b8e84340  9       -       0       False   2024-02-01 19:50:26.000000      N/A     Disabled
7040    660     SgrmBroker.exe  0xca82b8f85340  8       -       0       False   2024-02-01 19:50:26.000000      N/A     Disabled
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.dumpfiles --pid 4628 
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Cache   FileObject      FileName        Result

ImageSectionObject      0xca82b8202cd0  winmm.dll       file.0xca82b8202cd0.0xca82b79ab4b0.ImageSectionObject.winmm.dll.img
DataSectionObject       0xca82b85325a0  ChromeSetup.exe Error dumping file
ImageSectionObject      0xca82b85325a0  ChromeSetup.exe file.0xca82b85325a0.0xca82b7e06c80.ImageSectionObject.ChromeSetup.exe.img
ImageSectionObject      0xca82b8215100  AcLayers.dll    file.0xca82b8215100.0xca82b7ae1d60.ImageSectionObject.AcLayers.dll.img
ImageSectionObject      0xca82b8218300  sfc.dll file.0xca82b8218300.0xca82b8490050.ImageSectionObject.sfc.dll.img
ImageSectionObject      0xca82b821c950  winrnr.dll      file.0xca82b821c950.0xca82b7de9c80.ImageSectionObject.winrnr.dll.img
ImageSectionObject      0xca82b8217810  msacm32.dll     file.0xca82b8217810.0xca82b7dd6c80.ImageSectionObject.msacm32.dll.img
ImageSectionObject      0xca82b8536420  wsock32.dll     file.0xca82b8536420.0xca82b7a69db0.ImageSectionObject.wsock32.dll.img
ImageSectionObject      0xca82b8218490  pnrpnsp.dll     file.0xca82b8218490.0xca82b7e31ca0.ImageSectionObject.pnrpnsp.dll.img
ImageSectionObject      0xca82b82198e0  wshbth.dll      file.0xca82b82198e0.0xca82b7bfac20.ImageSectionObject.wshbth.dll.img
ImageSectionObject      0xca82b821d8f0  nlaapi.dll      file.0xca82b821d8f0.0xca82b7abbcc0.ImageSectionObject.nlaapi.dll.img
ImageSectionObject      0xca82b8539df0  NapiNSP.dll     file.0xca82b8539df0.0xca82b7e4fc80.ImageSectionObject.NapiNSP.dll.img
ImageSectionObject      0xca82b8217cc0  winmmbase.dll   file.0xca82b8217cc0.0xca82b7ae1b00.ImageSectionObject.winmmbase.dll.img
ImageSectionObject      0xca82b82187b0  sfc_os.dll      file.0xca82b82187b0.0xca82b78b6a20.ImageSectionObject.sfc_os.dll.img
ImageSectionObject      0xca82b82179a0  winspool.drv    file.0xca82b82179a0.0xca82b7e4cc80.ImageSectionObject.winspool.drv.img
ImageSectionObject      0xca82b8525a80  mswsock.dll     file.0xca82b8525a80.0xca82b7640cc0.ImageSectionObject.mswsock.dll.img
ImageSectionObject      0xca82b8527380  apphelp.dll     file.0xca82b8527380.0xca82b7105dc0.ImageSectionObject.apphelp.dll.img
ImageSectionObject      0xca82b82174f0  AcGenral.dll    file.0xca82b82174f0.0xca82b7a8cb80.ImageSectionObject.AcGenral.dll.img
ImageSectionObject      0xca82b8523370  FWPUCLNT.DLL    file.0xca82b8523370.0xca82b858ac80.ImageSectionObject.FWPUCLNT.DLL.img
ImageSectionObject      0xca82b8523820  rasadhlp.dll    file.0xca82b8523820.0xca82b78cca20.ImageSectionObject.rasadhlp.dll.img
ImageSectionObject      0xca82b820b1a0  samcli.dll      file.0xca82b820b1a0.0xca82b1c14c80.ImageSectionObject.samcli.dll.img
ImageSectionObject      0xca82b82021e0  dnsapi.dll      file.0xca82b82021e0.0xca82b79ab750.ImageSectionObject.dnsapi.dll.img
ImageSectionObject      0xca82b1b70700  sechost.dll     file.0xca82b1b70700.0xca82b1ba12b0.ImageSectionObject.sechost.dll.img
DataSectionObject       0xca82b81330b0  uxtheme.dll     file.0xca82b81330b0.0xca82b84a4eb0.DataSectionObject.uxtheme.dll.dat
ImageSectionObject      0xca82b81330b0  uxtheme.dll     file.0xca82b81330b0.0xca82b78e0c80.ImageSectionObject.uxtheme.dll.img
ImageSectionObject      0xca82b82050c0  srvcli.dll      file.0xca82b82050c0.0xca82b78f1a20.ImageSectionObject.srvcli.dll.img
ImageSectionObject      0xca82b8203180  mpr.dll file.0xca82b8203180.0xca82b78f0c80.ImageSectionObject.mpr.dll.img
ImageSectionObject      0xca82b296a410  netutils.dll    file.0xca82b296a410.0xca82b73a8b80.ImageSectionObject.netutils.dll.img
ImageSectionObject      0xca82b7c7b660  urlmon.dll      file.0xca82b7c7b660.0xca82b7e4dc80.ImageSectionObject.urlmon.dll.img
ImageSectionObject      0xca82b8204a80  iertutil.dll    file.0xca82b8204a80.0xca82b37c68a0.ImageSectionObject.iertutil.dll.img
ImageSectionObject      0xca82b3f72610  comctl32.dll    file.0xca82b3f72610.0xca82b8056c80.ImageSectionObject.comctl32.dll.img
ImageSectionObject      0xca82b8139960  dwmapi.dll      file.0xca82b8139960.0xca82b75f2c80.ImageSectionObject.dwmapi.dll.img
ImageSectionObject      0xca82b81362b0  IPHLPAPI.DLL    file.0xca82b81362b0.0xca82b8052a20.ImageSectionObject.IPHLPAPI.DLL.img
ImageSectionObject      0xca82b1bb9700  win32u.dll      file.0xca82b1bb9700.0xca82b1ba9820.ImageSectionObject.win32u.dll.img
ImageSectionObject      0xca82b7254090  version.dll     file.0xca82b7254090.0xca82b73a8db0.ImageSectionObject.version.dll.img
ImageSectionObject      0xca82b772bdf0  sspicli.dll     file.0xca82b772bdf0.0xca82b7663a20.ImageSectionObject.sspicli.dll.img
ImageSectionObject      0xca82b7726800  kernel.appcore.dll      file.0xca82b7726800.0xca82b763dc80.ImageSectionObject.kernel.appcore.dll.img
ImageSectionObject      0xca82b8131620  userenv.dll     file.0xca82b8131620.0xca82b78dfa20.ImageSectionObject.userenv.dll.img
ImageSectionObject      0xca82b1bba380  gdi32.dll       file.0xca82b1bba380.0xca82b1ba9a50.ImageSectionObject.gdi32.dll.img
ImageSectionObject      0xca82b1bb9ed0  msctf.dll       file.0xca82b1bb9ed0.0xca82b1baa390.ImageSectionObject.msctf.dll.img
ImageSectionObject      0xca82b1bb9890  ole32.dll       file.0xca82b1bb9890.0xca82b1ba2010.ImageSectionObject.ole32.dll.img
ImageSectionObject      0xca82b1bbace0  ws2_32.dll      file.0xca82b1bbace0.0xca82b1ba29a0.ImageSectionObject.ws2_32.dll.img
ImageSectionObject      0xca82b1b70890  msvcrt.dll      file.0xca82b1b70890.0xca82b1ba1510.ImageSectionObject.msvcrt.dll.img
ImageSectionObject      0xca82b1bbab50  bcryptprimitives.dll    file.0xca82b1bbab50.0xca82b1ba1970.ImageSectionObject.bcryptprimitives.dll.img
ImageSectionObject      0xca82b19355e0  ntdll.dll       file.0xca82b19355e0.0xca82b193f050.ImageSectionObject.ntdll.dll.img
ImageSectionObject      0xca82b1b703e0  KernelBase.dll  file.0xca82b1b703e0.0xca82b1b5ec20.ImageSectionObject.KernelBase.dll.img
ImageSectionObject      0xca82b1b711f0  rpcrt4.dll      file.0xca82b1b711f0.0xca82b1b9f4e0.ImageSectionObject.rpcrt4.dll.img
ImageSectionObject      0xca82b1b700c0  gdi32full.dll   file.0xca82b1b700c0.0xca82b1ba1050.ImageSectionObject.gdi32full.dll.img
ImageSectionObject      0xca82b1b70250  SHCore.dll      file.0xca82b1b70250.0xca82b1b9f970.ImageSectionObject.SHCore.dll.img
ImageSectionObject      0xca82b1b719c0  ucrtbase.dll    file.0xca82b1b719c0.0xca82b1b9f050.ImageSectionObject.ucrtbase.dll.img
ImageSectionObject      0xca82b1b71510  shlwapi.dll     file.0xca82b1b71510.0xca82b1b9f280.ImageSectionObject.shlwapi.dll.img
ImageSectionObject      0xca82b1b716a0  advapi32.dll    file.0xca82b1b716a0.0xca82b1b5f740.ImageSectionObject.advapi32.dll.img
ImageSectionObject      0xca82b1b71380  imm32.dll       file.0xca82b1b71380.0xca82b1b5fc00.ImageSectionObject.imm32.dll.img
ImageSectionObject      0xca82b1b38bb0  kernel32.dll    file.0xca82b1b38bb0.0xca82b1b54cd0.ImageSectionObject.kernel32.dll.img
ImageSectionObject      0xca82b1b39ce0  msvcp_win.dll   file.0xca82b1b39ce0.0xca82b1b5a930.ImageSectionObject.msvcp_win.dll.img
ImageSectionObject      0xca82b1b70bb0  oleaut32.dll    file.0xca82b1b70bb0.0xca82b1b5c470.ImageSectionObject.oleaut32.dll.img
ImageSectionObject      0xca82b1b70ed0  setupapi.dll    file.0xca82b1b70ed0.0xca82b1b5e9c0.ImageSectionObject.setupapi.dll.img
ImageSectionObject      0xca82b1b38d40  shell32.dll     file.0xca82b1b38d40.0xca82b1b57ac0.ImageSectionObject.shell32.dll.img
ImageSectionObject      0xca82b1b39380  comdlg32.dll    file.0xca82b1b39380.0xca82b1b59cf0.ImageSectionObject.comdlg32.dll.img
ImageSectionObject      0xca82b1b38570  cfgmgr32.dll    file.0xca82b1b38570.0xca82b1b2d010.ImageSectionObject.cfgmgr32.dll.img
ImageSectionObject      0xca82b1b391f0  user32.dll      file.0xca82b1b391f0.0xca82b1b2d270.ImageSectionObject.user32.dll.img
ImageSectionObject      0xca82b1b38700  combase.dll     file.0xca82b1b38700.0xca82b1b2d8f0.ImageSectionObject.combase.dll.img
ImageSectionObject      0xca82b1b383e0  bcrypt.dll      file.0xca82b1b383e0.0xca82b379a010.ImageSectionObject.bcrypt.dll.img
ImageSectionObject      0xca82b1b38a20  nsi.dll file.0xca82b1b38a20.0xca82b3799d00.ImageSectionObject.nsi.dll.img
ImageSectionObject      0xca82b1ace6a0  wow64cpu.dll    file.0xca82b1ace6a0.0xca82b1b0a320.ImageSectionObject.wow64cpu.dll.img
ImageSectionObject      0xca82b1acdd40  wow64.dll       file.0xca82b1acdd40.0xca82b1b0a5f0.ImageSectionObject.wow64.dll.img
ImageSectionObject      0xca82b1933ee0  ntdll.dll       file.0xca82b1933ee0.0xca82b1922c70.ImageSectionObject.ntdll.dll.img
ImageSectionObject      0xca82b1aefbb0  wow64win.dll    file.0xca82b1aefbb0.0xca82b1ab7d30.ImageSectionObject.wow64win.dll.img

┌──(kali㉿kali)-[~/Downloads]
└─$ ProgramExecutableAnalyzer.py file.0xca82b85325a0.0xca82b7e06c80.ImageSectionObject.ChromeSetup.exe.img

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
Address PE magic bytes    0000003c-00000040    f8000000                                 ....                 PE offset: 248 

************************************************************** Rich Headers ***************************************************************

Checksum                  000001e4-000001e8    84bed4d9                                 ....                 3654598276 
Calcul checksum           000001e4-000001e8    d9d4be84                                 ....                 Valid checksum 
Rich header               00000178-000001e4    000606c7                                 ....                 [RES] VS98 (6.0) SP6 cvtres build 1736 
Rich header               00000178-000001e4    000a1fe8                                 ....                 [ C ] VS98 (6.0) build 8168 
Rich header               00000178-000001e4    00000000                                 ....                 [---] Unmarked objects (old) 
Rich header               00000178-000001e4    000b1fe8                                 ....                 [C++] VS98 (6.0) build 8168 
Rich header               00000178-000001e4    000b2636                                 ..&6                 [C++] VS98 (6.0) SP6 build 8804 
Rich header               00000178-000001e4    000a2636                                 ..&6                 [ C ] VS98 (6.0) SP6 build 8804 
Rich header               00000178-000001e4    00010000                                 ....                 [---] Unmarked objects 

*************************************************************** NT Headers ****************************************************************

PE magic bytes            000000f8-000000fc    50450000                                 PE..                 Program Executable magic (PE) 

************************************************************** File Headers ***************************************************************

Machine                   000000fc-000000fe    4c01                                     L.                   Intel I386/I486/I586 
Number of sections        000000fe-00000100    0500                                     ..                   5 sections 
DateTimeStamp             00000100-00000104    747be35d                                 t{.]                 Sun Dec  1 09:36:04 2019 
Size Optional Header      0000010c-0000010e    e000                                     ..                   Optional headers size: 224 
Characteristics           0000010e-00000110    0f01                                     ..                   Image only - No relocations 
Characteristics           0000010e-00000110    0f01                                     ..                   Image only - can be run 
Characteristics           0000010e-00000110    0f01                                     ..                   COFF line numbers is removed 
Characteristics           0000010e-00000110    0f01                                     ..                   COFF symbol table removed 
Characteristics           0000010e-00000110    0f01                                     ..                   32 bit word architecture 
Characteristics           0000010e-00000110    0f01                                     ..                   No debug informations 


************************************************************ Optional Headers *************************************************************

Magic                     00000110-00000112    0b01                                     ..                   PE32 magic 
MajorVersion              00000112-00000113    06                                       .                    Major linker version: 6 
MinorVersion              00000113-00000114    00                                       .                    Minor linker version: 0 
SizeOfCode                00000114-00000118    00f00b00                                 ....                 .text section size: 782336 
SizeInitData              00000118-0000011c    00b00500                                 ....                 .data section size: 372736 
SizeUnInitData            0000011c-00000120    00000000                                 ....                 .bss section size: 0 
AddressEntryPoint         00000120-00000124    00601100                                 .`..                 _start position: 1138688 
BaseOfCode                00000124-00000128    00100000                                 ....                 .text position: 4096 
BaseOfData                00000128-0000012c    00b00b00                                 ....                 .data position: 765952 
ImageBase                 0000012c-00000130    00004000                                 ..@.                 Loaded position: (4194304) 
SectionAlignment          00000130-00000134    00100000                                 ....                 Section alignment: 4096 
FileAlignment             00000134-00000138    00100000                                 ....                 File alignment: 4096 
MajorOsVersion            00000138-0000013a    0400                                     ..                   Major OS version: 4 
MinorOsVersion            0000013a-0000013c    0000                                     ..                   Minor OS version: 0 
MajorImageVersion         0000013c-0000013e    0000                                     ..                   Maj Image version: 0 
MinorImageVersion         0000013e-00000140    0000                                     ..                   Min Image version: 0 
MajorSubsystemVersion     00000140-00000142    0400                                     ..                   Maj SubSystem version: 4 
MinorSubsystemVersion     00000142-00000144    0000                                     ..                   Min SubSystem version: 0 
Win32VersionValue         00000144-00000148    00000000                                 ....                 Win32 version: 0 
SizeOfImage               00000148-0000014c    00b01100                                 ....                 Image (memory) size: 1159168 
SizeOfHeaders             0000014c-00000150    00100000                                 ....                 Headers size: 4096 
CheckSum                  00000150-00000154    00000000                                 ....                 Checksum: 0 
Subsystem                 00000154-00000156    0200                                     ..                   Windows GUI subsystem 
SizeOfStackReserve        00000158-0000015c    00001000                                 ....                 1048576 bytes reserved (stack) 
SizeOfStackCommit         0000015c-00000160    00100000                                 ....                 Stack commit size: 4096 
SizeOfHeapReserve         00000160-00000164    00001000                                 ....                 1048576 bytes reserved (heap) 
SizeOfHeapCommit          00000168-0000016c    00100000                                 ....                 Heap commit size: 4096 

************************************************************ Data Directories *************************************************************

ExportSymbolsTable        00000170-00000178    0000000000000000                         ........             Size: 0 ; RVA: 0 
ImportSymbolsTable        00000178-00000180    f8fb0c0004010000                         ........             Size: 260 ; RVA: 850936 
ResourceTable             00000180-00000188    00001100105d0000                         .....]..             Size: 23824 ; RVA: 1114112 
ExceptionTable            00000188-00000190    0000000000000000                         ........             Size: 0 ; RVA: 0 
CertificateTable          00000190-00000198    0000000000000000                         ........             Size: 0 ; RVA: 0 
BaseRelocationTable       00000198-000001a0    0000000000000000                         ........             Size: 0 ; RVA: 0 
DebuggingInformation      000001a0-000001a8    0000000000000000                         ........             Size: 0 ; RVA: 0 
ArchitectureData          000001a8-000001b0    0000000000000000                         ........             Size: 0 ; RVA: 0 
GlobalPointerRegister     000001b0-000001b8    0000000000000000                         ........             Size: 0 ; RVA: 0 
ThreadStorageTable        000001b8-000001c0    0000000000000000                         ........             Size: 0 ; RVA: 0 
LoadConfigurationTable    000001c0-000001c8    0000000000000000                         ........             Size: 0 ; RVA: 0 
BoundImportTable          000001c8-000001d0    0000000000000000                         ........             Size: 0 ; RVA: 0 
ImportAddressTable        000001d0-000001d8    00b00b0008070000                         ........             Size: 1800 ; RVA: 765952 
DelayImportDescriptor     000001d8-000001e0    0000000000000000                         ........             Size: 0 ; RVA: 0 
CLR_Header                000001e0-000001e8    0000000000000000                         ........             Size: 0 ; RVA: 0 
Reserved                  000001e8-000001f0    0000000000000000                         ........             Size: 0 ; RVA: 0 

**************************************************************** Sections *****************************************************************

Section .text             000001f8-000001fc    e69f0b00                                 ....                 Physical address: 761830 
Section .text             000001fc-00000200    00100000                                 ....                 Virtual address: 4096 
Section .text             00000200-00000204    00a00b00                                 ....                 Size of data: 761856 
Section .text             00000204-00000208    00100000                                 ....                 Data address: 4096 
Section .text             00000214-00000218    20000060                                  ..`                 Executable code 
Section .text             00000214-00000218    20000060                                  ..`                 Executed as code 
Section .text             00000214-00000218    20000060                                  ..`                 Read permissions 
Section .rdata            00000220-00000224    c06f0100                                 .o..                 Physical address: 94144 
Section .rdata            00000224-00000228    00b00b00                                 ....                 Virtual address: 765952 
Section .rdata            00000228-0000022c    00700100                                 .p..                 Size of data: 94208 
Section .rdata            0000022c-00000230    00b00b00                                 ....                 Data address: 765952 
Section .rdata            0000023c-00000240    40000040                                 @..@                 Initialized data 
Section .rdata            0000023c-00000240    40000040                                 @..@                 Read permissions 
Section .data             00000248-0000024c    68de0300                                 h...                 Physical address: 253544 
Section .data             0000024c-00000250    00200d00                                 . ..                 Virtual address: 860160 
Section .data             00000250-00000254    00800100                                 ....                 Size of data: 98304 
Section .data             00000254-00000258    00200d00                                 . ..                 Data address: 860160 
Section .data             00000264-00000268    400000c0                                 @...                 Initialized data 
Section .data             00000264-00000268    400000c0                                 @...                 Read permissions 
Section .data             00000264-00000268    400000c0                                 @...                 Write permissions 
Section .rsrc             00000270-00000274    105d0000                                 .]..                 Physical address: 23824 
Section .rsrc             00000274-00000278    00001100                                 ....                 Virtual address: 1114112 
Section .rsrc             00000278-0000027c    00600000                                 .`..                 Size of data: 24576 
Section .rsrc             0000027c-00000280    00a00e00                                 ....                 Data address: 958464 
Section .rsrc             0000028c-00000290    40000040                                 @..@                 Initialized data 
Section .rsrc             0000028c-00000290    40000040                                 @..@                 Read permissions 
Section Tå}{£ua           00000298-0000029c    00500000                                 .P..                 Physical address: 20480 
Section Tå}{£ua           0000029c-000002a0    00601100                                 .`..                 Virtual address: 1138688 
Section Tå}{£ua           000002a0-000002a4    00500000                                 .P..                 Size of data: 20480 
Section Tå}{£ua           000002a4-000002a8    00000f00                                 ....                 Data address: 983040 
Section Tå}{£ua           000002b4-000002b8    200000e0                                  ...                 Executable code 
Section Tå}{£ua           000002b4-000002b8    200000e0                                  ...                 Executed as code 
Section Tå}{£ua           000002b4-000002b8    200000e0                                  ...                 Read permissions 
Section Tå}{£ua           000002b4-000002b8    200000e0                                  ...                 Write permissions 
Entry point section       000002b4-000002b8    200000e0                                  ...                 Tå}{£ua 

**************************************************************** Resources ****************************************************************

Characteristics           000ea000-000ea004    00000000                                 ....                 0 
Timestamp                 000ea004-000ea008    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea008-000ea00a    0000                                     ..                   0 
Minor version             000ea00a-000ea00c    0000                                     ..                   0 
Entry b' \x0b0\x80'       000ea010-000ea018    200b008060000080                          ...`...             2147486496 
Characteristics           000ea060-000ea064    00000000                                 ....                 0 
Timestamp                 000ea064-000ea068    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea068-000ea06a    0000                                     ..                   0 
Minor version             000ea06a-000ea06c    0000                                     ..                   0 
Entry Cursor              000ea070-000ea078    01000000b0020080                         ........             1 
Characteristics           000ea2b0-000ea2b4    00000000                                 ....                 0 
Timestamp                 000ea2b4-000ea2b8    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea2b8-000ea2ba    0000                                     ..                   0 
Minor version             000ea2ba-000ea2bc    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea2c0-000ea2c8    04080000c0070000                         ........             2052 
Entry Size                000ea7c0-000ea7d0    b01911000b0000000000000000000000         ................     11 
Entry Cursor              000ea018-000ea020    0100000088000080                         ........             1 
Characteristics           000ea088-000ea08c    00000000                                 ....                 0 
Timestamp                 000ea08c-000ea090    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea090-000ea092    0000                                     ..                   0 
Minor version             000ea092-000ea094    0000                                     ..                   0 
Entry Cursor              000ea098-000ea0a0    01000000f8020080                         ........             1 
Characteristics           000ea2f8-000ea2fc    00000000                                 ....                 0 
Timestamp                 000ea2fc-000ea300    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea300-000ea302    0000                                     ..                   0 
Minor version             000ea302-000ea304    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea308-000ea310    04080000f0070000                         ........             2052 
Entry Size                000ea7f0-000ea800    90321100340100000000000000000000         .2..4...........     308 
Entry Bitmap              000ea020-000ea028    02000000b8000080                         ........             2 
Characteristics           000ea0b8-000ea0bc    00000000                                 ....                 0 
Timestamp                 000ea0bc-000ea0c0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea0c0-000ea0c2    0000                                     ..                   0 
Minor version             000ea0c2-000ea0c4    0000                                     ..                   0 
Entry b'\x07\x0400'       000ea0c8-000ea0d0    0704000058030080                         ....X...             1031 
Characteristics           000ea358-000ea35c    00000000                                 ....                 0 
Timestamp                 000ea35c-000ea360    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea360-000ea362    0000                                     ..                   0 
Minor version             000ea362-000ea364    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea368-000ea370    0408000030080000                         ....0...             2052 
Entry Size                000ea830-000ea840    600b1100480200000000000000000000         `...H...........     584 
Entry Icon                000ea028-000ea030    0300000038010080                         ....8...             3 
Characteristics           000ea138-000ea13c    00000000                                 ....                 0 
Timestamp                 000ea13c-000ea140    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea140-000ea142    0000                                     ..                   0 
Minor version             000ea142-000ea144    0000                                     ..                   0 
Entry Cursor              000ea148-000ea150    01000000a8040080                         ........             1 
Characteristics           000ea4a8-000ea4ac    00000000                                 ....                 0 
Timestamp                 000ea4ac-000ea4b0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea4b0-000ea4b2    0000                                     ..                   0 
Minor version             000ea4b2-000ea4b4    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea4b8-000ea4c0    0408000010090000                         ........             2052 
Entry Size                000ea910-000ea920    301b1100e80200000000000000000000         0...............     744 
Entry Menu                000ea030-000ea038    0400000060010080                         ....`...             4 
Characteristics           000ea160-000ea164    00000000                                 ....                 0 
Timestamp                 000ea164-000ea168    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea168-000ea16a    0000                                     ..                   0 
Minor version             000ea16a-000ea16c    0000                                     ..                   0 
Entry b'\x7f000'          000ea170-000ea178    7f000000f0040080                         ........             127 
Characteristics           000ea4f0-000ea4f4    00000000                                 ....                 0 
Timestamp                 000ea4f4-000ea4f8    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea4f8-000ea4fa    0000                                     ..                   0 
Minor version             000ea4fa-000ea4fc    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea500-000ea508    0408000040090000                         ....@...             2052 
Entry Size                000ea940-000ea950    f82f11000c0000000000000000000000         ./..............     12 
Entry Dialog              000ea038-000ea040    0500000080010080                         ........             5 
Characteristics           000ea180-000ea184    00000000                                 ....                 0 
Timestamp                 000ea184-000ea188    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea188-000ea18a    0000                                     ..                   0 
Minor version             000ea18a-000ea18c    0000                                     ..                   0 
Entry b'\x96000'          000ea190-000ea198    9600000020050080                         .... ...             150 
Characteristics           000ea520-000ea524    00000000                                 ....                 0 
Timestamp                 000ea524-000ea528    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea528-000ea52a    0000                                     ..                   0 
Minor version             000ea52a-000ea52c    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea530-000ea538    0408000060090000                         ....`...             2052 
Entry Size                000ea960-000ea970    e02c1100980000000000000000000000         .,..............     152 
Entry String              000ea040-000ea048    06000000e0010080                         ........             6 
Characteristics           000ea1e0-000ea1e4    00000000                                 ....                 0 
Timestamp                 000ea1e4-000ea1e8    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea1e8-000ea1ea    0000                                     ..                   0 
Minor version             000ea1ea-000ea1ec    0000                                     ..                   0 
Entry b'\x01\x0f00'       000ea1f0-000ea1f8    010f000010060080                         ........             3841 
Characteristics           000ea610-000ea614    00000000                                 ....                 0 
Timestamp                 000ea614-000ea618    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea618-000ea61a    0000                                     ..                   0 
Minor version             000ea61a-000ea61c    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea620-000ea628    04080000000a0000                         ........             2052 
Entry Size                000eaa00-000eaa10    88411100500000000000000000000000         .A..P...........     80 
Entry Group Cursor        000ea048-000ea050    0c00000048020080                         ....H...             12 
Characteristics           000ea248-000ea24c    00000000                                 ....                 0 
Timestamp                 000ea24c-000ea250    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea250-000ea252    0000                                     ..                   0 
Minor version             000ea252-000ea254    0000                                     ..                   0 
Entry b'\x08\x0400'       000ea258-000ea260    0804000018070080                         ........             1032 
Characteristics           000ea718-000ea71c    00000000                                 ....                 0 
Timestamp                 000ea71c-000ea720    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea720-000ea722    0000                                     ..                   0 
Minor version             000ea722-000ea724    0000                                     ..                   0 
Entry b'\x04\x0800'       000ea728-000ea730    04080000b00a0000                         ........             2052 
Entry Size                000eaab0-000eaac0    18351100140000000000000000000000         .5..............     20 
Entry Group Icon          000ea050-000ea058    0e00000070020080                         ....p...             14 
Characteristics           000ea270-000ea274    00000000                                 ....                 0 
Timestamp                 000ea274-000ea278    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea278-000ea27a    0000                                     ..                   0 
Minor version             000ea27a-000ea27c    0000                                     ..                   0 
Entry b'8\x0b0\x80'       000ea280-000ea288    380b008060070080                         8...`...             2147486520 
Characteristics           000ea760-000ea764    00000000                                 ....                 0 
Timestamp                 000ea764-000ea768    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea768-000ea76a    0000                                     ..                   0 
Minor version             000ea76a-000ea76c    0000                                     ..                   0 
Entry b'0000'             000ea770-000ea778    00000000e00a0000                         ........             0 
Entry Size                000eaae0-000eaaf0    285b1100140000000000000000000000         ([..............     20 
Entry Manifest            000ea058-000ea060    1800000098020080                         ........             24 
Characteristics           000ea298-000ea29c    00000000                                 ....                 0 
Timestamp                 000ea29c-000ea2a0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea2a0-000ea2a2    0000                                     ..                   0 
Minor version             000ea2a2-000ea2a4    0000                                     ..                   0 
Entry Cursor              000ea2a8-000ea2b0    01000000a8070080                         ........             1 
Characteristics           000ea7a8-000ea7ac    00000000                                 ....                 0 
Timestamp                 000ea7ac-000ea7b0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Major version             000ea7b0-000ea7b2    0000                                     ..                   0 
Minor version             000ea7b2-000ea7b4    0000                                     ..                   0 
Entry b'0000'             000ea7b8-000ea7c0    00000000100b0000                         ........             0 
Entry Size                000eab10-000eab20    405b1100cd0100000000000000000000         @[..............     461 
Manifest                  000efb40-000efd0d    <?xml version="1.0" encoding="UTF-8" standalone="yes"?><assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0"><assemblyIdentity name="E.App" processorArchitecture="x86" version="5.2.0.0" type="win32"/><dependency><dependentAssembly><assemblyIdentity type="win32" name="Microsoft.Windows.Common-Controls" version="6.0.0.0" processorArchitecture="x86" publicKeyToken="6595b64144ccf1df" language="*" /></dependentAssembly></dependency></assembly>                                                                                                                                                                                                     

*********************************************************** Functions imported ************************************************************

DateTimeStamp             000cfbfc-000cfc00    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d0884-000d0890    4b45524e454c33322e646c6c                 KERNEL32.dll         
Function name             000d18d0-000d18e7    GetEnvironmentStringsW 
Function name             000d18b8-000d18ce    GetEnvironmentStrings 
Function name             000d189e-000d18b6    FreeEnvironmentStringsW 
Function name             000d1884-000d189c    FreeEnvironmentStringsA 
Function name             000d1868-000d1881    UnhandledExceptionFilter 
Function name             000d185e-000d1865    476574414350                             GetACP               
Function name             000d1852-000d185b    4865617053697a65                         HeapSize             
Function name             000d183e-000d184f    5465726d696e61746550726f63657373         TerminateProcess     
Function name             000d182c-000d183b    5261697365457863657074696f6e             RaiseException       
Function name             000d181c-000d1829    4765744c6f63616c54696d65                 GetLocalTime         
Function name             000d180c-000d181a    47657453797374656d54696d65               GetSystemTime        
Function name             000d17f2-000d1809    GetTimeZoneInformation 
Function name             000d17e6-000d17f0    52746c556e77696e64                       RtlUnwind            
Function name             000d17d4-000d17e4    47657453746172747570496e666f41           GetStartupInfoA      
Function name             000d17c8-000d17d1    4765744f454d4350                         GetOEMCP             
Function name             000d17bc-000d17c6    4765744350496e666f                       GetCPInfo            
Function name             000d17a8-000d17ba    47657450726f6365737356657273696f6e       GetProcessVersion    
Function name             000d1798-000d17a5    5365744572726f724d6f6465                 SetErrorMode         
Function name             000d178a-000d1796    476c6f62616c466c616773                   GlobalFlags          
Function name             000d1776-000d1787    47657443757272656e74546872656164         GetCurrentThread     
Function name             000d18ea-000d18f9    53657448616e646c65436f756e74             SetHandleCount       
Function name             000d1768-000d1774    47657446696c6554696d65                   GetFileTime          
Function name             000d175a-000d1766    47657446696c6553697a65                   GetFileSize          
Function name             000d174c-000d1758    546c7347657456616c7565                   TlsGetValue          
Function name             000d173c-000d1749    4c6f63616c5265416c6c6f63                 LocalReAlloc         
Function name             000d172e-000d173a    546c7353657456616c7565                   TlsSetValue          
Function name             000d1724-000d172c    546c7346726565                           TlsFree              
Function name             000d1714-000d1721    476c6f62616c48616e646c65                 GlobalHandle         
Function name             000d1708-000d1711    546c73416c6c6f63                         TlsAlloc             
Function name             000d16fa-000d1705    4c6f63616c416c6c6f63                     LocalAlloc           
Function name             000d16ee-000d16f7    6c737472636d7041                         lstrcmpA             
Function name             000d16e0-000d16eb    47657456657273696f6e                     GetVersion           
Function name             000d16ca-000d16dd    476c6f62616c47657441746f6d4e616d6541     GlobalGetAtomNameA   
Function name             000d16b8-000d16c7    476c6f62616c41646441746f6d41             GlobalAddAtomA       
Function name             000d16a6-000d16b6    476c6f62616c46696e6441746f6d41           GlobalFindAtomA      
Function name             000d1692-000d16a3    476c6f62616c44656c65746541746f6d         GlobalDeleteAtom     
Function name             000d1686-000d1690    6c737472636d706941                       lstrcmpiA            
Function name             000d1676-000d1683    536574456e644f6646696c65                 SetEndOfFile         
Function name             000d1668-000d1673    556e6c6f636b46696c65                     UnlockFile           
Function name             000d165c-000d1665    4c6f636b46696c65                         LockFile             
Function name             000d1648-000d1659    466c75736846696c6542756666657273         FlushFileBuffers     
Function name             000d1636-000d1645    53657446696c65506f696e746572             SetFilePointer       
Function name             000d1622-000d1634    47657443757272656e7450726f63657373       GetCurrentProcess    
Function name             000d1610-000d1620    4475706c696361746548616e646c65           DuplicateHandle      
Function name             000d1604-000d160e    6c7374726370796e41                       lstrcpynA            
Function name             000d15f4-000d1601    5365744c6173744572726f72                 SetLastError         
Function name             000d15da-000d15f2    FileTimeToLocalFileTime 
Function name             000d15c2-000d15d7    46696c6554696d65546f53797374656d54696d65 FileTimeToSystemTime 
Function name             000d15b6-000d15c0    4c6f63616c46726565                       LocalFree            
Function name             000d159e-000d15b3    496e7465726c6f636b656444656372656d656e74 InterlockedDecrement 
Function name             000d1586-000d159b    496e7465726c6f636b6564496e6372656d656e74 InterlockedIncrement 
Function name             000d18fc-000d1909    47657453746448616e646c65                 GetStdHandle         
Function name             000d190c-000d1918    47657446696c6554797065                   GetFileType          
Function name             000d191a-000d1932    GetEnvironmentVariableA 
Function name             000d1934-000d1940    4865617044657374726f79                   HeapDestroy          
Function name             000d1942-000d194d    48656170437265617465                     HeapCreate           
Function name             000d1950-000d195c    5669727475616c46726565                   VirtualFree          
Function name             000d195e-000d1976    SetEnvironmentVariableA 
Function name             000d1978-000d1985    4c434d6170537472696e6741                 LCMapStringA         
Function name             000d1988-000d1995    4c434d6170537472696e6757                 LCMapStringW         
Function name             000d1998-000d19a5    5669727475616c416c6c6f63                 VirtualAlloc         
Function name             000d19a8-000d19b6    49734261645772697465507472               IsBadWritePtr        
Function name             000d19b8-000d19c7    476574537472696e675479706541             GetStringTypeA       
Function name             000d19ca-000d19d9    476574537472696e675479706557             GetStringTypeW       
Function name             000d19dc-000d19f8    SetUnhandledExceptionFilter 
Function name             000d19fa-000d1a09    436f6d70617265537472696e6741             CompareStringA       
Function name             000d1a0c-000d1a1b    436f6d70617265537472696e6757             CompareStringW       
Function name             000d1a1e-000d1a2b    497342616452656164507472                 IsBadReadPtr         
Function name             000d1a2e-000d1a3b    4973426164436f6465507472                 IsBadCodePtr         
Function name             000d1a3e-000d1a4b    53657453746448616e646c65                 SetStdHandle         
Function name             000d0876-000d0884    53757370656e64546872656164               SuspendThread        
Function name             000d0864-000d0874    5465726d696e617465546872656164           TerminateThread      
Function name             000d0854-000d0861    52656c656173654d75746578                 ReleaseMutex         
Function name             000d0844-000d0851    4372656174654d7574657841                 CreateMutexA         
Function name             000d0830-000d0841    43726561746553656d6170686f726541         CreateSemaphoreA     
Function name             000d0820-000d082d    526573756d65546872656164                 ResumeThread         
Function name             000d080c-000d081d    52656c6561736553656d6170686f7265         ReleaseSemaphore     
Function name             000d07f4-000d0809    456e746572437269746963616c53656374696f6e EnterCriticalSection 
Function name             000d07dc-000d07f1    4c65617665437269746963616c53656374696f6e LeaveCriticalSection 
Function name             000d07c8-000d07da    47657450726f66696c65537472696e6741       GetProfileStringA    
Function name             000d07bc-000d07c6    577269746546696c65                       WriteFile            
Function name             000d07a2-000d07b9    WaitForMultipleObjects 
Function name             000d0794-000d07a0    43726561746546696c6541                   CreateFileA          
Function name             000d0788-000d0791    5365744576656e74                         SetEvent             
Function name             000d0778-000d0786    46696e645265736f7572636541               FindResourceA        
Function name             000d0768-000d0775    4c6f61645265736f75726365                 LoadResource         
Function name             000d0758-000d0765    4c6f636b5265736f75726365                 LockResource         
Function name             000d074c-000d0755    5265616446696c65                         ReadFile             
Function name             000d0740-000d0749    6c7374726c656e57                         lstrlenW             
Function name             000d072a-000d073d    4765744d6f64756c6546696c654e616d6541     GetModuleFileNameA   
Function name             000d0714-000d0728    5769646543686172546f4d756c746942797465   WideCharToMultiByte  
Function name             000d06fe-000d0712    4d756c746942797465546f5769646543686172   MultiByteToWideChar  
Function name             000d06e8-000d06fb    47657443757272656e745468726561644964     GetCurrentThreadId   
Function name             000d06da-000d06e6    4578697450726f63657373                   ExitProcess          
Function name             000d06cc-000d06d7    476c6f62616c53697a65                     GlobalSize           
Function name             000d06be-000d06c9    476c6f62616c46726565                     GlobalFree           
Function name             000d06a6-000d06bc    DeleteCriticalSection 
Function name             000d068a-000d06a4    InitializeCriticalSection 
Function name             000d067e-000d0687    6c73747263617441                         lstrcatA             
Function name             000d0672-000d067b    6c7374726c656e41                         lstrlenA             
Function name             000d0668-000d0670    57696e45786563                           WinExec              
Function name             000d065c-000d0665    6c73747263707941                         lstrcpyA             
Function name             000d064c-000d065a    46696e644e65787446696c6541               FindNextFileA        
Function name             000d063c-000d064a    476c6f62616c5265416c6c6f63               GlobalReAlloc        
Function name             000d0630-000d0639    4865617046726565                         HeapFree             
Function name             000d0622-000d062e    486561705265416c6c6f63                   HeapReAlloc          
Function name             000d0610-000d061f    47657450726f6365737348656170             GetProcessHeap       
Function name             000d0604-000d060e    48656170416c6c6f63                       HeapAlloc            
Function name             000d05ee-000d0601    4765745573657244656661756c744c434944     GetUserDefaultLCID   
Function name             000d05da-000d05eb    47657446756c6c506174684e616d6541         GetFullPathNameA     
Function name             000d05cc-000d05d8    467265654c696272617279                   FreeLibrary          
Function name             000d05bc-000d05c9    4c6f61644c69627261727941                 LoadLibraryA         
Function name             000d05ac-000d05b9    4765744c6173744572726f72                 GetLastError         
Function name             000d059c-000d05aa    47657456657273696f6e457841               GetVersionExA        
Function name             000d057e-000d0599    WritePrivateProfileStringA 
Function name             000d056e-000d057b    437265617465546872656164                 CreateThread         
Function name             000d055e-000d056b    4372656174654576656e7441                 CreateEventA         
Function name             000d0556-000d055c    536c656570                               Sleep                
Function name             000d053a-000d0554    ExpandEnvironmentStringsA 
Function name             000d052c-000d0538    476c6f62616c416c6c6f63                   GlobalAlloc          
Function name             000d051e-000d0529    476c6f62616c4c6f636b                     GlobalLock           
Function name             000d050e-000d051b    476c6f62616c556e6c6f636b                 GlobalUnlock         
Function name             000d04fc-000d050b    46696e64466972737446696c6541             FindFirstFileA       
Function name             000d04f0-000d04fa    46696e64436c6f7365                       FindClose            
Function name             000d04da-000d04ed    47657446696c654174747269627574657341     GetFileAttributesA   
Function name             000d04ce-000d04d8    4d6f766546696c6541                       MoveFileA            
Function name             000d04c0-000d04cc    44656c65746546696c6541                   DeleteFileA          
Function name             000d04ac-000d04bd    4372656174654469726563746f727941         CreateDirectoryA     
Function name             000d0494-000d04a9    53657443757272656e744469726563746f727941 SetCurrentDirectoryA 
Function name             000d047c-000d0492    GetVolumeInformationA 
Function name             000d0468-000d0479    4765744d6f64756c6548616e646c6541         GetModuleHandleA     
Function name             000d0456-000d0465    47657450726f6341646472657373             GetProcAddress       
Function name             000d044c-000d0453    4d756c446976                             MulDiv               
Function name             000d043a-000d044a    476574436f6d6d616e644c696e6541           GetCommandLineA      
Function name             000d042a-000d0437    4765745469636b436f756e74                 GetTickCount         
Function name             000d0414-000d0428    57616974466f7253696e676c654f626a656374   WaitForSingleObject  
Function name             000d0406-000d0412    436c6f736548616e646c65                   CloseHandle          
DateTimeStamp             000cfc10-000cfc14    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d0f1e-000d0f28    5553455233322e646c6c                     USER32.dll           
Function name             000d0f14-000d0f1e    4c6f616449636f6e41                       LoadIconA            
Function name             000d0f00-000d0f11    5472616e736c6174654d657373616765         TranslateMessage     
Function name             000d0eec-000d0efd    447261774672616d65436f6e74726f6c         DrawFrameControl     
Function name             000d0ee0-000d0ee9    4472617745646765                         DrawEdge             
Function name             000d0ed0-000d0ede    44726177466f63757352656374               DrawFocusRect        
Function name             000d0ebe-000d0ece    57696e646f7746726f6d506f696e74           WindowFromPoint      
Function name             000d0eb0-000d0ebc    4765744d65737361676541                   GetMessageA          
Function name             000d0e9c-000d0ead    44697370617463684d65737361676541         DispatchMessageA     
Function name             000d0e8c-000d0e99    53657452656374456d707479                 SetRectEmpty         
Function name             000d0e70-000d0e89    RegisterClipboardFormatA 
Function name             000d0e54-000d0e6d    CreateIconFromResourceEx 
Function name             000d0e3a-000d0e51    CreateIconFromResource 
Function name             000d0e2c-000d0e37    4472617749636f6e4578                     DrawIconEx           
Function name             000d0e1a-000d0e2a    437265617465506f7075704d656e75           CreatePopupMenu      
Function name             000d0e0c-000d0e18    417070656e644d656e7541                   AppendMenuA          
Function name             000d0dfe-000d0e0a    4d6f646966794d656e7541                   ModifyMenuA          
Function name             000d0df0-000d0dfb    4372656174654d656e75                     CreateMenu           
Function name             000d0dd6-000d0dee    CreateAcceleratorTableA 
Function name             000d0dc6-000d0dd3    476574446c674374726c4944                 GetDlgCtrlID         
Function name             000d0db8-000d0dc3    4765745375624d656e75                     GetSubMenu           
Function name             000d0da6-000d0db5    456e61626c654d656e754974656d             EnableMenuItem       
Function name             000d0d94-000d0da3    436c69656e74546f53637265656e             ClientToScreen       
Function name             000d0d7c-000d0d91    456e756d446973706c617953657474696e677341 EnumDisplaySettingsA 
Function name             000d0d6e-000d0d79    4c6f6164496d61676541                     LoadImageA           
Function name             000d0d56-000d0d6c    SystemParametersInfoA 
Function name             000d0d48-000d0d53    53686f7757696e646f77                     ShowWindow           
Function name             000d0d36-000d0d46    497357696e646f77456e61626c6564           IsWindowEnabled      
Function name             000d0d1e-000d0d34    TranslateAcceleratorA 
Function name             000d0d10-000d0d1c    4765744b65795374617465                   GetKeyState          
Function name             000d0cf8-000d0d0e    CopyAcceleratorTableA 
Function name             000d0ce6-000d0cf6    506f7374517569744d657373616765           PostQuitMessage      
Function name             000d0cda-000d0ce3    49735a6f6f6d6564                         IsZoomed             
Function name             000d0cca-000d0cd8    476574436c617373496e666f41               GetClassInfoA        
Function name             000d0cb8-000d0cc7    44656657696e646f7750726f6341             DefWindowProcA       
Function name             000d0cae-000d0cb6    4765744d656e75                           GetMenu              
Function name             000d0ca4-000d0cac    5365744d656e75                           SetMenu              
Function name             000d0c94-000d0ca1    5065656b4d65737361676541                 PeekMessageA         
Function name             000d0c88-000d0c91    497349636f6e6963                         IsIconic             
Function name             000d0c7c-000d0c85    536574466f637573                         SetFocus             
Function name             000d0c6a-000d0c7a    47657441637469766557696e646f77           GetActiveWindow      
Function name             000d0c5e-000d0c68    47657457696e646f77                       GetWindow            
Function name             000d0c44-000d0c5c    DestroyAcceleratorTable 
Function name             000d0c34-000d0c41    53657457696e646f7752676e                 SetWindowRgn         
Function name             000d0c24-000d0c32    4765744d657373616765506f73               GetMessagePos        
Function name             000d0c12-000d0c21    53637265656e546f436c69656e74             ScreenToClient       
Function name             000d0bf8-000d0c0f    ChildWindowFromPointEx 
Function name             000d0bec-000d0bf5    436f707952656374                         CopyRect             
Function name             000d0bde-000d0bea    4c6f61644269746d617041                   LoadBitmapA          
Function name             000d0bd2-000d0bdb    57696e48656c7041                         WinHelpA             
Function name             000d0bc6-000d0bd0    4b696c6c54696d6572                       KillTimer            
Function name             000d0bba-000d0bc3    53657454696d6572                         SetTimer             
Function name             000d0ba8-000d0bb7    52656c6561736543617074757265             ReleaseCapture       
Function name             000d0b9a-000d0ba5    47657443617074757265                     GetCapture           
Function name             000d0b8c-000d0b97    53657443617074757265                     SetCapture           
Function name             000d0b7a-000d0b89    4765745363726f6c6c52616e6765             GetScrollRange       
Function name             000d0b68-000d0b77    5365745363726f6c6c52616e6765             SetScrollRange       
Function name             000d0b58-000d0b65    5365745363726f6c6c506f73                 SetScrollPos         
Function name             000d0b4e-000d0b56    53657452656374                           SetRect              
Function name             000d0b40-000d0b4c    496e666c61746552656374                   InflateRect          
Function name             000d0b30-000d0b3e    496e7465727365637452656374               IntersectRect        
Function name             000d0b22-000d0b2e    44657374726f7949636f6e                   DestroyIcon          
Function name             000d0b16-000d0b1f    5074496e52656374                         PtInRect             
Function name             000d0b08-000d0b13    4f666673657452656374                     OffsetRect           
Function name             000d0af6-000d0b06    497357696e646f7756697369626c65           IsWindowVisible      
Function name             000d0ae6-000d0af3    456e61626c6557696e646f77                 EnableWindow         
Function name             000d1fae-000d1fbf    556e7265676973746572436c61737341         UnregisterClassA     
Function name             000d0ac4-000d0ad3    47657457696e646f774c6f6e6741             GetWindowLongA       
Function name             000d0ab2-000d0ac1    53657457696e646f774c6f6e6741             SetWindowLongA       
Function name             000d0aa4-000d0ab0    476574537973436f6c6f72                   GetSysColor          
Function name             000d0a92-000d0aa2    53657441637469766557696e646f77           SetActiveWindow      
Function name             000d0a82-000d0a8f    536574437572736f72506f73                 SetCursorPos         
Function name             000d0a74-000d0a80    4c6f6164437572736f7241                   LoadCursorA          
Function name             000d0a68-000d0a72    536574437572736f72                       SetCursor            
Function name             000d0a60-000d0a66    4765744443                               GetDC                
Function name             000d0a54-000d0a5d    46696c6c52656374                         FillRect             
Function name             000d0a46-000d0a52    497352656374456d707479                   IsRectEmpty          
Function name             000d0a3a-000d0a44    52656c656173654443                       ReleaseDC            
Function name             000d0a30-000d0a38    49734368696c64                           IsChild              
Function name             000d0a22-000d0a2e    44657374726f794d656e75                   DestroyMenu          
Function name             000d0a0c-000d0a20    536574466f726567726f756e6457696e646f77   SetForegroundWindow  
Function name             000d09fc-000d0a0a    47657457696e646f7752656374               GetWindowRect        
Function name             000d09f0-000d09fa    457175616c52656374                       EqualRect            
Function name             000d09e0-000d09ed    55706461746557696e646f77                 UpdateWindow         
Function name             000d09d0-000d09dd    56616c696461746552656374                 ValidateRect         
Function name             000d09be-000d09cd    496e76616c696461746552656374             InvalidateRect       
Function name             000d09ae-000d09bc    476574436c69656e7452656374               GetClientRect        
Function name             000d09a2-000d09ab    476574466f637573                         GetFocus             
Function name             000d0996-000d09a0    476574506172656e74                       GetParent            
Function name             000d0986-000d0993    476574546f7057696e646f77                 GetTopWindow         
Function name             000d0976-000d0983    506f73744d65737361676541                 PostMessageA         
Function name             000d1a4e-000d1a5d    47657457696e646f775465787441             GetWindowTextA       
Function name             000d1a60-000d1a75    47657457696e646f77546578744c656e67746841 GetWindowTextLengthA 
Function name             000d1a78-000d1a83    43686172557070657241                     CharUpperA           
Function name             000d1a86-000d1a92    47657457696e646f774443                   GetWindowDC          
Function name             000d1a94-000d1a9f    426567696e5061696e74                     BeginPaint           
Function name             000d1aa2-000d1aab    456e645061696e74                         EndPaint             
Function name             000d1aae-000d1abd    546162626564546578744f757441             TabbedTextOutA       
Function name             000d1ac0-000d1aca    447261775465787441                       DrawTextA            
Function name             000d1acc-000d1ad8    47726179537472696e6741                   GrayStringA          
Function name             000d1ada-000d1ae5    476574446c674974656d                     GetDlgItem           
Function name             000d1ae8-000d1af6    44657374726f7957696e646f77               DestroyWindow        
Function name             000d1af8-000d1b13    CreateDialogIndirectParamA 
Function name             000d1b16-000d1b20    456e644469616c6f67                       EndDialog            
Function name             000d1b22-000d1b34    4765744e657874446c675461624974656d       GetNextDlgTabItem    
Function name             000d1b36-000d1b49    47657457696e646f77506c6163656d656e74     GetWindowPlacement   
Function name             000d1b4c-000d1b63    RegisterWindowMessageA 
Function name             000d1b66-000d1b7a    476574466f726567726f756e6457696e646f77   GetForegroundWindow  
Function name             000d1b7c-000d1b8f    4765744c617374416374697665506f707570     GetLastActivePopup   
Function name             000d1b92-000d1ba1    4765744d65737361676554696d65             GetMessageTime       
Function name             000d1ba4-000d1bb0    52656d6f766550726f7041                   RemovePropA          
Function name             000d1bb2-000d1bc2    43616c6c57696e646f7750726f6341           CallWindowProcA      
Function name             000d1bc4-000d1bcd    47657450726f7041                         GetPropA             
Function name             000d1bd0-000d1be4    556e686f6f6b57696e646f7773486f6f6b4578   UnhookWindowsHookEx  
Function name             000d1be6-000d1bef    53657450726f7041                         SetPropA             
Function name             000d1bf2-000d1c00    476574436c6173734c6f6e6741               GetClassLongA        
Function name             000d1c02-000d1c11    43616c6c4e657874486f6f6b4578             CallNextHookEx       
Function name             000d1c14-000d1c26    53657457696e646f7773486f6f6b457841       SetWindowsHookExA    
Function name             000d1c28-000d1c38    43726561746557696e646f77457841           CreateWindowExA      
Function name             000d1c3a-000d1c48    4765744d656e754974656d4944               GetMenuItemID        
Function name             000d1c4a-000d1c5b    4765744d656e754974656d436f756e74         GetMenuItemCount     
Function name             000d1c5e-000d1c6d    5265676973746572436c61737341             RegisterClassA       
Function name             000d1c70-000d1c7d    4765745363726f6c6c506f73                 GetScrollPos         
Function name             000d1c80-000d1c93    41646a75737457696e646f77526563744578     AdjustWindowRectEx   
Function name             000d1c96-000d1ca6    4d617057696e646f77506f696e7473           MapWindowPoints      
Function name             000d1ca8-000d1cbc    53656e64446c674974656d4d65737361676541   SendDlgItemMessageA  
Function name             000d1cbe-000d1ccd    5363726f6c6c57696e646f774578             ScrollWindowEx       
Function name             000d1cd0-000d1ce1    49734469616c6f674d65737361676541         IsDialogMessageA     
Function name             000d1ce4-000d1cf3    53657457696e646f775465787441             SetWindowTextA       
Function name             000d1cf6-000d1d01    4d6f766557696e646f77                     MoveWindow           
Function name             000d1d04-000d1d12    436865636b4d656e754974656d               CheckMenuItem        
Function name             000d1d14-000d1d27    5365744d656e754974656d4269746d617073     SetMenuItemBitmaps   
Function name             000d1d2a-000d1d37    4765744d656e755374617465                 GetMenuState         
Function name             000d1d3a-000d1d55    GetMenuCheckMarkDimensions 
Function name             000d1d58-000d1d66    476574436c6173734e616d6541               GetClassNameA        
Function name             000d1d68-000d1d79    4765744465736b746f7057696e646f77         GetDesktopWindow     
Function name             000d1d7c-000d1d88    4c6f6164537472696e6741                   LoadStringA          
Function name             000d1d8a-000d1d9b    476574537973436f6c6f724272757368         GetSysColorBrush     
Function name             000d096a-000d0973    497357696e646f77                         IsWindow             
Function name             000d095e-000d0968    536574506172656e74                       SetParent            
Function name             000d094e-000d095c    44657374726f79437572736f72               DestroyCursor        
Function name             000d093e-000d094b    53656e644d65737361676541                 SendMessageA         
Function name             000d092e-000d093b    53657457696e646f77506f73                 SetWindowPos         
Function name             000d0920-000d092c    4d657373616765426f7841                   MessageBoxA          
Function name             000d0910-000d091d    476574437572736f72506f73                 GetCursorPos         
Function name             000d08fc-000d090d    47657453797374656d4d657472696373         GetSystemMetrics     
Function name             000d08ea-000d08f9    456d707479436c6970626f617264             EmptyClipboard       
Function name             000d08d6-000d08e7    536574436c6970626f61726444617461         SetClipboardData     
Function name             000d08c6-000d08d4    4f70656e436c6970626f617264               OpenClipboard        
Function name             000d08b2-000d08c3    476574436c6970626f61726444617461         GetClipboardData     
Function name             000d08a0-000d08af    436c6f7365436c6970626f617264             CloseClipboard       
Function name             000d0894-000d089e    77737072696e746641                       wsprintfA            
Function name             000d0ad6-000d0ae3    52656472617757696e646f77                 RedrawWindow         
DateTimeStamp             000cfc24-000cfc28    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d1298-000d12a1    47444933322e646c6c                       GDI32.dll            
Function name             000d1f22-000d1f32    476574546578744d65747269637341           GetTextMetricsA      
Function name             000d1f18-000d1f1f    457363617065                             Escape               
Function name             000d1f0a-000d1f16    457874546578744f757441                   ExtTextOutA          
Function name             000d1efe-000d1f07    546578744f757441                         TextOutA             
Function name             000d1ef0-000d1efc    5265637456697369626c65                   RectVisible          
Function name             000d1ee4-000d1eee    507456697369626c65                       PtVisible            
Function name             000d1ed0-000d1ee1    47657456696577706f72744578744578         GetViewportExtEx     
Function name             000d1ebc-000d1ecd    45787453656c656374436c697052676e         ExtSelectClipRgn     
Function name             000d128c-000d1297    536574426b436f6c6f72                     SetBkColor           
Function name             000d1274-000d128a    CreateRectRgnIndirect 
Function name             000d1260-000d1272    53657453747265746368426c744d6f6465       SetStretchBltMode    
Function name             000d1252-000d125d    476574436c697052676e                     GetClipRgn           
Function name             000d123e-000d124f    437265617465506f6c79676f6e52676e         CreatePolygonRgn     
Function name             000d122e-000d123c    53656c656374436c697052676e               SelectClipRgn        
Function name             000d121e-000d122b    44656c6574654f626a656374                 DeleteObject         
Function name             000d120c-000d121b    43726561746544494269746d6170             CreateDIBitmap       
Function name             000d11f2-000d120a    GetSystemPaletteEntries 
Function name             000d11e2-000d11f0    43726561746550616c65747465               CreatePalette        
Function name             000d11d4-000d11df    53747265746368426c74                     StretchBlt           
Function name             000d11c4-000d11d2    53656c65637450616c65747465               SelectPalette        
Function name             000d11b2-000d11c1    5265616c697a6550616c65747465             RealizePalette       
Function name             000d11a6-000d11b0    476574444942697473                       GetDIBits            
Function name             000d1194-000d11a3    47657457696e646f774578744578             GetWindowExtEx       
Function name             000d1180-000d1191    47657456696577706f72744f72674578         GetViewportOrgEx     
Function name             000d116e-000d117d    47657457696e646f774f72674578             GetWindowOrgEx       
Function name             000d1162-000d116c    426567696e50617468                       BeginPath            
Function name             000d1158-000d1160    456e6450617468                           EndPath              
Function name             000d1148-000d1155    50617468546f526567696f6e                 PathToRegion         
Function name             000d1134-000d1146    437265617465456c6c697074696352676e       CreateEllipticRgn    
Function name             000d111e-000d1131    437265617465526f756e645265637452676e     CreateRoundRectRgn   
Function name             000d110e-000d111b    47657454657874436f6c6f72                 GetTextColor         
Function name             000d1102-000d110c    476574426b4d6f6465                       GetBkMode            
Function name             000d10f4-000d10ff    476574426b436f6c6f72                     GetBkColor           
Function name             000d10ea-000d10f2    476574524f5032                           GetROP2              
Function name             000d10d6-000d10e8    47657453747265746368426c744d6f6465       GetStretchBltMode    
Function name             000d10c4-000d10d4    476574506f6c7946696c6c4d6f6465           GetPolyFillMode      
Function name             000d10aa-000d10c1    CreateCompatibleBitmap 
Function name             000d109e-000d10a8    437265617465444341                       CreateDCA            
Function name             000d108e-000d109b    4372656174654269746d6170                 CreateBitmap         
Function name             000d107e-000d108b    53656c6563744f626a656374                 SelectObject         
Function name             000d1072-000d107c    43726561746550656e                       CreatePen            
Function name             000d1068-000d106f    506174426c74                             PatBlt               
Function name             000d105a-000d1065    436f6d62696e6552676e                     CombineRgn           
Function name             000d104a-000d1058    4372656174655265637452676e               CreateRectRgn        
Function name             000d1040-000d1048    46696c6c52676e                           FillRgn              
Function name             000d102c-000d103d    437265617465536f6c69644272757368         CreateSolidBrush     
Function name             000d1016-000d102a    437265617465466f6e74496e64697265637441   CreateFontIndirectA  
Function name             000d1004-000d1013    47657453746f636b4f626a656374             GetStockObject       
Function name             000d0ff6-000d1001    4765744f626a65637441                     GetObjectA           
Function name             000d0fec-000d0ff4    456e6450616765                           EndPage              
Function name             000d0fe2-000d0fe9    456e64446f63                             EndDoc               
Function name             000d0fd6-000d0fdf    44656c6574654443                         DeleteDC             
Function name             000d0fca-000d0fd4    5374617274446f6341                       StartDocA            
Function name             000d1e94-000d1ea4    4578636c756465436c697052656374           ExcludeClipRect      
Function name             000d1e86-000d1e91    476574436c6970426f78                     GetClipBox           
Function name             000d1e72-000d1e83    5363616c6557696e646f774578744578         ScaleWindowExtEx     
Function name             000d1e60-000d1e6f    53657457696e646f774578744578             SetWindowExtEx       
Function name             000d1e4e-000d1e5d    53657457696e646f774f72674578             SetWindowOrgEx       
Function name             000d1e38-000d1e4b    5363616c6556696577706f72744578744578     ScaleViewportExtEx   
Function name             000d1e24-000d1e35    53657456696577706f72744578744578         SetViewportExtEx     
Function name             000d1e0e-000d1e22    4f666673657456696577706f72744f72674578   OffsetViewportOrgEx  
Function name             000d1dfa-000d1e0b    53657456696577706f72744f72674578         SetViewportOrgEx     
Function name             000d1dec-000d1df7    5365744d61704d6f6465                     SetMapMode           
Function name             000d1ddc-000d1de9    53657454657874436f6c6f72                 SetTextColor         
Function name             000d1dd2-000d1dda    536574524f5032                           SetROP2              
Function name             000d1dc0-000d1dd0    536574506f6c7946696c6c4d6f6465           SetPolyFillMode      
Function name             000d1db4-000d1dbe    536574426b4d6f6465                       SetBkMode            
Function name             000d1da8-000d1db2    526573746f72654443                       RestoreDC            
Function name             000d1d9e-000d1da5    536176654443                             SaveDC               
Function name             000d0fbe-000d0fc8    537461727450616765                       StartPage            
Function name             000d0fb4-000d0fbb    426974426c74                             BitBlt               
Function name             000d0f9e-000d0fb1    437265617465436f6d70617469626c654443     CreateCompatibleDC   
Function name             000d0f94-000d0f9c    456c6c69707365                           Ellipse              
Function name             000d0f88-000d0f92    52656374616e676c65                       Rectangle            
Function name             000d0f7e-000d0f85    4c50746f4450                             LPtoDP               
Function name             000d0f74-000d0f7b    4450746f4c50                             DPtoLP               
Function name             000d0f60-000d0f71    47657443757272656e744f626a656374         GetCurrentObject     
Function name             000d0f54-000d0f5e    526f756e6452656374                       RoundRect            
Function name             000d0f3c-000d0f52    GetTextExtentPoint32A 
Function name             000d0f2c-000d0f3a    47657444657669636543617073               GetDeviceCaps        
Function name             000d1eb2-000d1eb9    4c696e65546f                             LineTo               
Function name             000d1ea6-000d1eaf    4d6f7665546f4578                         MoveToEx             
DateTimeStamp             000cfc38-000cfc3c    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d13fa-000d1403    57494e4d4d2e646c6c                       WINMM.dll            
Function name             000d12da-000d12e9    6d69646953747265616d53746f70             midiStreamStop       
Function name             000d12ca-000d12d7    6d6964694f75745265736574                 midiOutReset         
Function name             000d12b8-000d12c8    6d69646953747265616d436c6f7365           midiStreamClose      
Function name             000d13ea-000d13f9    776176654f757452657374617274             waveOutRestart       
Function name             000d13d0-000d13e7    waveOutUnprepareHeader 
Function name             000d13b8-000d13cd    776176654f757450726570617265486561646572 waveOutPrepareHeader 
Function name             000d13a8-000d13b5    776176654f75745772697465                 waveOutWrite         
Function name             000d1398-000d13a5    776176654f75745061757365                 waveOutPause         
Function name             000d12a4-000d12b6    6d69646953747265616d52657374617274       midiStreamRestart    
Function name             000d12ec-000d12fa    6d69646953747265616d4f7574               midiStreamOut        
Function name             000d12fc-000d1311    6d6964694f757450726570617265486561646572 midiOutPrepareHeader 
Function name             000d1388-000d1395    776176654f75745265736574                 waveOutReset         
Function name             000d1378-000d1385    776176654f7574436c6f7365                 waveOutClose         
Function name             000d1364-000d1376    776176654f75744765744e756d44657673       waveOutGetNumDevs    
Function name             000d1356-000d1362    776176654f75744f70656e                   waveOutOpen          
Function name             000d133c-000d1353    midiOutUnprepareHeader 
Function name             000d132a-000d1339    6d69646953747265616d4f70656e             midiStreamOpen       
Function name             000d1314-000d1327    6d69646953747265616d50726f7065727479     midiStreamProperty   
DateTimeStamp             000cfc4c-000cfc50    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d143a-000d1446    57494e53504f4f4c2e445256                 WINSPOOL.DRV         
Function name             000d1406-000d1413    436c6f73655072696e746572                 ClosePrinter         
Function name             000d1416-000d142a    446f63756d656e7450726f7065727469657341   DocumentPropertiesA  
Function name             000d142c-000d1439    4f70656e5072696e74657241                 OpenPrinterA         
DateTimeStamp             000cfc60-000cfc64    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d14ae-000d14ba    41445641504933322e646c6c                 ADVAPI32.dll         
Function name             000d144a-000d1456    526567436c6f73654b6579                   RegCloseKey          
Function name             000d1458-000d1469    526567517565727956616c7565457841         RegQueryValueExA     
Function name             000d146c-000d147a    5265674f70656e4b6579457841               RegOpenKeyExA        
Function name             000d147c-000d148b    52656753657456616c7565457841             RegSetValueExA       
Function name             000d148e-000d149c    5265674372656174654b657941               RegCreateKeyA        
Function name             000d1f8a-000d1f9a    5265674372656174654b6579457841           RegCreateKeyExA      
Function name             000d149e-000d14ad    526567517565727956616c756541             RegQueryValueA       
DateTimeStamp             000cfc74-000cfc78    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d14e0-000d14eb    5348454c4c33322e646c6c                   SHELL32.dll          
Function name             000d14be-000d14cc    5368656c6c4578656375746541               ShellExecuteA        
Function name             000d14ce-000d14e0    5368656c6c5f4e6f7469667949636f6e41       Shell_NotifyIconA    
DateTimeStamp             000cfc88-000cfc8c    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d153e-000d1547    6f6c6533322e646c6c                       ole32.dll            
Function name             000d1f9c-000d1fac    434c53494446726f6d50726f674944           CLSIDFromProgID      
Function name             000d14ee-000d14f5    4f6c6552756e                             OleRun               
Function name             000d14f8-000d1509    436f437265617465496e7374616e6365         CoCreateInstance     
Function name             000d151e-000d152e    4f6c65556e696e697469616c697a65           OleUninitialize      
Function name             000d1530-000d153e    4f6c65496e697469616c697a65               OleInitialize        
Function name             000d150c-000d151c    434c53494446726f6d537472696e67           CLSIDFromString      
DateTimeStamp             000cfc9c-000cfca0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d1548-000d1554    4f4c4541555433322e646c6c                 OLEAUT32.dll         
Ordinal                   000d009c-000d00a0    13000080                                 ....                 0x13 
Ordinal                   000d009c-000d00a0    14000080                                 ....                 0x14 
Ordinal                   000d009c-000d00a0    11000080                                 ....                 0x11 
Ordinal                   000d009c-000d00a0    18000080                                 ....                 0x18 
Ordinal                   000d009c-000d00a0    17000080                                 ....                 0x17 
Ordinal                   000d009c-000d00a0    19000080                                 ....                 0x19 
Ordinal                   000d009c-000d00a0    0b000080                                 ....                 0xb 
Ordinal                   000d009c-000d00a0    08000080                                 ....                 0x8 
Ordinal                   000d009c-000d00a0    02000080                                 ....                 0x2 
Ordinal                   000d009c-000d00a0    a3000080                                 ....                 0xa3 
Ordinal                   000d009c-000d00a0    a5000080                                 ....                 0xa5 
Ordinal                   000d009c-000d00a0    a1000080                                 ....                 0xa1 
Ordinal                   000d009c-000d00a0    ba000080                                 ....                 0xba 
Ordinal                   000d009c-000d00a0    09000080                                 ....                 0x9 
Ordinal                   000d009c-000d00a0    0c000080                                 ....                 0xc 
DateTimeStamp             000cfcb0-000cfcb4    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d156a-000d1576    434f4d43544c33322e646c6c                 COMCTL32.dll         
Function name             000d1558-000d156a    496d6167654c6973745f44657374726f79       ImageList_Destroy    
Ordinal                   000cfd20-000cfd24    11000080                                 ....                 0x11 
DateTimeStamp             000cfcc4-000cfcc8    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d1578-000d1582    5753325f33322e646c6c                     WS2_32.dll           
Ordinal                   000d03a8-000d03ac    0c000080                                 ....                 0xc 
Ordinal                   000d03a8-000d03ac    74000080                                 t...                 0x74 
Ordinal                   000d03a8-000d03ac    03000080                                 ....                 0x3 
Ordinal                   000d03a8-000d03ac    65000080                                 e...                 0x65 
Ordinal                   000d03a8-000d03ac    11000080                                 ....                 0x11 
Ordinal                   000d03a8-000d03ac    0a000080                                 ....                 0xa 
Ordinal                   000d03a8-000d03ac    10000080                                 ....                 0x10 
Ordinal                   000d03a8-000d03ac    05000080                                 ....                 0x5 
Ordinal                   000d03a8-000d03ac    01000080                                 ....                 0x1 
Ordinal                   000d03a8-000d03ac    0e000080                                 ....                 0xe 
DateTimeStamp             000cfcd8-000cfcdc    00000000                                 ....                 Thu Jan  1 01:00:00 1970 
Name                      000d1f7a-000d1f86    636f6d646c6733322e646c6c                 comdlg32.dll         
Function name             000d1f44-000d1f55    4765745361766546696c654e616d6541         GetSaveFileNameA     
Function name             000d1f58-000d1f69    4765744f70656e46696c654e616d6541         GetOpenFileNameA     
Function name             000d1f6c-000d1f79    43686f6f7365436f6c6f7241                 ChooseColorA         
Function name             000d1f34-000d1f42    47657446696c655469746c6541               GetFileTitleA        
DateTimeStamp             000cfcec-000cfcf0    00000000                                 ....                 Thu Jan  1 01:00:00 1970 

*Very Strange entropy*
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.cmdline                                                                     
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
PID     Process Args

4       System  Required memory at 0x20 is not valid (process exited?)
108     Registry        Required memory at 0x20 is not valid (process exited?)
320     smss.exe        \SystemRoot\System32\smss.exe
448     csrss.exe       %SystemRoot%\system32\csrss.exe ObjectDirectory=\Windows SharedSection=1024,20480,768 Windows=On SubSystemType=Windows ServerDll=basesrv,1 ServerDll=winsrv:UserServerDllInitialization,3 ServerDll=sxssrv,4 ProfileControl=Off MaxRequestThreads=16
524     wininit.exe     wininit.exe
532     csrss.exe       %SystemRoot%\system32\csrss.exe ObjectDirectory=\Windows SharedSection=1024,20480,768 Windows=On SubSystemType=Windows ServerDll=basesrv,1 ServerDll=winsrv:UserServerDllInitialization,3 ServerDll=sxssrv,4 ProfileControl=Off MaxRequestThreads=16
624     winlogon.exe    winlogon.exe
660     services.exe    C:\Windows\system32\services.exe
676     lsass.exe       C:\Windows\system32\lsass.exe
808     svchost.exe     C:\Windows\system32\svchost.exe -k DcomLaunch -p
836     fontdrvhost.ex  "fontdrvhost.exe"
844     fontdrvhost.ex  "fontdrvhost.exe"
928     svchost.exe     C:\Windows\system32\svchost.exe -k RPCSS -p
984     svchost.exe     C:\Windows\system32\svchost.exe -k DcomLaunch -p -s LSM
364     LogonUI.exe     Required memory at 0x6fa411a020 is not valid (process exited?)
372     dwm.exe "dwm.exe"
740     svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s gpsvc
1068    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p -s lmhosts
1136    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p -s EventLog
1144    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s Schedule
1156    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s ProfSvc
1164    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s NcbService
1172    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNetworkRestricted -p -s TimeBrokerSvc
1260    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetwork -p
1384    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s nsi
1420    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s UserManager
1452    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNetworkRestricted -p -s Dhcp
1644    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s DispBrokerDesktopSvc
1684    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p -s NlaSvc
1716    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s EventSystem
1724    svchost.exe     C:\Windows\system32\svchost.exe -k LocalSystemNetworkRestricted -p -s SysMain
1740    svchost.exe     C:\Windows\System32\svchost.exe -k netsvcs -p -s Themes
1828    MemCompression  Required memory at 0x20 is not valid (process exited?)
1844    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s SENS
1916    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s AudioEndpointBuilder
1932    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s FontCache
1944    svchost.exe     C:\Windows\System32\svchost.exe -k LocalService -p -s netprofm
2004    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNetworkRestricted -p -s WinHttpAutoProxySvc
2092    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
2244    svchost.exe     C:\Windows\system32\svchost.exe -k NetworkService -p -s Dnscache
2280    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p
2288    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNetworkRestricted -p
2328    svchost.exe     C:\Windows\system32\svchost.exe -k appmodel -p -s StateRepository
2384    svchost.exe     C:\Windows\System32\svchost.exe -k netsvcs -p -s ShellHWDetection
2484    svchost.exe     C:\Windows\system32\svchost.exe -k LocalServiceNoNetworkFirewall -p
2500    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p -s DoSvc
2564    spoolsv.exe     C:\Windows\System32\spoolsv.exe
2612    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p
2704    svchost.exe     C:\Windows\System32\svchost.exe -k NetworkService -p -s LanmanWorkstation
2760    sihost.exe      sihost.exe
2776    svchost.exe     C:\Windows\system32\svchost.exe -k UnistackSvcGroup -s CDPUserSvc
2864    svchost.exe     C:\Windows\system32\svchost.exe -k UnistackSvcGroup -s WpnUserService
2876    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s Winmgmt
2912    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s IKEEXT
2920    svchost.exe     C:\Windows\system32\svchost.exe -k NetworkServiceNetworkRestricted -p -s PolicyAgent
2972    svchost.exe     C:\Windows\system32\svchost.exe -k NetworkService -p -s CryptSvc
2988    svchost.exe     C:\Windows\System32\svchost.exe -k utcsvc -p
2996    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNoNetwork -p -s DPS
3040    svchost.exe     C:\Windows\System32\svchost.exe -k NetSvcs -p -s iphlpsvc
2872    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s TokenBroker
3116    taskhostw.exe   taskhostw.exe {222A245B-E637-4AE9-A93F-A59CA119A75E}
3128    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s LanmanServer
3160    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s SstpSvc
3208    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s TrkWks
3248    VGAuthService.  "C:\Program Files\VMware\VMware Tools\VMware VGAuth\VGAuthService.exe"
3256    vm3dservice.ex  C:\Windows\system32\vm3dservice.exe
3288    wlms.exe        C:\Windows\system32\wlms\wlms.exe
3296    vmtoolsd.exe    "C:\Program Files\VMware\VMware Tools\vmtoolsd.exe"
3356    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s WpnService
3420    svchost.exe     C:\Windows\System32\svchost.exe -k LocalService -p -s WdiServiceHost
3544    vm3dservice.ex  vm3dservice.exe -n
3692    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s TabletInputService
3852    svchost.exe     C:\Windows\System32\svchost.exe -k netsvcs
3936    ctfmon.exe      "ctfmon.exe"
3104    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s CDPSvc
4276    dllhost.exe     C:\Windows\system32\dllhost.exe /Processid:{02D4B3F1-FD88-11D1-960D-00805FC79235}
4416    svchost.exe     C:\Windows\system32\svchost.exe -k wsappx -p -s AppXSvc
4492    WmiPrvSE.exe    C:\Windows\system32\wbem\wmiprvse.exe
4508    userinit.exe    Required memory at 0xacd1069020 is not valid (process exited?)
4568    explorer.exe    C:\Windows\Explorer.EXE
4796    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -s RmSvc
4836    msdtc.exe       C:\Windows\System32\msdtc.exe
3152    taskhostw.exe   taskhostw.exe
3228    svchost.exe     C:\Windows\System32\svchost.exe -k wsappx -p -s ClipSVC
4760    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s WdiSystemHost
5132    svchost.exe     C:\Windows\system32\svchost.exe -k LocalSystemNetworkRestricted -p -s PcaSvc
5220    svchost.exe     C:\Windows\system32\svchost.exe -k ClipboardSvcGroup -p -s cbdhsvc
5676    StartMenuExper  "C:\Windows\SystemApps\Microsoft.Windows.StartMenuExperienceHost_cw5n1h2txyewy\StartMenuExperienceHost.exe" -ServerName:App.AppXywbrabmsek0gm3tkwpr5kwzbs55tkqay.mca
5932    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s UsoSvc
5948    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
2128    SearchApp.exe   "C:\Windows\SystemApps\Microsoft.Windows.Search_cw5n1h2txyewy\SearchApp.exe" -ServerName:CortanaUI.AppX8z9r6jm96hw4bsbneegw0kyxx296wr9t.mca
6216    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
6252    SearchIndexer.  C:\Windows\system32\SearchIndexer.exe /Embedding
6504    svchost.exe     C:\Windows\system32\svchost.exe -k appmodel -p -s camsvc
6964    LockApp.exe     "C:\Windows\SystemApps\Microsoft.LockApp_cw5n1h2txyewy\LockApp.exe" -ServerName:WindowsDefaultLockScreen.AppX7y4nbzq37zn4ks9k7amqjywdat7d3j2z.mca
7068    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
5592    svchost.exe     C:\Windows\system32\svchost.exe -k LocalService -p -s BthAvctpSvc
2928    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
7484    smartscreen.ex  C:\Windows\System32\smartscreen.exe -Embedding
7540    SecurityHealth  "C:\Windows\System32\SecurityHealthSystray.exe" 
7580    SecurityHealth  C:\Windows\system32\SecurityHealthService.exe
7684    vmtoolsd.exe    "C:\Program Files\VMware\VMware Tools\vmtoolsd.exe" -n vmusr
7780    OneDrive.exe    "C:\Users\alex\AppData\Local\Microsoft\OneDrive\OneDrive.exe" /background
6984    WmiPrvSE.exe    C:\Windows\system32\wbem\wmiprvse.exe
6500    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s Appinfo
7272    audiodg.exe     C:\Windows\system32\AUDIODG.EXE 0x4b8
4628    ChromeSetup.ex  "C:\Users\alex\Downloads\ChromeSetup.exe" 
7380    svchost.exe     C:\Windows\system32\svchost.exe -k netsvcs -p -s lfsvc
4792    SkypeApp.exe    "C:\Program Files\WindowsApps\Microsoft.SkypeApp_14.53.77.0_x64__kzf8qxf38zg5c\SkypeApp.exe" -ServerName:App.AppXffn3yxqvgawq9fpmnhy90fr3y01d1t5b.mca
7948    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
5624    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
7112    ApplicationFra  C:\Windows\system32\ApplicationFrameHost.exe -Embedding
5912    WWAHost.exe     "C:\Windows\system32\wwahost.exe" -ServerName:Microsoft.MicrosoftOfficeHub.wwa
8420    dllhost.exe     C:\Windows\system32\DllHost.exe /Processid:{973D20D7-562D-44B9-B70B-5A0F49CCDF3F}
8728    WinStore.App.e  "C:\Program Files\WindowsApps\Microsoft.WindowsStore_11910.1002.5.0_x64__8wekyb3d8bbwe\WinStore.App.exe" -ServerName:App.AppXc75wvwned5vhz4xyxxecvgdjhdkgsdza.mca
8848    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
3832    svchost.exe     C:\Windows\System32\svchost.exe -k UnistackSvcGroup
7968    svchost.exe     C:\Windows\System32\svchost.exe -k LocalSystemNetworkRestricted -p -s StorSvc
7040    SgrmBroker.exe  C:\Windows\system32\SgrmBroker.exe
2544    svchost.exe     C:\Windows\System32\svchost.exe -k LocalServiceNetworkRestricted -p -s wscsvc
7500    MicrosoftEdgeU  "C:\Program Files (x86)\Microsoft\EdgeUpdate\MicrosoftEdgeUpdate.exe" /c
6080    svchost.exe     Required memory at 0xe4d2891020 is not valid (process exited?)
2964    WMIADAP.exe     wmiadap.exe /F /T /R
2608    ShellExperienc  "C:\Windows\SystemApps\ShellExperienceHost_cw5n1h2txyewy\ShellExperienceHost.exe" -ServerName:App.AppXtk181tbxbce2qsex02s8tw7hfxa9xb3t.mca
2220    RuntimeBroker.  C:\Windows\System32\RuntimeBroker.exe -Embedding
8696    SearchProtocol  "C:\Windows\system32\SearchProtocolHost.exe" Global\UsGthrFltPipeMssGthrPipe2_ Global\UsGthrCtrlFltPipeMssGthrPipe2 1 -2147483646 "Software\Microsoft\Windows Search" "Mozilla/4.0 (compatible; MSIE 6.0; Windows NT; MS Search 4.0 Robot)" "C:\ProgramData\Microsoft\Search\Data\Temp\usgthrsvc" "DownLevelDaemon" 
3004    SearchFilterHo  "C:\Windows\system32\SearchFilterHost.exe" 0 812 816 824 8192 820 796 
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.netstat
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Offset  Proto   LocalAddr       LocalPort       ForeignAddr     ForeignPort     State   PID     Owner   Created

0xca82b7deeb20  TCPv4   192.168.19.133  49763   2.18.162.9      443     ESTABLISHED     2500    svchost.exe     2024-02-01 19:52:57.000000 
0xca82b7abdaf0  TCPv4   192.168.19.133  49739   40.115.3.253    443     ESTABLISHED     3356    svchost.exe     2024-02-01 19:51:25.000000 
0xca82b87e8a20  TCPv4   192.168.19.133  49697   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b8bd7a20  TCPv4   192.168.19.133  49695   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b7861a20  TCPv4   192.168.19.133  49761   2.16.149.135    80      ESTABLISHED     2500    svchost.exe     2024-02-01 19:52:57.000000 
0xca82b87f3010  TCPv4   192.168.19.133  49691   192.229.221.95  80      CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b8005a20  TCPv4   192.168.19.133  49693   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b3fc74d0  TCPv4   192.168.19.133  49759   2.18.162.9      443     ESTABLISHED     2500    svchost.exe     2024-02-01 19:52:56.000000 
0xca82b8ba9a20  TCPv4   192.168.19.133  49699   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b8b98a20  TCPv4   192.168.19.133  49760   2.18.162.9      443     ESTABLISHED     2500    svchost.exe     2024-02-01 19:52:57.000000 
0xca82b7f1fa20  TCPv4   192.168.19.133  49692   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b8564050  TCPv4   192.168.19.133  49755   20.199.120.85   443     ESTABLISHED     3356    svchost.exe     2024-02-01 19:52:25.000000 
0xca82b38b0730  TCPv4   192.168.19.133  49765   52.179.219.14   443     ESTABLISHED     2500    svchost.exe     2024-02-01 19:52:58.000000 
0xca82b78cba20  TCPv4   192.168.19.133  49694   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b7e5a700  TCPv4   192.168.19.133  49700   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b8bc2b30  TCPv4   192.168.19.133  49682   58.64.204.181   5202    SYN_SENT        4628    ChromeSetup.ex  2024-02-01 19:48:51.000000 
0xca82b8baea20  TCPv4   192.168.19.133  49696   95.100.200.202  443     CLOSE_WAIT      5912    WWAHost.exe     2024-02-01 19:49:20.000000 
0xca82b1c2ed30  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       928     svchost.exe     2024-02-01 19:48:24.000000 
0xca82b1c2ed30  TCPv6   ::      135     ::      0       LISTENING       928     svchost.exe     2024-02-01 19:48:24.000000 
0xca82b1c2e0d0  TCPv4   0.0.0.0 135     0.0.0.0 0       LISTENING       928     svchost.exe     2024-02-01 19:48:24.000000 
0xca82b3fe2a70  TCPv4   192.168.19.133  139     0.0.0.0 0       LISTENING       4       System  2024-02-01 19:48:26.000000 
0xca82b0eadb50  TCPv4   0.0.0.0 445     0.0.0.0 0       LISTENING       4       System  2024-02-01 19:48:25.000000 
0xca82b0eadb50  TCPv6   ::      445     ::      0       LISTENING       4       System  2024-02-01 19:48:25.000000 
0xca82b3fe19f0  TCPv4   0.0.0.0 5040    0.0.0.0 0       LISTENING       3104    svchost.exe     2024-02-01 19:48:31.000000 
0xca82b0ead9f0  TCPv4   0.0.0.0 7680    0.0.0.0 0       LISTENING       2500    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b0ead9f0  TCPv6   ::      7680    ::      0       LISTENING       2500    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b1c2ebd0  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       676     lsass.exe       2024-02-01 19:48:24.000000 
0xca82b1c2ebd0  TCPv6   ::      49664   ::      0       LISTENING       676     lsass.exe       2024-02-01 19:48:24.000000 
0xca82b1c2e910  TCPv4   0.0.0.0 49664   0.0.0.0 0       LISTENING       676     lsass.exe       2024-02-01 19:48:24.000000 
0xca82b1c2ee90  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       524     wininit.exe     2024-02-01 19:48:24.000000 
0xca82b1c2ee90  TCPv6   ::      49665   ::      0       LISTENING       524     wininit.exe     2024-02-01 19:48:24.000000 
0xca82b1c2d470  TCPv4   0.0.0.0 49665   0.0.0.0 0       LISTENING       524     wininit.exe     2024-02-01 19:48:24.000000 
0xca82b1c2e230  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1136    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b1c2e230  TCPv6   ::      49666   ::      0       LISTENING       1136    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b1c2d5d0  TCPv4   0.0.0.0 49666   0.0.0.0 0       LISTENING       1136    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b37e9a70  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       1144    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b37e9a70  TCPv6   ::      49667   ::      0       LISTENING       1144    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b1c2e7b0  TCPv4   0.0.0.0 49667   0.0.0.0 0       LISTENING       1144    svchost.exe     2024-02-01 19:48:24.000000 
0xca82b0eadcb0  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       2564    spoolsv.exe     2024-02-01 19:48:25.000000 
0xca82b0eadcb0  TCPv6   ::      49668   ::      0       LISTENING       2564    spoolsv.exe     2024-02-01 19:48:25.000000 
0xca82b0ead5d0  TCPv4   0.0.0.0 49668   0.0.0.0 0       LISTENING       2564    spoolsv.exe     2024-02-01 19:48:25.000000 
0xca82b3fe11b0  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       660     services.exe    2024-02-01 19:48:25.000000 
0xca82b3fe11b0  TCPv6   ::      49669   ::      0       LISTENING       660     services.exe    2024-02-01 19:48:25.000000 
0xca82b3fe2390  TCPv4   0.0.0.0 49669   0.0.0.0 0       LISTENING       660     services.exe    2024-02-01 19:48:25.000000 
0xca82b711f470  TCPv4   0.0.0.0 49670   0.0.0.0 0       LISTENING       2920    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b711f470  TCPv6   ::      49670   ::      0       LISTENING       2920    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b711f050  TCPv4   0.0.0.0 49670   0.0.0.0 0       LISTENING       2920    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b748db00  UDPv4   192.168.19.133  137     *       0               4       System  2024-02-01 19:48:26.000000 
0xca82b748d650  UDPv4   192.168.19.133  138     *       0               4       System  2024-02-01 19:48:26.000000 
0xca82b3d5f6f0  UDPv4   0.0.0.0 500     *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b3d5f6f0  UDPv6   ::      500     *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b3d5e750  UDPv4   0.0.0.0 500     *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b3d5fba0  UDPv4   0.0.0.0 4500    *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b3d5fba0  UDPv6   ::      4500    *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b3d5f560  UDPv4   0.0.0.0 4500    *       0               2912    svchost.exe     2024-02-01 19:48:25.000000 
0xca82b748e460  UDPv4   0.0.0.0 5353    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b748e460  UDPv6   ::      5353    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b748e780  UDPv4   0.0.0.0 5353    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b7492150  UDPv4   0.0.0.0 5355    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b7492150  UDPv6   ::      5355    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b748fd60  UDPv4   0.0.0.0 5355    *       0               2244    svchost.exe     2024-02-01 19:48:26.000000 
0xca82b3f676a0  UDPv4   127.0.0.1       60166   *       0               3040    svchost.exe     2024-02-01 19:48:25.000000 
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ vol -f memory.dmp windows.sessions
Volatility 3 Framework 2.4.0
Progress:  100.00               PDB scanning finished                                
Session ID      Session Type    Process ID      Process User Name       Create Time

N/A     -       4       System  -       2024-02-01 19:48:22.000000 
N/A     -       108     Registry        -       2024-02-01 19:48:15.000000 
N/A     -       320     smss.exe        -       2024-02-01 19:48:22.000000 
0       -       448     csrss.exe       /SYSTEM 2024-02-01 19:48:23.000000 
0       -       524     wininit.exe     /SYSTEM 2024-02-01 19:48:23.000000 
0       -       660     services.exe    /SYSTEM 2024-02-01 19:48:23.000000 
0       -       676     lsass.exe       /SYSTEM 2024-02-01 19:48:23.000000 
0       -       808     svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       844     fontdrvhost.ex  Font Driver Host/UMFD-0 2024-02-01 19:48:24.000000 
0       -       928     svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       984     svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       740     svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1068    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1136    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1144    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1156    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1164    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1172    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1260    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1384    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1420    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1452    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1644    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1684    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1716    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:24.000000 
0       -       1724    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1740    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1844    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1916    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:24.000000 
0       -       1932    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       1944    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2004    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2092    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2244    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2280    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2288    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2328    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2384    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2484    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2500    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2564    spoolsv.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2612    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       2704    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2876    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2912    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2920    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2972    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2988    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2996    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       3040    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       2872    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3128    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3160    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       3208    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3248    VGAuthService.  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3256    vm3dservice.ex  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3288    wlms.exe        WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3296    vmtoolsd.exe    WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3356    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3420    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:25.000000 
0       -       3692    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3852    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
0       -       3104    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:26.000000 
0       -       4276    dllhost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:26.000000 
0       -       4416    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:26.000000 
0       -       4492    WmiPrvSE.exe    WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:26.000000 
0       -       4796    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:26.000000 
0       -       4836    msdtc.exe       WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:26.000000 
0       -       3228    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:28.000000 
0       -       4760    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:28.000000 
0       -       5132    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:28.000000 
0       -       5932    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:30.000000 
0       -       6252    SearchIndexer.  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:30.000000 
0       -       6504    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:30.000000 
0       -       5592    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:31.000000 
0       -       7580    SecurityHealth  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:41.000000 
0       -       6984    WmiPrvSE.exe    WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:46.000000 
0       -       6500    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:49.000000 
0       -       7272    audiodg.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:48:49.000000 
0       -       7380    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:49:00.000000 
0       -       7968    svchost.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:50:05.000000 
0       -       7040    SgrmBroker.exe  -       2024-02-01 19:50:26.000000 
0       -       2544    svchost.exe     NT AUTHORITY/LOCAL SERVICE      2024-02-01 19:50:26.000000 
0       -       7500    MicrosoftEdgeU  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:51:24.000000 
0       -       6080    svchost.exe     -       2024-02-01 19:51:24.000000 
0       -       2964    WMIADAP.exe     WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:52:25.000000 
0       -       8696    SearchProtocol  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:53:28.000000 
0       -       3004    SearchFilterHo  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:53:28.000000 
1       -       532     csrss.exe       /SYSTEM 2024-02-01 19:48:23.000000 
1       -       624     winlogon.exe    /SYSTEM 2024-02-01 19:48:23.000000 
1       -       836     fontdrvhost.ex  Font Driver Host/UMFD-1 2024-02-01 19:48:24.000000 
1       -       364     LogonUI.exe     -       2024-02-01 19:48:24.000000 
1       -       372     dwm.exe /SYSTEM 2024-02-01 19:48:24.000000 
1       -       2760    sihost.exe      DESKTOP-8BINKVB/alex    2024-02-01 19:48:25.000000 
1       -       2776    svchost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:48:25.000000 
1       -       2864    svchost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:48:25.000000 
1       -       3116    taskhostw.exe   DESKTOP-8BINKVB/alex    2024-02-01 19:48:25.000000 
1       -       3544    vm3dservice.ex  WORKGROUP/DESKTOP-8BINKVB$      2024-02-01 19:48:25.000000 
1       -       3936    ctfmon.exe      DESKTOP-8BINKVB/alex    2024-02-01 19:48:25.000000 
1       -       4508    userinit.exe    -       2024-02-01 19:48:26.000000 
1       Console 4568    explorer.exe    DESKTOP-8BINKVB/alex    2024-02-01 19:48:26.000000 
1       -       3152    taskhostw.exe   DESKTOP-8BINKVB/alex    2024-02-01 19:48:27.000000 
1       -       5220    svchost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:48:28.000000 
1       -       5676    StartMenuExper  DESKTOP-8BINKVB/alex    2024-02-01 19:48:30.000000 
1       -       5948    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:48:30.000000 
1       -       2128    SearchApp.exe   DESKTOP-8BINKVB/alex    2024-02-01 19:48:30.000000 
1       -       6216    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:48:30.000000 
1       -       6964    LockApp.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:48:31.000000 
1       -       7068    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:48:31.000000 
1       -       2928    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:48:32.000000 
1       -       7484    smartscreen.ex  DESKTOP-8BINKVB/alex    2024-02-01 19:48:41.000000 
1       Console 7540    SecurityHealth  DESKTOP-8BINKVB/alex    2024-02-01 19:48:41.000000 
1       Console 7684    vmtoolsd.exe    DESKTOP-8BINKVB/alex    2024-02-01 19:48:41.000000 
1       Console 7780    OneDrive.exe    DESKTOP-8BINKVB/alex    2024-02-01 19:48:42.000000 
1       -       4628    ChromeSetup.ex  DESKTOP-8BINKVB/alex    2024-02-01 19:48:50.000000 
1       -       4792    SkypeApp.exe    DESKTOP-8BINKVB/alex    2024-02-01 19:49:06.000000 
1       -       7948    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:49:08.000000 
1       -       5624    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:49:19.000000 
1       -       7112    ApplicationFra  DESKTOP-8BINKVB/alex    2024-02-01 19:49:19.000000 
1       -       5912    WWAHost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:49:19.000000 
1       -       8420    dllhost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:49:21.000000 
1       -       8728    WinStore.App.e  -       2024-02-01 19:49:34.000000 
1       -       8848    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:49:36.000000 
1       -       3832    svchost.exe     DESKTOP-8BINKVB/alex    2024-02-01 19:50:05.000000 
1       -       2608    ShellExperienc  DESKTOP-8BINKVB/alex    2024-02-01 19:52:26.000000 
1       -       2220    RuntimeBroker.  DESKTOP-8BINKVB/alex    2024-02-01 19:52:27.000000 
N/A     -       1828    MemCompression  -       2024-02-01 19:48:24.000000 
                                                                                                                                                                                                                                           
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

 - https://ipinfo.io/58.64.204.181/json
```json
    {
      "ip": "58.64.204.181",
      "city": "Hong Kong",
      "region": "Hong Kong",
      "country": "HK",
      "loc": "22.2783,114.1747",
      "org": "AS17444 HKBN Enterprise Solutions Limited",
      "timezone": "Asia/Hong_Kong",
      "readme": "https://ipinfo.io/missingauth"
    }
```

 - https://www.virustotal.com/gui/file/1ac890f5fa78c857de42a112983357b0892537b73223d7ec1e1f43f8fc6b7496/detection
     - 67/72
 - https://www.virustotal.com/gui/file/1ac890f5fa78c857de42a112983357b0892537b73223d7ec1e1f43f8fc6b7496/details
     - History
         - Creation Time
         - 2019-12-01 08:36:04 UTC 
         - First Submission
         - 2024-02-03 00:02:57 UTC 
         - Last Submission
         - 2024-08-25 16:41:51 UTC 
         - Last Analysis
         - 2024-04-05 18:37:02 UTC
 - https://www.virustotal.com/gui/file/1ac890f5fa78c857de42a112983357b0892537b73223d7ec1e1f43f8fc6b7496/relations
     - Contacted Domains (2)
         - ddos.dnsnb8.net 10 / 94 2020-08-13  Dynadot Inc
         - dnsnb8.net       6 / 94 2020-08-13  Dynadot Inc

1. We need to identify the process responsible for this suspicious behavior. What is the name of the suspicious process ? ChromeSetup.exe
2. To eradicate the malware, what is the exact file path of the process executable ? C:\Users\alex\Downloads\ChromeSetup.exe
3. Identifying network connections is crucial for understanding the malware's communication strategy. What is the IP address it attempted to connect to ? 58.64.204.181
4. To pinpoint the geographical origin of the attack, which city is associated with the IP address the malware communicated with ? Hong Kong
5. Hashes provide a unique identifier for files, aiding in detecting similar threats across machines. What is the SHA1 hash of the malware's executable ? 280c9d36039f9432433893dee6126d72b9112ad2
6. Understanding the malware's development timeline can offer insights into its deployment. What is the compilation UTC timestamp of the malware ? 2019-12-01 08:36:04
7. Identifying domains involved with this malware helps in blocking future malicious communications and identifying current possible communications with that domain in our network. Can you provide the domain related to the malware ? dnsnb8.net