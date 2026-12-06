# Alur kerja heat-rejection-life-cycle-cost

**Skor 27,14%** · Starter Pi + DeepSeek V4.1 Flash 1017

[Trajectory JSON](trajectory.json) · [Final message](final_message.md) · [Metadata skor](score.json)

## Ringkasan run

- **727 panggilan tool** · 717 panggilan shell, 6 pembacaan file, 4 penulisan file.
- **File yang tersedia** · [submission.zip](files/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip).
- **Status shell** · 694 panggilan berakhir dengan exit code 0 dan 22 dengan exit code lain.

## Urutan tindakan

Nomor langkah membuka baris terkait di JSON. Nama tindakan diringkas dari panggilan tool yang tercatat.

| Langkah | Tindakan agent | Status yang tercatat |
| ---: | --- | --- |
| [2](trajectory.json#L16) | Pindah direktori → Lihat daftar file → Baca awal file → Baca teks | Exit `0` |
| [3](trajectory.json#L39) | Pindah direktori → Cari file → Baca awal file → Cek ukuran file | Exit `0` |
| [4](trajectory.json#L62) | Pindah direktori → Jalankan Python | Exit `0` |
| [5](trajectory.json#L85) | Pindah direktori → Jalankan Python | Exit `0` |
| [6](trajectory.json#L108) | Pindah direktori | Exit `0` |
| [7](trajectory.json#L131) | Pindah direktori | Exit `0` |
| [8](trajectory.json#L154) | Pindah direktori → Jalankan Python | Exit `0` |
| [9](trajectory.json#L177) | Pindah direktori → Jalankan Python | Exit `0` |
| [10](trajectory.json#L200) | Pindah direktori → Jalankan Python → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [11](trajectory.json#L223) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [12](trajectory.json#L246) | Pindah direktori → Cari dalam teks | Exit `0` |
| [13](trajectory.json#L269) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [14](trajectory.json#L292) | Pindah direktori → Cari dalam teks → Baca awal file → Hitung ukuran atau baris | Exit `0` |
| [15](trajectory.json#L315) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [16](trajectory.json#L338) | Pindah direktori → Hitung ukuran atau baris → Cari dalam teks → Baca awal file | Exit `0` |
| [17](trajectory.json#L361) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [18](trajectory.json#L384) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [19](trajectory.json#L407) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [20](trajectory.json#L430) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [21](trajectory.json#L453) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [22](trajectory.json#L476) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [23](trajectory.json#L499) | Pindah direktori → Cari dalam teks | Exit `0` |
| [24](trajectory.json#L522) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [25](trajectory.json#L545) | Pindah direktori → Baca awal file → Hitung ukuran atau baris → Jalankan Python | Exit `0` |
| [26](trajectory.json#L568) | Pindah direktori → Jalankan Python | Exit `1` |
| [27](trajectory.json#L591) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [28](trajectory.json#L614) | Pindah direktori → Jalankan Python | Exit `0` |
| [29](trajectory.json#L637) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [30](trajectory.json#L660) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [31](trajectory.json#L683) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [32](trajectory.json#L706) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [33](trajectory.json#L729) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [34](trajectory.json#L752) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [35](trajectory.json#L775) | Pindah direktori → Ekstrak teks PDF → Hitung ukuran atau baris → Cari dalam teks → Baca awal file | Exit `0` |
| [36](trajectory.json#L798) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [37](trajectory.json#L821) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [38](trajectory.json#L844) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [39](trajectory.json#L867) | Pindah direktori → Cari dalam teks → Ambil atau olah teks → Baca awal file | Exit `0` |
| [40](trajectory.json#L890) | Pindah direktori → Baca awal file → Hitung ukuran atau baris → Jalankan Python | Exit `0` |
| [41](trajectory.json#L913) | Pindah direktori → Lihat daftar file → Baca teks → Baca awal file | Exit `0` |
| [42](trajectory.json#L936) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [43](trajectory.json#L959) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [44](trajectory.json#L982) | Pindah direktori → Lihat daftar file | Exit `0` |
| [45](trajectory.json#L1005) | Pindah direktori → Jalankan Python | Exit `0` |
| [46](trajectory.json#L1028) | Pindah direktori → Jalankan Python | Exit `0` |
| [47](trajectory.json#L1051) | Pindah direktori → Jalankan Python | Exit `0` |
| [48](trajectory.json#L1074) | Pindah direktori → Jalankan Python | Exit `0` |
| [49](trajectory.json#L1097) | Pindah direktori → Jalankan Python | Exit `0` |
| [50](trajectory.json#L1120) | Pindah direktori → Ekstrak teks PDF → Hitung ukuran atau baris → Baca teks | Exit `0` |
| [51](trajectory.json#L1143) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [52](trajectory.json#L1166) | Pindah direktori → Jalankan Python | Exit `0` |
| [53](trajectory.json#L1189) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file | Exit `0` |
| [54](trajectory.json#L1212) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [55](trajectory.json#L1235) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [56](trajectory.json#L1258) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [57](trajectory.json#L1281) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [58](trajectory.json#L1304) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [59](trajectory.json#L1327) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [60](trajectory.json#L1350) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [61](trajectory.json#L1373) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [62](trajectory.json#L1396) | Pindah direktori → Olah teks | Exit `0` |
| [63](trajectory.json#L1419) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [64](trajectory.json#L1442) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [65](trajectory.json#L1465) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [66](trajectory.json#L1488) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [67](trajectory.json#L1511) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [68](trajectory.json#L1534) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [69](trajectory.json#L1557) | Pindah direktori → Jalankan Python | Exit `0` |
| [70](trajectory.json#L1580) | Pindah direktori → Jalankan Python | Exit `1` |
| [71](trajectory.json#L1603) | Pindah direktori → Jalankan Python | Exit `0` |
| [72](trajectory.json#L1626) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [73](trajectory.json#L1649) | Pindah direktori → Jalankan Python | Exit `0` |
| [74](trajectory.json#L1672) | Pindah direktori → Jalankan Python | Exit `0` |
| [75](trajectory.json#L1695) | Pindah direktori → Jalankan Python | Exit `1` |
| [76](trajectory.json#L1718) | Pindah direktori → Jalankan Python | Exit `0` |
| [77](trajectory.json#L1741) | Pindah direktori → Jalankan Python | Exit `0` |
| [78](trajectory.json#L1764) | Pindah direktori → Lihat daftar file → Baca teks | Exit `0` |
| [79](trajectory.json#L1787) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [80](trajectory.json#L1810) | Pindah direktori → Jalankan Python | Exit `0` |
| [81](trajectory.json#L1833) | Pindah direktori → Jalankan Python | Exit `0` |
| [82](trajectory.json#L1856) | Pindah direktori → Jalankan Python | Exit `0` |
| [83](trajectory.json#L1879) | Pindah direktori → Jalankan Python | Exit `0` |
| [84](trajectory.json#L1902) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [85](trajectory.json#L1925) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [86](trajectory.json#L1948) | Pindah direktori → Ekstrak teks PDF → Baca awal file → Jalankan Python | Exit `0` |
| [87](trajectory.json#L1971) | Pindah direktori → Jalankan Python | Exit `0` |
| [88](trajectory.json#L1994) | Pindah direktori → Jalankan Python | Exit `0` |
| [89](trajectory.json#L2017) | Pindah direktori → Jalankan Python | Exit `0` |
| [90](trajectory.json#L2040) | Pindah direktori → Jalankan Python | Exit `0` |
| [91](trajectory.json#L2063) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [92](trajectory.json#L2086) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [93](trajectory.json#L2109) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [94](trajectory.json#L2132) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [95](trajectory.json#L2155) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [96](trajectory.json#L2178) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [97](trajectory.json#L2201) | Pindah direktori → Hitung ukuran atau baris → Cari dalam teks → Baca awal file | Exit `0` |
| [98](trajectory.json#L2224) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [99](trajectory.json#L2247) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [100](trajectory.json#L2270) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [101](trajectory.json#L2293) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [102](trajectory.json#L2316) | Pindah direktori → Cari dalam teks | Exit `0` |
| [103](trajectory.json#L2339) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [104](trajectory.json#L2362) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [105](trajectory.json#L2385) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [106](trajectory.json#L2408) | Pindah direktori → Cari dalam teks | Exit `0` |
| [107](trajectory.json#L2431) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [108](trajectory.json#L2454) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [109](trajectory.json#L2477) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [110](trajectory.json#L2500) | Pindah direktori → Baca awal file → Jalankan Python | Exit `0` |
| [111](trajectory.json#L2523) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [112](trajectory.json#L2546) | Pindah direktori → Jalankan Python | Exit `0` |
| [113](trajectory.json#L2569) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [114](trajectory.json#L2592) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [115](trajectory.json#L2615) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [116](trajectory.json#L2638) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [117](trajectory.json#L2661) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [118](trajectory.json#L2684) | Pindah direktori → Jalankan Python | Exit `0` |
| [119](trajectory.json#L2707) | Pindah direktori → Jalankan Python | Exit `0` |
| [120](trajectory.json#L2730) | Pindah direktori → Jalankan Python | Exit `0` |
| [121](trajectory.json#L2753) | Pindah direktori → Jalankan Python | Exit `0` |
| [122](trajectory.json#L2776) | Pindah direktori → Jalankan Python | Exit `0` |
| [123](trajectory.json#L2799) | Pindah direktori → Ekstrak teks PDF → Hitung ukuran atau baris → Baca teks | Exit `0` |
| [124](trajectory.json#L2822) | Pindah direktori → Jalankan Python | Exit `0` |
| [125](trajectory.json#L2845) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [126](trajectory.json#L2868) | Pindah direktori → Jalankan Python | Exit `0` |
| [127](trajectory.json#L2891) | Pindah direktori → Jalankan Python | Exit `0` |
| [128](trajectory.json#L2914) | Pindah direktori → Jalankan Python | Exit `0` |
| [129](trajectory.json#L2937) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [130](trajectory.json#L2960) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [131](trajectory.json#L2983) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [132](trajectory.json#L3006) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [133](trajectory.json#L3029) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [134](trajectory.json#L3052) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [135](trajectory.json#L3075) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [136](trajectory.json#L3098) | Pindah direktori → Jalankan Python | Exit `0` |
| [137](trajectory.json#L3121) | Pindah direktori → Jalankan Python | Exit `0` |
| [138](trajectory.json#L3144) | Pindah direktori → Jalankan Python | Exit `1` |
| [139](trajectory.json#L3167) | Pindah direktori → Jalankan Python | Exit `0` |
| [140](trajectory.json#L3190) | Pindah direktori → Jalankan Python | Exit `0` |
| [141](trajectory.json#L3213) | Pindah direktori → Jalankan Python | Exit `0` |
| [142](trajectory.json#L3236) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [143](trajectory.json#L3259) | Pindah direktori → Jalankan Python | Exit `0` |
| [144](trajectory.json#L3282) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [145](trajectory.json#L3305) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [146](trajectory.json#L3328) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [147](trajectory.json#L3351) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [148](trajectory.json#L3374) | Pindah direktori → Baca awal file → Hitung ukuran atau baris | Exit `0` |
| [149](trajectory.json#L3397) | Pindah direktori → Jalankan Python | Exit `0` |
| [150](trajectory.json#L3420) | Pindah direktori → Jalankan Python | Exit `0` |
| [151](trajectory.json#L3443) | Pindah direktori → Jalankan Python | Exit `0` |
| [152](trajectory.json#L3466) | Pindah direktori → Lihat daftar file → Baca teks → Baca awal file | Exit `0` |
| [153](trajectory.json#L3489) | Pindah direktori → Jalankan Python | Exit `0` |
| [154](trajectory.json#L3512) | Pindah direktori → Jalankan Python | Exit `0` |
| [155](trajectory.json#L3535) | Pindah direktori → Jalankan Python | Exit `0` |
| [156](trajectory.json#L3558) | Pindah direktori → Jalankan Python | Exit `0` |
| [157](trajectory.json#L3581) | Pindah direktori → Lihat daftar file → Hitung ukuran atau baris → Baca teks | Exit `0` |
| [158](trajectory.json#L3604) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [159](trajectory.json#L3627) | Pindah direktori → Jalankan Python → Hitung ukuran atau baris | Exit `0` |
| [160](trajectory.json#L3650) | Baca file | Respons tercatat |
| [161](trajectory.json#L3672) | Pindah direktori → Jalankan Python → Hitung ukuran atau baris | Exit `0` |
| [162](trajectory.json#L3695) | Baca file | Respons tercatat |
| [163](trajectory.json#L3717) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [164](trajectory.json#L3740) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [165](trajectory.json#L3763) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [166](trajectory.json#L3786) | Pindah direktori → Jalankan Python | Exit `0` |
| [167](trajectory.json#L3809) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [168](trajectory.json#L3832) | Pindah direktori → Jalankan Python | Exit `0` |
| [169](trajectory.json#L3855) | Pindah direktori → Jalankan Python | Exit `0` |
| [170](trajectory.json#L3878) | Pindah direktori → Jalankan Python | Exit `0` |
| [171](trajectory.json#L3901) | Pindah direktori → Jalankan Python | Exit `0` |
| [172](trajectory.json#L3924) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [173](trajectory.json#L3947) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [174](trajectory.json#L3970) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [175](trajectory.json#L3993) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [176](trajectory.json#L4016) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [177](trajectory.json#L4039) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [178](trajectory.json#L4062) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [179](trajectory.json#L4085) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [180](trajectory.json#L4108) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [181](trajectory.json#L4131) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [182](trajectory.json#L4154) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [183](trajectory.json#L4177) | Pindah direktori → Lihat daftar file | Exit `0` |
| [184](trajectory.json#L4200) | Pindah direktori → Jalankan Python | Exit `0` |
| [185](trajectory.json#L4223) | Pindah direktori → Jalankan Python | Exit `0` |
| [186](trajectory.json#L4246) | Pindah direktori → Jalankan Python | Exit `0` |
| [187](trajectory.json#L4269) | Pindah direktori → Lihat daftar file → Jalankan Python | Exit `1` |
| [188](trajectory.json#L4292) | Pindah direktori → Jalankan Python | Exit `0` |
| [189](trajectory.json#L4315) | Pindah direktori → Jalankan Python | Exit `0` |
| [190](trajectory.json#L4338) | Pindah direktori → Lihat daftar file → Jalankan Python | Exit `0` |
| [191](trajectory.json#L4361) | Pindah direktori → Jalankan Python | Exit `0` |
| [192](trajectory.json#L4384) | Pindah direktori → Lihat daftar file | Exit `0` |
| [193](trajectory.json#L4407) | Baca file | Respons tercatat |
| [194](trajectory.json#L4429) | Pindah direktori → Baca teks | Exit `0` |
| [195](trajectory.json#L4452) | Pindah direktori → Baca teks | Exit `0` |
| [196](trajectory.json#L4475) | Pindah direktori → Jalankan Python | Exit `0` |
| [197](trajectory.json#L4498) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [198](trajectory.json#L4521) | Pindah direktori → Jalankan Python | Exit `0` |
| [199](trajectory.json#L4544) | Pindah direktori → Ekstrak teks PDF → Hitung ukuran atau baris → Cari dalam teks → Baca awal file | Exit `0` |
| [200](trajectory.json#L4567) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [201](trajectory.json#L4590) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [202](trajectory.json#L4613) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [203](trajectory.json#L4636) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [204](trajectory.json#L4659) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [205](trajectory.json#L4682) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [206](trajectory.json#L4705) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [207](trajectory.json#L4728) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [208](trajectory.json#L4751) | Pindah direktori → Lihat daftar file → Cari dalam teks | Exit `2` |
| [209](trajectory.json#L4774) | Pindah direktori → Lihat daftar file | Exit `0` |
| [210](trajectory.json#L4797) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [211](trajectory.json#L4820) | Pindah direktori → Baca teks | Exit `0` |
| [212](trajectory.json#L4843) | Pindah direktori → Jalankan Python | Exit `0` |
| [213](trajectory.json#L4866) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [214](trajectory.json#L4889) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [215](trajectory.json#L4912) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [216](trajectory.json#L4935) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [217](trajectory.json#L4958) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [218](trajectory.json#L4981) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [219](trajectory.json#L5004) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [220](trajectory.json#L5027) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [221](trajectory.json#L5050) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [222](trajectory.json#L5073) | Pindah direktori → Cari dalam teks → Baca akhir file → Olah teks | Exit `0` |
| [223](trajectory.json#L5096) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [224](trajectory.json#L5119) | Pindah direktori → Baca awal file | Exit `0` |
| [225](trajectory.json#L5142) | Pindah direktori → Jalankan Python | Exit `0` |
| [226](trajectory.json#L5165) | Pindah direktori → Jalankan Python | Exit `0` |
| [227](trajectory.json#L5188) | Pindah direktori → Jalankan Python | Exit `0` |
| [228](trajectory.json#L5211) | Pindah direktori → Jalankan Python | Exit `0` |
| [229](trajectory.json#L5234) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [230](trajectory.json#L5257) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [231](trajectory.json#L5280) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [232](trajectory.json#L5303) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [233](trajectory.json#L5326) | Pindah direktori → Jalankan Python | Exit `0` |
| [234](trajectory.json#L5349) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [235](trajectory.json#L5372) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [236](trajectory.json#L5395) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [237](trajectory.json#L5418) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [238](trajectory.json#L5441) | Pindah direktori → Jalankan Python | Exit `0` |
| [239](trajectory.json#L5464) | Pindah direktori → Jalankan Python | Exit `0` |
| [240](trajectory.json#L5487) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [241](trajectory.json#L5510) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [242](trajectory.json#L5533) | Pindah direktori → Baca teks | Exit `1` |
| [243](trajectory.json#L5556) | Pindah direktori → Baca teks | Exit `1` |
| [244](trajectory.json#L5579) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [245](trajectory.json#L5602) | Pindah direktori → Baca teks | Exit `0` |
| [246](trajectory.json#L5625) | Pindah direktori → Baca teks | Exit `0` |
| [247](trajectory.json#L5648) | Pindah direktori → Ekstrak teks PDF → Lihat daftar file → Baca teks | Exit `1` |
| [248](trajectory.json#L5671) | Pindah direktori → Cari file → Urutkan data | Exit `0` |
| [249](trajectory.json#L5694) | Pindah direktori → Jalankan Python | Exit `0` |
| [250](trajectory.json#L5717) | Pindah direktori → Baca teks → Baca awal file | Exit `0` |
| [251](trajectory.json#L5740) | Pindah direktori → Jalankan Python | Exit `0` |
| [252](trajectory.json#L5763) | Pindah direktori → Jalankan Python | Exit `0` |
| [253](trajectory.json#L5786) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [254](trajectory.json#L5809) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [255](trajectory.json#L5832) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [256](trajectory.json#L5855) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [257](trajectory.json#L5878) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [258](trajectory.json#L5901) | Pindah direktori → Jalankan Python | Exit `0` |
| [259](trajectory.json#L5924) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [260](trajectory.json#L5947) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [261](trajectory.json#L5970) | Pindah direktori → Jalankan Python | Exit `0` |
| [262](trajectory.json#L5993) | Pindah direktori → Jalankan Python | Exit `0` |
| [263](trajectory.json#L6016) | Pindah direktori → Jalankan Python | Exit `0` |
| [264](trajectory.json#L6039) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [265](trajectory.json#L6062) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [266](trajectory.json#L6085) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [267](trajectory.json#L6108) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [268](trajectory.json#L6131) | Pindah direktori → Jalankan Python | Exit `0` |
| [269](trajectory.json#L6154) | Pindah direktori → Jalankan Python | Exit `0` |
| [270](trajectory.json#L6177) | Pindah direktori → Jalankan Python | Exit `0` |
| [271](trajectory.json#L6200) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [272](trajectory.json#L6223) | Pindah direktori → Baca awal file → Hitung ukuran atau baris | Exit `0` |
| [273](trajectory.json#L6246) | Pindah direktori → Jalankan Python | Exit `0` |
| [274](trajectory.json#L6269) | Pindah direktori → Jalankan Python | Exit `0` |
| [275](trajectory.json#L6292) | Pindah direktori → Jalankan Python | Exit `0` |
| [276](trajectory.json#L6315) | Pindah direktori → Baca teks | Exit `0` |
| [277](trajectory.json#L6338) | Pindah direktori → Baca teks | Exit `0` |
| [278](trajectory.json#L6361) | Pindah direktori → Baca teks | Exit `0` |
| [279](trajectory.json#L6384) | Pindah direktori → Jalankan Python | Exit `0` |
| [280](trajectory.json#L6407) | Pindah direktori → Jalankan Python | Exit `0` |
| [281](trajectory.json#L6430) | Pindah direktori → Jalankan Python | Exit `0` |
| [282](trajectory.json#L6453) | Pindah direktori → Jalankan Python | Exit `0` |
| [283](trajectory.json#L6476) | Pindah direktori → Jalankan Python | Exit `0` |
| [284](trajectory.json#L6499) | Tulis file | Respons tercatat |
| [285](trajectory.json#L6523) | Pindah direktori → Hitung ukuran atau baris → Cari dalam teks | Exit `0` |
| [286](trajectory.json#L6546) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [287](trajectory.json#L6569) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [288](trajectory.json#L6592) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [289](trajectory.json#L6615) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [290](trajectory.json#L6638) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file | Exit `0` |
| [291](trajectory.json#L6661) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [292](trajectory.json#L6684) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [293](trajectory.json#L6707) | Pindah direktori → Baca teks | Exit `0` |
| [294](trajectory.json#L6730) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [295](trajectory.json#L6753) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [296](trajectory.json#L6776) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [297](trajectory.json#L6799) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [298](trajectory.json#L6822) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [299](trajectory.json#L6845) | Pindah direktori → Jalankan Python | Exit `0` |
| [300](trajectory.json#L6868) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [301](trajectory.json#L6891) | Tulis file | Respons tercatat |
| [302](trajectory.json#L6915) | Pindah direktori → Jalankan Python | Exit `0` |
| [303](trajectory.json#L6938) | Pindah direktori → Jalankan Python | Exit `0` |
| [304](trajectory.json#L6961) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [305](trajectory.json#L6984) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [306](trajectory.json#L7007) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [307](trajectory.json#L7030) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [308](trajectory.json#L7053) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [309](trajectory.json#L7076) | Pindah direktori → Ekstrak teks PDF → Jalankan Python | Exit `0` |
| [310](trajectory.json#L7099) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [311](trajectory.json#L7122) | Pindah direktori → Baca teks | Exit `0` |
| [312](trajectory.json#L7145) | Pindah direktori → Jalankan Python | Exit `0` |
| [313](trajectory.json#L7168) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file → Ambil atau olah teks | Exit `0` |
| [314](trajectory.json#L7191) | Pindah direktori → Lihat daftar file → Baca teks | Exit `0` |
| [315](trajectory.json#L7214) | Pindah direktori → Jalankan Python | Exit `0` |
| [316](trajectory.json#L7237) | Pindah direktori → Jalankan Python | Exit `0` |
| [317](trajectory.json#L7260) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [318](trajectory.json#L7283) | Pindah direktori → Jalankan Python | Exit `0` |
| [319](trajectory.json#L7306) | Pindah direktori → Jalankan Python | Exit `0` |
| [320](trajectory.json#L7329) | Pindah direktori → Jalankan Python | Exit `0` |
| [321](trajectory.json#L7352) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [322](trajectory.json#L7375) | Pindah direktori → Baca teks → Cari dalam teks → Baca awal file | Exit `0` |
| [323](trajectory.json#L7398) | Pindah direktori → Jalankan Python | Exit `0` |
| [324](trajectory.json#L7421) | Pindah direktori → Cari dalam teks | Exit `0` |
| [325](trajectory.json#L7444) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [326](trajectory.json#L7467) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [327](trajectory.json#L7490) | Pindah direktori → Jalankan Python | Exit `0` |
| [328](trajectory.json#L7513) | Pindah direktori → Baca teks | Exit `0` |
| [329](trajectory.json#L7536) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [330](trajectory.json#L7559) | Pindah direktori → Jalankan Python | Exit `0` |
| [331](trajectory.json#L7582) | Pindah direktori → Jalankan Python | Exit `0` |
| [332](trajectory.json#L7605) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [333](trajectory.json#L7628) | Pindah direktori → Jalankan Python | Exit `0` |
| [334](trajectory.json#L7651) | Pindah direktori → Jalankan Python | Exit `0` |
| [335](trajectory.json#L7674) | Pindah direktori → Jalankan Python | Exit `0` |
| [336](trajectory.json#L7697) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [337](trajectory.json#L7720) | Pindah direktori → Jalankan Python | Exit `1` |
| [338](trajectory.json#L7743) | Pindah direktori → Jalankan Python | Exit `0` |
| [339](trajectory.json#L7766) | Pindah direktori → Jalankan Python | Exit `0` |
| [340](trajectory.json#L7789) | Pindah direktori → Jalankan Python | Exit `0` |
| [341](trajectory.json#L7812) | Pindah direktori → Jalankan Python | Exit `0` |
| [342](trajectory.json#L7835) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [343](trajectory.json#L7858) | Pindah direktori → Jalankan Python | Exit `0` |
| [344](trajectory.json#L7881) | Pindah direktori → Jalankan Python | Exit `0` |
| [345](trajectory.json#L7904) | Pindah direktori → Jalankan Python | Exit `0` |
| [346](trajectory.json#L7927) | Pindah direktori → Jalankan Python | Exit `0` |
| [347](trajectory.json#L7950) | Pindah direktori → Jalankan Python | Exit `0` |
| [348](trajectory.json#L7973) | Pindah direktori → Jalankan Python | Exit `0` |
| [349](trajectory.json#L7996) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [350](trajectory.json#L8019) | Pindah direktori → Jalankan Python | Exit `0` |
| [351](trajectory.json#L8042) | Pindah direktori → Jalankan Python | Exit `0` |
| [352](trajectory.json#L8065) | Pindah direktori → Jalankan Python | Exit `0` |
| [353](trajectory.json#L8088) | Pindah direktori → Jalankan Python | Exit `0` |
| [354](trajectory.json#L8111) | Pindah direktori → Jalankan Python | Exit `0` |
| [355](trajectory.json#L8134) | Pindah direktori → Jalankan Python | Exit `0` |
| [356](trajectory.json#L8157) | Pindah direktori → Jalankan Python | Exit `0` |
| [357](trajectory.json#L8180) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [358](trajectory.json#L8203) | Pindah direktori → Baca teks | Exit `0` |
| [359](trajectory.json#L8226) | Pindah direktori → Jalankan Python | Exit `0` |
| [360](trajectory.json#L8249) | Pindah direktori → Jalankan Python | Exit `0` |
| [361](trajectory.json#L8272) | Pindah direktori → Jalankan Python | Exit `0` |
| [362](trajectory.json#L8295) | Pindah direktori → Jalankan Python | Exit `0` |
| [363](trajectory.json#L8318) | Pindah direktori → Cari dalam teks | Exit `0` |
| [364](trajectory.json#L8341) | Pindah direktori → Jalankan Python | Exit `0` |
| [365](trajectory.json#L8364) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [366](trajectory.json#L8387) | Pindah direktori → Jalankan Python | Exit `0` |
| [367](trajectory.json#L8410) | Pindah direktori → Jalankan Python | Exit `0` |
| [368](trajectory.json#L8433) | Pindah direktori → Cari dalam teks | Exit `0` |
| [369](trajectory.json#L8456) | Pindah direktori → Jalankan Python | Exit `0` |
| [370](trajectory.json#L8479) | Pindah direktori → Jalankan Python | Exit `0` |
| [371](trajectory.json#L8502) | Pindah direktori → Jalankan Python | Exit `0` |
| [372](trajectory.json#L8525) | Pindah direktori → Jalankan Python | Exit `0` |
| [373](trajectory.json#L8548) | Pindah direktori → Jalankan Python | Exit `0` |
| [374](trajectory.json#L8571) | Pindah direktori → Jalankan Python | Exit `0` |
| [375](trajectory.json#L8594) | Pindah direktori → Jalankan Python | Exit `0` |
| [376](trajectory.json#L8617) | Pindah direktori → Jalankan Python | Exit `0` |
| [377](trajectory.json#L8640) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [378](trajectory.json#L8663) | Pindah direktori → Jalankan Python | Exit `0` |
| [379](trajectory.json#L8686) | Pindah direktori → Jalankan Python | Exit `0` |
| [380](trajectory.json#L8709) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [381](trajectory.json#L8732) | Pindah direktori → Jalankan Python | Exit `0` |
| [382](trajectory.json#L8755) | Pindah direktori → Jalankan Python | Exit `0` |
| [383](trajectory.json#L8778) | Pindah direktori → Jalankan Python | Exit `0` |
| [384](trajectory.json#L8801) | Pindah direktori → Jalankan Python | Exit `0` |
| [385](trajectory.json#L8824) | Pindah direktori → Jalankan Python | Exit `0` |
| [386](trajectory.json#L8847) | Pindah direktori → Jalankan Python | Exit `0` |
| [387](trajectory.json#L8870) | Pindah direktori → Jalankan Python | Exit `0` |
| [388](trajectory.json#L8893) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [389](trajectory.json#L8916) | Pindah direktori → Jalankan Python | Exit `0` |
| [390](trajectory.json#L8939) | Pindah direktori → Jalankan Python | Exit `0` |
| [391](trajectory.json#L8962) | Baca file | Respons tercatat |
| [392](trajectory.json#L8984) | Pindah direktori → Salin file → Jalankan Python | Exit `0` |
| [393](trajectory.json#L9007) | Pindah direktori → Jalankan Python | Exit `0` |
| [394](trajectory.json#L9030) | Pindah direktori → Jalankan Python | Exit `0` |
| [395](trajectory.json#L9053) | Pindah direktori → Jalankan Python | Exit `0` |
| [396](trajectory.json#L9076) | Pindah direktori → Jalankan Python | Exit `0` |
| [397](trajectory.json#L9099) | Pindah direktori → Jalankan Python | Exit `0` |
| [398](trajectory.json#L9122) | Pindah direktori → Jalankan Python | Exit `0` |
| [399](trajectory.json#L9145) | Pindah direktori → Jalankan Python | Exit `0` |
| [400](trajectory.json#L9168) | Pindah direktori → Jalankan Python | Exit `0` |
| [401](trajectory.json#L9191) | Pindah direktori → Jalankan Python | Exit `0` |
| [402](trajectory.json#L9214) | Pindah direktori → Jalankan Python | Exit `0` |
| [403](trajectory.json#L9237) | Pindah direktori → Jalankan Python | Exit `0` |
| [404](trajectory.json#L9260) | Pindah direktori → Jalankan Python | Exit `0` |
| [405](trajectory.json#L9283) | Pindah direktori → Jalankan Python | Exit `0` |
| [406](trajectory.json#L9306) | Pindah direktori → Ambil atau olah teks → Baca teks | Exit `0` |
| [407](trajectory.json#L9329) | Pindah direktori → Jalankan Python | Exit `0` |
| [408](trajectory.json#L9352) | Pindah direktori → Jalankan Python | Exit `0` |
| [409](trajectory.json#L9375) | Pindah direktori → Jalankan Python | Exit `0` |
| [410](trajectory.json#L9398) | Pindah direktori → Jalankan Python | Exit `0` |
| [411](trajectory.json#L9421) | Pindah direktori → Jalankan Python | Exit `0` |
| [412](trajectory.json#L9444) | Pindah direktori → Cari dalam teks | Exit `0` |
| [413](trajectory.json#L9467) | Pindah direktori → Jalankan Python | Exit `0` |
| [414](trajectory.json#L9490) | Pindah direktori → Jalankan Python | Exit `0` |
| [415](trajectory.json#L9513) | Pindah direktori → Jalankan Python | Exit `0` |
| [416](trajectory.json#L9536) | Pindah direktori → Jalankan Python | Exit `0` |
| [417](trajectory.json#L9559) | Pindah direktori → Jalankan Python | Exit `0` |
| [418](trajectory.json#L9582) | Pindah direktori → Jalankan Python | Exit `0` |
| [419](trajectory.json#L9605) | Pindah direktori → Jalankan Python | Exit `0` |
| [420](trajectory.json#L9628) | Pindah direktori → Jalankan Python | Exit `0` |
| [421](trajectory.json#L9651) | Pindah direktori → Jalankan Python | Exit `0` |
| [422](trajectory.json#L9674) | Pindah direktori → Jalankan Python | Exit `0` |
| [423](trajectory.json#L9697) | Pindah direktori → Jalankan Python | Exit `0` |
| [424](trajectory.json#L9720) | Pindah direktori → Jalankan Python | Exit `0` |
| [425](trajectory.json#L9743) | Pindah direktori → Jalankan Python | Exit `0` |
| [426](trajectory.json#L9766) | Pindah direktori → Jalankan Python | Exit `0` |
| [427](trajectory.json#L9789) | Pindah direktori → Jalankan Python | Exit `0` |
| [428](trajectory.json#L9812) | Pindah direktori → Jalankan Python | Exit `0` |
| [429](trajectory.json#L9835) | Pindah direktori → Jalankan Python | Exit `0` |
| [430](trajectory.json#L9858) | Pindah direktori → Jalankan Python | Exit `0` |
| [431](trajectory.json#L9881) | Pindah direktori → Jalankan Python | Exit `0` |
| [432](trajectory.json#L9904) | Pindah direktori → Jalankan Python | Exit `0` |
| [433](trajectory.json#L9927) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [434](trajectory.json#L9950) | Pindah direktori → Jalankan Python | Exit `0` |
| [435](trajectory.json#L9973) | Pindah direktori → Jalankan Python | Exit `0` |
| [436](trajectory.json#L9996) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [437](trajectory.json#L10019) | Pindah direktori → Lihat daftar file → Baca awal file → Cari dalam teks | Exit `0` |
| [438](trajectory.json#L10042) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [439](trajectory.json#L10065) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [440](trajectory.json#L10088) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [441](trajectory.json#L10111) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [442](trajectory.json#L10134) | Pindah direktori → Jalankan Python | Exit `0` |
| [443](trajectory.json#L10157) | Pindah direktori → Jalankan Python | Exit `0` |
| [444](trajectory.json#L10180) | Pindah direktori → Jalankan Python | Exit `0` |
| [445](trajectory.json#L10203) | Pindah direktori → Jalankan Python | Exit `0` |
| [446](trajectory.json#L10226) | Pindah direktori → Jalankan Python | Exit `0` |
| [447](trajectory.json#L10249) | Pindah direktori → Jalankan Python | Exit `0` |
| [448](trajectory.json#L10272) | Pindah direktori → Jalankan Python | Exit `0` |
| [449](trajectory.json#L10295) | Pindah direktori → Jalankan Python | Exit `0` |
| [450](trajectory.json#L10318) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [451](trajectory.json#L10341) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [452](trajectory.json#L10364) | Pindah direktori → Jalankan Python | Exit `0` |
| [453](trajectory.json#L10387) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Jalankan Python | Exit `0` |
| [454](trajectory.json#L10410) | Pindah direktori → Jalankan Python | Exit `0` |
| [455](trajectory.json#L10433) | Pindah direktori → Jalankan Python | Exit `0` |
| [456](trajectory.json#L10456) | Pindah direktori → Jalankan Python | Exit `0` |
| [457](trajectory.json#L10479) | Pindah direktori → Jalankan Python | Exit `0` |
| [458](trajectory.json#L10502) | Pindah direktori → Jalankan Python | Exit `0` |
| [459](trajectory.json#L10525) | Pindah direktori → Jalankan Python | Exit `0` |
| [460](trajectory.json#L10548) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [461](trajectory.json#L10571) | Pindah direktori → Jalankan Python | Exit `0` |
| [462](trajectory.json#L10594) | Pindah direktori → Jalankan Python | Exit `0` |
| [463](trajectory.json#L10617) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [464](trajectory.json#L10640) | Pindah direktori → Jalankan Python | Exit `0` |
| [465](trajectory.json#L10663) | Pindah direktori → Jalankan Python | Exit `0` |
| [466](trajectory.json#L10686) | Pindah direktori → Jalankan Python | Exit `0` |
| [467](trajectory.json#L10709) | Pindah direktori → Jalankan Python | Exit `0` |
| [468](trajectory.json#L10732) | Pindah direktori → Jalankan Python | Exit `0` |
| [469](trajectory.json#L10755) | Pindah direktori → Jalankan Python | Exit `0` |
| [470](trajectory.json#L10778) | Pindah direktori → Jalankan Python | Exit `0` |
| [471](trajectory.json#L10801) | Pindah direktori → Cari dalam teks → Jalankan Python | Exit `0` |
| [472](trajectory.json#L10824) | Pindah direktori → Jalankan Python | Exit `0` |
| [473](trajectory.json#L10847) | Pindah direktori → Jalankan Python | Exit `0` |
| [474](trajectory.json#L10870) | Pindah direktori → Jalankan Python | Exit `0` |
| [475](trajectory.json#L10893) | Pindah direktori → Jalankan Python | Exit `0` |
| [476](trajectory.json#L10916) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [477](trajectory.json#L10939) | Pindah direktori → Jalankan Python | Exit `0` |
| [478](trajectory.json#L10962) | Pindah direktori → Jalankan Python | Exit `0` |
| [479](trajectory.json#L10985) | Pindah direktori → Jalankan Python | Exit `0` |
| [480](trajectory.json#L11008) | Pindah direktori → Jalankan Python | Exit `0` |
| [481](trajectory.json#L11031) | Pindah direktori → Jalankan Python | Exit `0` |
| [482](trajectory.json#L11054) | Pindah direktori → Jalankan Python | Exit `0` |
| [483](trajectory.json#L11077) | Pindah direktori → Jalankan Python | Exit `0` |
| [484](trajectory.json#L11100) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [485](trajectory.json#L11123) | Pindah direktori → Jalankan Python | Exit `0` |
| [486](trajectory.json#L11146) | Pindah direktori → Jalankan Python | Exit `0` |
| [487](trajectory.json#L11169) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [488](trajectory.json#L11192) | Pindah direktori → Jalankan Python | Exit `0` |
| [489](trajectory.json#L11215) | Pindah direktori → Jalankan Python | Exit `0` |
| [490](trajectory.json#L11238) | Pindah direktori → Jalankan Python | Exit `0` |
| [491](trajectory.json#L11261) | Pindah direktori → Jalankan Python | Exit `0` |
| [492](trajectory.json#L11284) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [493](trajectory.json#L11307) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [494](trajectory.json#L11330) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [495](trajectory.json#L11353) | Pindah direktori → Ambil atau olah teks → Ekstrak teks PDF → Baca teks | Exit `0` |
| [496](trajectory.json#L11376) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [497](trajectory.json#L11399) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [498](trajectory.json#L11422) | Pindah direktori → Jalankan Python | Exit `0` |
| [499](trajectory.json#L11445) | Pindah direktori → Jalankan Python | Exit `0` |
| [500](trajectory.json#L11468) | Pindah direktori → Jalankan Python | Exit `0` |
| [501](trajectory.json#L11491) | Pindah direktori → Jalankan Python | Exit `0` |
| [502](trajectory.json#L11514) | Pindah direktori → Jalankan Python | Exit `1` |
| [503](trajectory.json#L11537) | Pindah direktori → Jalankan Python | Exit `0` |
| [504](trajectory.json#L11560) | Pindah direktori → Jalankan Python | Exit `0` |
| [505](trajectory.json#L11583) | Pindah direktori → Jalankan Python | Exit `0` |
| [506](trajectory.json#L11606) | Pindah direktori → Jalankan Python | Exit `0` |
| [507](trajectory.json#L11629) | Pindah direktori → Jalankan Python | Exit `0` |
| [508](trajectory.json#L11652) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [509](trajectory.json#L11675) | Pindah direktori → Jalankan Python | Exit `0` |
| [510](trajectory.json#L11698) | Pindah direktori → Jalankan Python | Exit `0` |
| [511](trajectory.json#L11721) | Pindah direktori → Jalankan Python | Exit `0` |
| [512](trajectory.json#L11744) | Pindah direktori → Jalankan Python | Exit `0` |
| [513](trajectory.json#L11767) | Pindah direktori → Jalankan Python | Exit `0` |
| [514](trajectory.json#L11790) | Pindah direktori → Jalankan Python | Exit `0` |
| [515](trajectory.json#L11813) | Pindah direktori → Jalankan Python | Exit `0` |
| [516](trajectory.json#L11836) | Pindah direktori → Jalankan Python | Exit `0` |
| [517](trajectory.json#L11859) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [518](trajectory.json#L11882) | Pindah direktori → Jalankan Python | Exit `0` |
| [519](trajectory.json#L11905) | Pindah direktori → Jalankan Python | Exit `0` |
| [520](trajectory.json#L11928) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [521](trajectory.json#L11951) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [522](trajectory.json#L11974) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [523](trajectory.json#L11997) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [524](trajectory.json#L12020) | Pindah direktori → Jalankan Python | Exit `1` |
| [525](trajectory.json#L12043) | Pindah direktori → Cari dalam teks | Exit `0` |
| [526](trajectory.json#L12066) | Pindah direktori → Jalankan Python | Exit `0` |
| [527](trajectory.json#L12089) | Pindah direktori → Jalankan Python | Exit `0` |
| [528](trajectory.json#L12112) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [529](trajectory.json#L12135) | Pindah direktori → Jalankan Python | Exit `1` |
| [530](trajectory.json#L12158) | Pindah direktori → Jalankan Python | Exit `0` |
| [531](trajectory.json#L12181) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `1` |
| [532](trajectory.json#L12204) | Pindah direktori → Lihat daftar file → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [533](trajectory.json#L12227) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [534](trajectory.json#L12250) | Pindah direktori → Jalankan Python | Exit `0` |
| [535](trajectory.json#L12273) | Pindah direktori → Cari dalam teks | Exit `0` |
| [536](trajectory.json#L12296) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [537](trajectory.json#L12319) | Pindah direktori → Jalankan Python | Exit `0` |
| [538](trajectory.json#L12342) | Pindah direktori → Jalankan Python | Exit `0` |
| [539](trajectory.json#L12365) | Pindah direktori → Jalankan Python | Exit `0` |
| [540](trajectory.json#L12388) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [541](trajectory.json#L12411) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [542](trajectory.json#L12434) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [543](trajectory.json#L12457) | Pindah direktori → Lihat daftar file → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `1` |
| [544](trajectory.json#L12480) | Pindah direktori → Jalankan Python | Exit `0` |
| [545](trajectory.json#L12503) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [546](trajectory.json#L12526) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [547](trajectory.json#L12549) | Pindah direktori → Jalankan Python | Exit `0` |
| [548](trajectory.json#L12572) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [549](trajectory.json#L12595) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [550](trajectory.json#L12618) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [551](trajectory.json#L12641) | Pindah direktori → Jalankan Python | Exit `0` |
| [552](trajectory.json#L12664) | Pindah direktori → Ekstrak teks PDF → Cari file → Baca teks | Exit `1` |
| [553](trajectory.json#L12687) | Pindah direktori → Jalankan Python | Exit `0` |
| [554](trajectory.json#L12710) | Pindah direktori → Lihat daftar file → Jalankan Python | Exit `0` |
| [555](trajectory.json#L12733) | Pindah direktori → Jalankan Python | Exit `0` |
| [556](trajectory.json#L12756) | Pindah direktori → Jalankan Python | Exit `0` |
| [557](trajectory.json#L12779) | Pindah direktori → Jalankan Python | Exit `0` |
| [558](trajectory.json#L12802) | Pindah direktori → Jalankan Python | Exit `0` |
| [559](trajectory.json#L12825) | Pindah direktori → Jalankan Python | Exit `0` |
| [560](trajectory.json#L12848) | Tulis file | Respons tercatat |
| [561](trajectory.json#L12872) | Pindah direktori → Jalankan Python | Exit `1` |
| [562](trajectory.json#L12895) | Pindah direktori → Jalankan Python | Exit `0` |
| [563](trajectory.json#L12918) | Pindah direktori → Jalankan Python | Exit `0` |
| [564](trajectory.json#L12941) | Pindah direktori → Baca teks | Exit `0` |
| [565](trajectory.json#L12964) | Pindah direktori → Jalankan Python | Exit `0` |
| [566](trajectory.json#L12987) | Pindah direktori → Jalankan Python | Exit `0` |
| [567](trajectory.json#L13010) | Pindah direktori → Jalankan Python | Exit `0` |
| [568](trajectory.json#L13033) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [569](trajectory.json#L13056) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [570](trajectory.json#L13079) | Pindah direktori → Cari dalam teks | Exit `0` |
| [571](trajectory.json#L13102) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [572](trajectory.json#L13125) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [573](trajectory.json#L13148) | Pindah direktori → Jalankan Python | Exit `0` |
| [574](trajectory.json#L13171) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [575](trajectory.json#L13194) | Pindah direktori → Jalankan Python | Exit `0` |
| [576](trajectory.json#L13217) | Pindah direktori → Jalankan Python | Exit `0` |
| [577](trajectory.json#L13240) | Pindah direktori → Jalankan Python | Exit `0` |
| [578](trajectory.json#L13263) | Pindah direktori → Jalankan Python | Exit `0` |
| [579](trajectory.json#L13286) | Pindah direktori → Jalankan Python | Exit `0` |
| [580](trajectory.json#L13309) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [581](trajectory.json#L13332) | Pindah direktori → Jalankan Python | Exit `0` |
| [582](trajectory.json#L13355) | Pindah direktori → Jalankan Python | Exit `0` |
| [583](trajectory.json#L13378) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [584](trajectory.json#L13401) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [585](trajectory.json#L13424) | Pindah direktori → Jalankan Python | Exit `0` |
| [586](trajectory.json#L13447) | Pindah direktori → Cari dalam teks → Jalankan Python | Exit `0` |
| [587](trajectory.json#L13470) | Pindah direktori → Jalankan Python | Exit `0` |
| [588](trajectory.json#L13493) | Pindah direktori → Jalankan Python | Exit `0` |
| [589](trajectory.json#L13516) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [590](trajectory.json#L13539) | Pindah direktori → Cari dalam teks → Jalankan Python | Exit `0` |
| [591](trajectory.json#L13562) | Pindah direktori → Cari dalam teks → Jalankan Python | Exit `0` |
| [592](trajectory.json#L13585) | Pindah direktori → Jalankan Python | Exit `0` |
| [593](trajectory.json#L13608) | Pindah direktori → Jalankan Python | Exit `0` |
| [594](trajectory.json#L13631) | Pindah direktori → Jalankan Python | Exit `0` |
| [595](trajectory.json#L13654) | Pindah direktori → Baca teks | Exit `0` |
| [596](trajectory.json#L13677) | Pindah direktori → Jalankan Python | Exit `0` |
| [597](trajectory.json#L13700) | Pindah direktori → Jalankan Python | Exit `0` |
| [598](trajectory.json#L13723) | Pindah direktori → Jalankan Python | Exit `0` |
| [599](trajectory.json#L13746) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [600](trajectory.json#L13769) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [601](trajectory.json#L13792) | Pindah direktori → Jalankan Python | Exit `0` |
| [602](trajectory.json#L13815) | Pindah direktori → Jalankan Python | Exit `0` |
| [603](trajectory.json#L13838) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [604](trajectory.json#L13861) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [605](trajectory.json#L13884) | Pindah direktori → Jalankan Python | Exit `0` |
| [606](trajectory.json#L13907) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [607](trajectory.json#L13930) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `1` |
| [608](trajectory.json#L13953) | Pindah direktori → Jalankan Python | Exit `0` |
| [609](trajectory.json#L13976) | Pindah direktori → Cari dalam teks → Baca akhir file | Exit `0` |
| [610](trajectory.json#L13999) | Pindah direktori → Jalankan Python | Exit `0` |
| [611](trajectory.json#L14022) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [612](trajectory.json#L14045) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [613](trajectory.json#L14068) | Pindah direktori → Jalankan Python | Exit `1` |
| [614](trajectory.json#L14091) | Pindah direktori → Jalankan Python | Exit `0` |
| [615](trajectory.json#L14114) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [616](trajectory.json#L14137) | Pindah direktori → Cari dalam teks | Exit `0` |
| [617](trajectory.json#L14160) | Pindah direktori → Jalankan Python | Exit `0` |
| [618](trajectory.json#L14183) | Pindah direktori → Jalankan Python | Exit `0` |
| [619](trajectory.json#L14206) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file | Exit `0` |
| [620](trajectory.json#L14229) | Pindah direktori → Ekstrak teks PDF → Cari dalam teks → Baca awal file | Exit `0` |
| [621](trajectory.json#L14252) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [622](trajectory.json#L14275) | Pindah direktori → Jalankan Python | Exit `0` |
| [623](trajectory.json#L14298) | Pindah direktori → Jalankan Python | Exit `0` |
| [624](trajectory.json#L14321) | Pindah direktori → Jalankan Python | Exit `0` |
| [625](trajectory.json#L14344) | Pindah direktori → Lihat daftar file → Ekstrak teks PDF → Baca awal file → Cari dalam teks | Exit `0` |
| [626](trajectory.json#L14367) | Pindah direktori → Jalankan Python | Exit `0` |
| [627](trajectory.json#L14390) | Pindah direktori → Jalankan Python | Exit `0` |
| [628](trajectory.json#L14413) | Pindah direktori → Jalankan Python | Exit `0` |
| [629](trajectory.json#L14436) | Pindah direktori → Jalankan Python | Exit `0` |
| [630](trajectory.json#L14459) | Pindah direktori → Jalankan Python | Exit `0` |
| [631](trajectory.json#L14482) | Pindah direktori → Jalankan Python | Exit `0` |
| [632](trajectory.json#L14505) | Pindah direktori → Jalankan Python | Exit `0` |
| [633](trajectory.json#L14528) | Pindah direktori → Jalankan Python | Exit `0` |
| [634](trajectory.json#L14551) | Pindah direktori → Jalankan Python | Exit `0` |
| [635](trajectory.json#L14574) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [636](trajectory.json#L14597) | Pindah direktori → Jalankan Python | Exit `0` |
| [637](trajectory.json#L14620) | Pindah direktori → Jalankan Python | Exit `0` |
| [638](trajectory.json#L14643) | Pindah direktori → Jalankan Python | Exit `0` |
| [639](trajectory.json#L14666) | Pindah direktori → Jalankan Python | Exit `0` |
| [640](trajectory.json#L14689) | Pindah direktori → Jalankan Python | Exit `0` |
| [641](trajectory.json#L14712) | Pindah direktori → Jalankan Python | Exit `0` |
| [642](trajectory.json#L14735) | Pindah direktori → Jalankan Python | Exit `0` |
| [643](trajectory.json#L14758) | Pindah direktori → Jalankan Python | Exit `0` |
| [644](trajectory.json#L14781) | Pindah direktori → Cari dalam teks → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [645](trajectory.json#L14804) | Pindah direktori → Lihat daftar file | Exit `0` |
| [646](trajectory.json#L14827) | Pindah direktori → Jalankan Python | Exit `0` |
| [647](trajectory.json#L14850) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [648](trajectory.json#L14873) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [649](trajectory.json#L14896) | Pindah direktori → Jalankan Python | Exit `0` |
| [650](trajectory.json#L14919) | Pindah direktori → Jalankan Python | Exit `0` |
| [651](trajectory.json#L14942) | Pindah direktori → Jalankan Python | Exit `0` |
| [652](trajectory.json#L14965) | Pindah direktori → Baca teks | Exit `0` |
| [653](trajectory.json#L14988) | Pindah direktori → Jalankan Python | Exit `0` |
| [654](trajectory.json#L15011) | Pindah direktori → Jalankan Python | Exit `0` |
| [655](trajectory.json#L15034) | Pindah direktori → Jalankan Python | Exit `0` |
| [656](trajectory.json#L15057) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [657](trajectory.json#L15080) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [658](trajectory.json#L15103) | Pindah direktori → Baca teks | Exit `0` |
| [659](trajectory.json#L15126) | Pindah direktori → Jalankan Python | Exit `0` |
| [660](trajectory.json#L15149) | Pindah direktori → Jalankan Python | Exit `0` |
| [661](trajectory.json#L15172) | Pindah direktori → Jalankan Python | Exit `0` |
| [662](trajectory.json#L15195) | Pindah direktori → Jalankan Python | Exit `0` |
| [663](trajectory.json#L15218) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [664](trajectory.json#L15241) | Baca file | Respons tercatat |
| [665](trajectory.json#L15263) | Baca file | Respons tercatat |
| [666](trajectory.json#L15285) | Tulis file | Respons tercatat |
| [667](trajectory.json#L15309) | Pindah direktori → Jalankan Python | Exit `0` |
| [668](trajectory.json#L15332) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [669](trajectory.json#L15355) | Pindah direktori → Cari dalam teks → Baca awal file → Hitung ukuran atau baris | Exit `0` |
| [670](trajectory.json#L15378) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [671](trajectory.json#L15401) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [672](trajectory.json#L15424) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [673](trajectory.json#L15447) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [674](trajectory.json#L15470) | Pindah direktori → Baca teks | Exit `0` |
| [675](trajectory.json#L15493) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [676](trajectory.json#L15516) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [677](trajectory.json#L15539) | Pindah direktori → Jalankan Python | Exit `0` |
| [678](trajectory.json#L15562) | Pindah direktori → Jalankan Python | Exit `0` |
| [679](trajectory.json#L15585) | Pindah direktori → Jalankan Python | Exit `0` |
| [680](trajectory.json#L15608) | Pindah direktori → Jalankan Python | Exit `0` |
| [681](trajectory.json#L15631) | Pindah direktori → Baca teks | Exit `0` |
| [682](trajectory.json#L15654) | Pindah direktori → Jalankan Python | Exit `0` |
| [683](trajectory.json#L15677) | Pindah direktori → Jalankan Python | Exit `0` |
| [684](trajectory.json#L15700) | Pindah direktori → Jalankan Python | Exit `0` |
| [685](trajectory.json#L15723) | Pindah direktori → Jalankan Python | Exit `0` |
| [686](trajectory.json#L15746) | Pindah direktori → Cari dalam teks → Jalankan Python | Exit `0` |
| [687](trajectory.json#L15769) | Pindah direktori → Jalankan Python | Exit `0` |
| [688](trajectory.json#L15792) | Pindah direktori → Jalankan Python | Exit `0` |
| [689](trajectory.json#L15815) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [690](trajectory.json#L15838) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [691](trajectory.json#L15861) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [692](trajectory.json#L15884) | Pindah direktori → Jalankan Python | Exit `0` |
| [693](trajectory.json#L15907) | Pindah direktori → Jalankan Python | Respons tercatat |
| [694](trajectory.json#L15930) | Pindah direktori → Jalankan Python | Exit `0` |
| [695](trajectory.json#L15953) | Pindah direktori → Baca akhir file | Exit `0` |
| [696](trajectory.json#L15976) | Pindah direktori → Baca akhir file | Exit `0` |
| [697](trajectory.json#L15999) | Pindah direktori → Jalankan Python | Exit `0` |
| [698](trajectory.json#L16022) | Pindah direktori → Baca akhir file | Exit `0` |
| [699](trajectory.json#L16045) | Pindah direktori | Exit `0` |
| [700](trajectory.json#L16068) | Pindah direktori → Jalankan Python | Exit `0` |
| [701](trajectory.json#L16091) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [702](trajectory.json#L16114) | Pindah direktori → Jalankan Python | Exit `1` |
| [703](trajectory.json#L16137) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [704](trajectory.json#L16160) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [705](trajectory.json#L16183) | Pindah direktori → Jalankan Python | Exit `1` |
| [706](trajectory.json#L16206) | Pindah direktori → Jalankan Python | Exit `0` |
| [707](trajectory.json#L16229) | Pindah direktori | Exit `0` |
| [708](trajectory.json#L16252) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [709](trajectory.json#L16275) | Pindah direktori → Jalankan Python | Exit `0` |
| [710](trajectory.json#L16298) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file | Exit `0` |
| [711](trajectory.json#L16321) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [712](trajectory.json#L16344) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [713](trajectory.json#L16367) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [714](trajectory.json#L16390) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [715](trajectory.json#L16413) | Pindah direktori → Baca teks | Exit `0` |
| [716](trajectory.json#L16436) | Pindah direktori → Baca teks | Exit `0` |
| [717](trajectory.json#L16459) | Pindah direktori → Jalankan Python | Exit `0` |
| [718](trajectory.json#L16482) | Pindah direktori → Jalankan Python | Exit `0` |
| [719](trajectory.json#L16505) | Pindah direktori → Jalankan Python | Exit `0` |
| [720](trajectory.json#L16528) | Pindah direktori → Hapus file → Buat ZIP → Periksa atau ekstrak ZIP | Exit `0` |
| [721](trajectory.json#L16551) | Pindah direktori → Jalankan Python | Exit `1` |
| [722](trajectory.json#L16574) | Pindah direktori → Jalankan Python | Exit `0` |
| [723](trajectory.json#L16597) | Pindah direktori → Jalankan Python | Exit `0` |
| [724](trajectory.json#L16620) | Pindah direktori → Jalankan Python | Exit `0` |
| [725](trajectory.json#L16643) | Pindah direktori → Jalankan Python | Exit `0` |
| [726](trajectory.json#L16666) | Pindah direktori → Jalankan Python | Exit `0` |
| [727](trajectory.json#L16689) | Pindah direktori → Hapus file → Buat ZIP → Periksa atau ekstrak ZIP → Baca akhir file → Baca awal file → Cari dalam teks | Exit `0` |
| [728](trajectory.json#L16712) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [729](trajectory.json#L16735) | Kirim jawaban akhir | [Buka final message](final_message.md) |
