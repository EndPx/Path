# Alur kerja division-26-specifications

**Skor 12,34%** · Starter Pi + DeepSeek V4.1 Flash 1017

[Trajectory JSON](trajectory.json) · [Final message](final_message.md) · [Metadata skor](score.json)

## Ringkasan run

- **532 panggilan tool** · 532 panggilan shell.
- **File yang tersedia** · [submission.zip](files/filesystem/final_batch4__electrical_task8_electrical_specs__blind/output/submission.zip).
- **Status shell** · 508 panggilan berakhir dengan exit code 0 dan 24 dengan exit code lain.

## Urutan tindakan

Nomor langkah membuka baris terkait di JSON. Nama tindakan diringkas dari panggilan tool yang tercatat.

| Langkah | Tindakan agent | Status yang tercatat |
| ---: | --- | --- |
| [2](trajectory.json#L16) | Pindah direktori → Lihat daftar file → Baca teks | Exit `0` |
| [3](trajectory.json#L39) | Pindah direktori → Cari file → Urutkan data → Cek ukuran file | Exit `0` |
| [4](trajectory.json#L62) | Pindah direktori → Jalankan Python | Exit `0` |
| [5](trajectory.json#L85) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [6](trajectory.json#L108) | Pindah direktori → Jalankan Python | Exit `0` |
| [7](trajectory.json#L131) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [8](trajectory.json#L154) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [9](trajectory.json#L177) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [10](trajectory.json#L200) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [11](trajectory.json#L223) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [12](trajectory.json#L246) | Pindah direktori → Jalankan Python | Exit `0` |
| [13](trajectory.json#L269) | Pindah direktori → Ekstrak teks PDF → Baca teks | Exit `0` |
| [14](trajectory.json#L292) | Pindah direktori → Baca awal file → Baca teks | Exit `0` |
| [15](trajectory.json#L315) | Pindah direktori → Baca awal file → Cari dalam teks | Exit `0` |
| [16](trajectory.json#L338) | Pindah direktori → Cari dalam teks → Urutkan data | Exit `0` |
| [17](trajectory.json#L361) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [18](trajectory.json#L384) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [19](trajectory.json#L407) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [20](trajectory.json#L430) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [21](trajectory.json#L453) | Pindah direktori → Jalankan Python | Exit `0` |
| [22](trajectory.json#L476) | Pindah direktori → Cari dalam teks → Jalankan Python → Baca awal file | Exit `0` |
| [23](trajectory.json#L499) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [24](trajectory.json#L522) | Pindah direktori → Jalankan Python | Exit `0` |
| [25](trajectory.json#L545) | Pindah direktori → Jalankan Python | Exit `1` |
| [26](trajectory.json#L568) | Pindah direktori → Jalankan Python | Exit `1` |
| [27](trajectory.json#L591) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [28](trajectory.json#L614) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [29](trajectory.json#L637) | Pindah direktori → Baca teks | Exit `1` |
| [30](trajectory.json#L660) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [31](trajectory.json#L683) | Pindah direktori → Cari dalam teks | Exit `0` |
| [32](trajectory.json#L706) | Pindah direktori → Jalankan Python | Exit `0` |
| [33](trajectory.json#L729) | Pindah direktori → Baca teks | Exit `0` |
| [34](trajectory.json#L752) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [35](trajectory.json#L775) | Pindah direktori → Baca teks | Exit `0` |
| [36](trajectory.json#L798) | Pindah direktori → Baca teks | Exit `1` |
| [37](trajectory.json#L821) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [38](trajectory.json#L844) | Pindah direktori → Baca teks | Exit `0` |
| [39](trajectory.json#L867) | Pindah direktori → Baca teks | Exit `0` |
| [40](trajectory.json#L890) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [41](trajectory.json#L913) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [42](trajectory.json#L936) | Pindah direktori → Jalankan Python | Exit `0` |
| [43](trajectory.json#L959) | Pindah direktori → Baca teks → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [44](trajectory.json#L982) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `1` |
| [45](trajectory.json#L1005) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [46](trajectory.json#L1028) | Pindah direktori → Baca awal file → Jalankan Python | Exit `0` |
| [47](trajectory.json#L1051) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [48](trajectory.json#L1074) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [49](trajectory.json#L1097) | Pindah direktori → Jalankan Python | Exit `0` |
| [50](trajectory.json#L1120) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [51](trajectory.json#L1143) | Pindah direktori → Jalankan Python | Exit `0` |
| [52](trajectory.json#L1166) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [53](trajectory.json#L1189) | Pindah direktori → Jalankan Python | Exit `0` |
| [54](trajectory.json#L1212) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [55](trajectory.json#L1235) | Pindah direktori → Jalankan Python | Exit `0` |
| [56](trajectory.json#L1258) | Pindah direktori → Jalankan Python | Exit `0` |
| [57](trajectory.json#L1281) | Pindah direktori → Jalankan Python | Exit `0` |
| [58](trajectory.json#L1304) | Pindah direktori → Jalankan Python | Exit `0` |
| [59](trajectory.json#L1327) | Pindah direktori → Jalankan Python | Exit `0` |
| [60](trajectory.json#L1350) | Pindah direktori → Jalankan Python | Exit `0` |
| [61](trajectory.json#L1373) | Pindah direktori → Jalankan Python | Exit `0` |
| [62](trajectory.json#L1396) | Pindah direktori → Jalankan Python | Exit `0` |
| [63](trajectory.json#L1419) | Pindah direktori → Jalankan Python | Exit `0` |
| [64](trajectory.json#L1442) | Pindah direktori → Jalankan Python | Exit `0` |
| [65](trajectory.json#L1465) | Pindah direktori → Jalankan Python | Exit `0` |
| [66](trajectory.json#L1488) | Pindah direktori → Jalankan Python | Exit `0` |
| [67](trajectory.json#L1511) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [68](trajectory.json#L1534) | Pindah direktori → Jalankan Python | Exit `0` |
| [69](trajectory.json#L1557) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [70](trajectory.json#L1580) | Pindah direktori → Baca teks → Jalankan Python → Baca awal file | Exit `0` |
| [71](trajectory.json#L1603) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [72](trajectory.json#L1626) | Pindah direktori → Jalankan Python | Exit `0` |
| [73](trajectory.json#L1649) | Pindah direktori → Jalankan Python | Exit `0` |
| [74](trajectory.json#L1672) | Pindah direktori → Jalankan Python | Exit `0` |
| [75](trajectory.json#L1695) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [76](trajectory.json#L1718) | Pindah direktori → Jalankan Python | Exit `0` |
| [77](trajectory.json#L1741) | Pindah direktori → Jalankan Python | Exit `0` |
| [78](trajectory.json#L1764) | Pindah direktori → Jalankan Python | Exit `0` |
| [79](trajectory.json#L1787) | Pindah direktori → Jalankan Python | Exit `0` |
| [80](trajectory.json#L1810) | Pindah direktori → Jalankan Python | Exit `0` |
| [81](trajectory.json#L1833) | Pindah direktori → Jalankan Python | Exit `0` |
| [82](trajectory.json#L1856) | Pindah direktori → Jalankan Python | Exit `0` |
| [83](trajectory.json#L1879) | Pindah direktori → Jalankan Python | Exit `0` |
| [84](trajectory.json#L1902) | Pindah direktori → Jalankan Python | Exit `0` |
| [85](trajectory.json#L1925) | Pindah direktori → Jalankan Python | Exit `0` |
| [86](trajectory.json#L1948) | Pindah direktori → Jalankan Python | Exit `0` |
| [87](trajectory.json#L1971) | Pindah direktori → Jalankan Python | Exit `0` |
| [88](trajectory.json#L1994) | Pindah direktori → Jalankan Python | Exit `0` |
| [89](trajectory.json#L2017) | Pindah direktori → Jalankan Python | Exit `0` |
| [90](trajectory.json#L2040) | Pindah direktori → Jalankan Python | Exit `0` |
| [91](trajectory.json#L2063) | Pindah direktori → Jalankan Python | Exit `0` |
| [92](trajectory.json#L2086) | Pindah direktori → Jalankan Python | Exit `0` |
| [93](trajectory.json#L2109) | Pindah direktori → Jalankan Python | Exit `0` |
| [94](trajectory.json#L2132) | Pindah direktori → Jalankan Python | Exit `0` |
| [95](trajectory.json#L2155) | Pindah direktori → Jalankan Python | Exit `0` |
| [96](trajectory.json#L2178) | Pindah direktori → Jalankan Python | Exit `0` |
| [97](trajectory.json#L2201) | Pindah direktori → Jalankan Python | Exit `0` |
| [98](trajectory.json#L2224) | Pindah direktori → Jalankan Python | Exit `0` |
| [99](trajectory.json#L2247) | Pindah direktori → Jalankan Python | Exit `0` |
| [100](trajectory.json#L2270) | Pindah direktori → Jalankan Python | Exit `0` |
| [101](trajectory.json#L2293) | Pindah direktori → Jalankan Python | Exit `0` |
| [102](trajectory.json#L2316) | Pindah direktori → Jalankan Python | Exit `0` |
| [103](trajectory.json#L2339) | Pindah direktori → Jalankan Python | Exit `0` |
| [104](trajectory.json#L2362) | Pindah direktori → Jalankan Python | Exit `0` |
| [105](trajectory.json#L2385) | Pindah direktori → Jalankan Python | Exit `0` |
| [106](trajectory.json#L2408) | Pindah direktori → Jalankan Python | Exit `0` |
| [107](trajectory.json#L2431) | Pindah direktori → Jalankan Python | Exit `0` |
| [108](trajectory.json#L2454) | Pindah direktori → Jalankan Python | Exit `0` |
| [109](trajectory.json#L2477) | Pindah direktori → Jalankan Python | Exit `0` |
| [110](trajectory.json#L2500) | Pindah direktori → Jalankan Python | Exit `0` |
| [111](trajectory.json#L2523) | Pindah direktori → Jalankan Python | Exit `0` |
| [112](trajectory.json#L2546) | Pindah direktori → Jalankan Python | Exit `0` |
| [113](trajectory.json#L2569) | Pindah direktori → Jalankan Python | Exit `0` |
| [114](trajectory.json#L2592) | Pindah direktori → Jalankan Python | Exit `0` |
| [115](trajectory.json#L2615) | Pindah direktori → Jalankan Python | Exit `0` |
| [116](trajectory.json#L2638) | Pindah direktori → Jalankan Python | Exit `0` |
| [117](trajectory.json#L2661) | Pindah direktori → Jalankan Python | Exit `0` |
| [118](trajectory.json#L2684) | Pindah direktori → Jalankan Python | Exit `0` |
| [119](trajectory.json#L2707) | Pindah direktori → Jalankan Python | Exit `0` |
| [120](trajectory.json#L2730) | Pindah direktori → Jalankan Python | Exit `0` |
| [121](trajectory.json#L2753) | Pindah direktori → Jalankan Python | Exit `0` |
| [122](trajectory.json#L2776) | Pindah direktori → Jalankan Python | Exit `0` |
| [123](trajectory.json#L2799) | Pindah direktori → Jalankan Python | Exit `0` |
| [124](trajectory.json#L2822) | Pindah direktori → Jalankan Python | Exit `0` |
| [125](trajectory.json#L2845) | Pindah direktori → Jalankan Python | Exit `0` |
| [126](trajectory.json#L2868) | Pindah direktori → Jalankan Python | Exit `0` |
| [127](trajectory.json#L2891) | Pindah direktori → Jalankan Python | Exit `0` |
| [128](trajectory.json#L2914) | Pindah direktori → Jalankan Python | Exit `0` |
| [129](trajectory.json#L2937) | Pindah direktori → Jalankan Python | Exit `0` |
| [130](trajectory.json#L2960) | Pindah direktori → Jalankan Python | Exit `0` |
| [131](trajectory.json#L2983) | Pindah direktori → Jalankan Python | Exit `0` |
| [132](trajectory.json#L3006) | Pindah direktori → Jalankan Python | Exit `0` |
| [133](trajectory.json#L3029) | Pindah direktori → Jalankan Python | Exit `0` |
| [134](trajectory.json#L3052) | Pindah direktori → Jalankan Python | Exit `0` |
| [135](trajectory.json#L3075) | Pindah direktori → Jalankan Python | Exit `0` |
| [136](trajectory.json#L3098) | Pindah direktori → Jalankan Python | Exit `0` |
| [137](trajectory.json#L3121) | Pindah direktori → Jalankan Python | Exit `0` |
| [138](trajectory.json#L3144) | Pindah direktori → Jalankan Python | Exit `0` |
| [139](trajectory.json#L3167) | Pindah direktori → Jalankan Python | Exit `0` |
| [140](trajectory.json#L3190) | Pindah direktori → Jalankan Python | Exit `0` |
| [141](trajectory.json#L3213) | Pindah direktori → Jalankan Python | Exit `0` |
| [142](trajectory.json#L3236) | Pindah direktori → Jalankan Python | Exit `0` |
| [143](trajectory.json#L3259) | Pindah direktori → Jalankan Python | Exit `0` |
| [144](trajectory.json#L3282) | Pindah direktori → Jalankan Python | Exit `0` |
| [145](trajectory.json#L3305) | Pindah direktori → Jalankan Python | Exit `0` |
| [146](trajectory.json#L3328) | Pindah direktori → Jalankan Python | Exit `0` |
| [147](trajectory.json#L3351) | Pindah direktori → Jalankan Python | Exit `0` |
| [148](trajectory.json#L3374) | Pindah direktori → Jalankan Python | Exit `0` |
| [149](trajectory.json#L3397) | Pindah direktori → Jalankan Python | Exit `0` |
| [150](trajectory.json#L3420) | Pindah direktori → Jalankan Python | Exit `0` |
| [151](trajectory.json#L3443) | Pindah direktori → Jalankan Python | Exit `0` |
| [152](trajectory.json#L3466) | Pindah direktori → Jalankan Python | Exit `0` |
| [153](trajectory.json#L3489) | Pindah direktori → Jalankan Python | Exit `0` |
| [154](trajectory.json#L3512) | Pindah direktori → Jalankan Python | Exit `0` |
| [155](trajectory.json#L3535) | Pindah direktori → Jalankan Python | Exit `0` |
| [156](trajectory.json#L3558) | Pindah direktori → Jalankan Python | Exit `0` |
| [157](trajectory.json#L3581) | Pindah direktori → Jalankan Python | Exit `0` |
| [158](trajectory.json#L3604) | Pindah direktori → Jalankan Python | Exit `0` |
| [159](trajectory.json#L3627) | Pindah direktori → Jalankan Python | Exit `0` |
| [160](trajectory.json#L3650) | Pindah direktori → Jalankan Python | Exit `0` |
| [161](trajectory.json#L3673) | Pindah direktori → Jalankan Python | Exit `0` |
| [162](trajectory.json#L3696) | Pindah direktori → Jalankan Python | Exit `0` |
| [163](trajectory.json#L3719) | Pindah direktori → Jalankan Python | Exit `0` |
| [164](trajectory.json#L3742) | Pindah direktori → Jalankan Python | Exit `0` |
| [165](trajectory.json#L3765) | Pindah direktori → Jalankan Python | Exit `0` |
| [166](trajectory.json#L3788) | Pindah direktori → Jalankan Python | Exit `0` |
| [167](trajectory.json#L3811) | Pindah direktori → Jalankan Python | Exit `0` |
| [168](trajectory.json#L3834) | Pindah direktori → Jalankan Python | Exit `0` |
| [169](trajectory.json#L3857) | Pindah direktori → Jalankan Python | Exit `0` |
| [170](trajectory.json#L3880) | Pindah direktori → Jalankan Python | Exit `0` |
| [171](trajectory.json#L3903) | Pindah direktori → Jalankan Python | Exit `0` |
| [172](trajectory.json#L3926) | Pindah direktori → Jalankan Python | Exit `0` |
| [173](trajectory.json#L3949) | Pindah direktori → Jalankan Python | Exit `0` |
| [174](trajectory.json#L3972) | Pindah direktori → Jalankan Python | Exit `0` |
| [175](trajectory.json#L3995) | Pindah direktori → Jalankan Python | Exit `0` |
| [176](trajectory.json#L4018) | Pindah direktori → Jalankan Python | Exit `0` |
| [177](trajectory.json#L4041) | Pindah direktori → Jalankan Python | Exit `0` |
| [178](trajectory.json#L4064) | Pindah direktori → Jalankan Python | Exit `0` |
| [179](trajectory.json#L4087) | Pindah direktori → Jalankan Python | Exit `0` |
| [180](trajectory.json#L4110) | Pindah direktori → Jalankan Python | Exit `0` |
| [181](trajectory.json#L4133) | Pindah direktori → Jalankan Python | Exit `0` |
| [182](trajectory.json#L4156) | Pindah direktori → Jalankan Python | Exit `0` |
| [183](trajectory.json#L4179) | Pindah direktori → Jalankan Python | Exit `0` |
| [184](trajectory.json#L4202) | Pindah direktori → Jalankan Python | Exit `0` |
| [185](trajectory.json#L4225) | Pindah direktori → Jalankan Python | Exit `0` |
| [186](trajectory.json#L4248) | Pindah direktori → Jalankan Python | Exit `0` |
| [187](trajectory.json#L4271) | Pindah direktori → Jalankan Python | Exit `0` |
| [188](trajectory.json#L4294) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [189](trajectory.json#L4317) | Pindah direktori → Jalankan Python | Exit `0` |
| [190](trajectory.json#L4340) | Pindah direktori → Jalankan Python | Exit `0` |
| [191](trajectory.json#L4363) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [192](trajectory.json#L4386) | Pindah direktori → Jalankan Python | Exit `0` |
| [193](trajectory.json#L4409) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [194](trajectory.json#L4432) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [195](trajectory.json#L4455) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [196](trajectory.json#L4478) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [197](trajectory.json#L4501) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [198](trajectory.json#L4524) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [199](trajectory.json#L4547) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [200](trajectory.json#L4570) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [201](trajectory.json#L4593) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [202](trajectory.json#L4616) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [203](trajectory.json#L4639) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [204](trajectory.json#L4662) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [205](trajectory.json#L4685) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [206](trajectory.json#L4708) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [207](trajectory.json#L4731) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [208](trajectory.json#L4754) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [209](trajectory.json#L4777) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [210](trajectory.json#L4800) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [211](trajectory.json#L4823) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [212](trajectory.json#L4846) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [213](trajectory.json#L4869) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [214](trajectory.json#L4892) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [215](trajectory.json#L4915) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [216](trajectory.json#L4938) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [217](trajectory.json#L4961) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [218](trajectory.json#L4984) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [219](trajectory.json#L5007) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [220](trajectory.json#L5030) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [221](trajectory.json#L5053) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [222](trajectory.json#L5076) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [223](trajectory.json#L5099) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [224](trajectory.json#L5122) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [225](trajectory.json#L5145) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [226](trajectory.json#L5168) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [227](trajectory.json#L5191) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [228](trajectory.json#L5214) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [229](trajectory.json#L5237) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [230](trajectory.json#L5260) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [231](trajectory.json#L5283) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [232](trajectory.json#L5306) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [233](trajectory.json#L5329) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [234](trajectory.json#L5352) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [235](trajectory.json#L5375) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [236](trajectory.json#L5398) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [237](trajectory.json#L5421) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [238](trajectory.json#L5444) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [239](trajectory.json#L5467) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [240](trajectory.json#L5490) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [241](trajectory.json#L5513) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [242](trajectory.json#L5536) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [243](trajectory.json#L5559) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [244](trajectory.json#L5582) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [245](trajectory.json#L5605) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [246](trajectory.json#L5628) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [247](trajectory.json#L5651) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [248](trajectory.json#L5674) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [249](trajectory.json#L5697) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [250](trajectory.json#L5720) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [251](trajectory.json#L5743) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [252](trajectory.json#L5766) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [253](trajectory.json#L5789) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [254](trajectory.json#L5812) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [255](trajectory.json#L5835) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [256](trajectory.json#L5858) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [257](trajectory.json#L5881) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [258](trajectory.json#L5904) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [259](trajectory.json#L5927) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [260](trajectory.json#L5950) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [261](trajectory.json#L5973) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [262](trajectory.json#L5996) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [263](trajectory.json#L6019) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [264](trajectory.json#L6042) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [265](trajectory.json#L6065) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [266](trajectory.json#L6088) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [267](trajectory.json#L6111) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [268](trajectory.json#L6134) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [269](trajectory.json#L6157) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [270](trajectory.json#L6180) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [271](trajectory.json#L6203) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [272](trajectory.json#L6226) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [273](trajectory.json#L6249) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [274](trajectory.json#L6272) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [275](trajectory.json#L6295) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [276](trajectory.json#L6318) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [277](trajectory.json#L6341) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [278](trajectory.json#L6364) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [279](trajectory.json#L6387) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [280](trajectory.json#L6410) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [281](trajectory.json#L6433) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [282](trajectory.json#L6456) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [283](trajectory.json#L6479) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [284](trajectory.json#L6502) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [285](trajectory.json#L6525) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [286](trajectory.json#L6548) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [287](trajectory.json#L6571) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [288](trajectory.json#L6594) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [289](trajectory.json#L6617) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [290](trajectory.json#L6640) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [291](trajectory.json#L6663) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [292](trajectory.json#L6686) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [293](trajectory.json#L6709) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [294](trajectory.json#L6732) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [295](trajectory.json#L6755) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [296](trajectory.json#L6778) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [297](trajectory.json#L6801) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [298](trajectory.json#L6824) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [299](trajectory.json#L6847) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [300](trajectory.json#L6870) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [301](trajectory.json#L6893) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [302](trajectory.json#L6916) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [303](trajectory.json#L6939) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [304](trajectory.json#L6962) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [305](trajectory.json#L6985) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [306](trajectory.json#L7008) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [307](trajectory.json#L7031) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [308](trajectory.json#L7054) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [309](trajectory.json#L7077) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [310](trajectory.json#L7100) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [311](trajectory.json#L7123) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [312](trajectory.json#L7146) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [313](trajectory.json#L7169) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [314](trajectory.json#L7192) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [315](trajectory.json#L7215) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [316](trajectory.json#L7238) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [317](trajectory.json#L7261) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [318](trajectory.json#L7284) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [319](trajectory.json#L7307) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [320](trajectory.json#L7330) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [321](trajectory.json#L7353) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [322](trajectory.json#L7376) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [323](trajectory.json#L7399) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [324](trajectory.json#L7422) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [325](trajectory.json#L7445) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [326](trajectory.json#L7468) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [327](trajectory.json#L7491) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [328](trajectory.json#L7514) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [329](trajectory.json#L7537) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [330](trajectory.json#L7560) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [331](trajectory.json#L7583) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [332](trajectory.json#L7606) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [333](trajectory.json#L7629) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [334](trajectory.json#L7652) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [335](trajectory.json#L7675) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [336](trajectory.json#L7698) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [337](trajectory.json#L7721) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [338](trajectory.json#L7744) | Pindah direktori → Baca teks → Jalankan Python → Baca awal file | Exit `0` |
| [339](trajectory.json#L7767) | Pindah direktori → Jalankan Python | Exit `0` |
| [340](trajectory.json#L7790) | Pindah direktori → Jalankan Python | Exit `0` |
| [341](trajectory.json#L7813) | Pindah direktori → Jalankan Python | Exit `0` |
| [342](trajectory.json#L7836) | Pindah direktori → Baca teks | Exit `0` |
| [343](trajectory.json#L7859) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [344](trajectory.json#L7882) | Pindah direktori → Baca teks | Exit `0` |
| [345](trajectory.json#L7905) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [346](trajectory.json#L7928) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [347](trajectory.json#L7951) | Pindah direktori → Jalankan Python | Exit `0` |
| [348](trajectory.json#L7974) | Pindah direktori → Jalankan Python | Exit `0` |
| [349](trajectory.json#L7997) | Pindah direktori → Ekstrak teks PDF → Baca awal file | Exit `0` |
| [350](trajectory.json#L8020) | Pindah direktori → Ekstrak teks PDF → Ambil atau olah teks | Exit `0` |
| [351](trajectory.json#L8043) | Pindah direktori → Ekstrak teks PDF → Hitung ukuran atau baris → Cari dalam teks → Baca awal file | Exit `0` |
| [352](trajectory.json#L8066) | Pindah direktori → Baca teks | Exit `0` |
| [353](trajectory.json#L8089) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [354](trajectory.json#L8112) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [355](trajectory.json#L8135) | Pindah direktori → Baca teks | Exit `0` |
| [356](trajectory.json#L8158) | Pindah direktori → Baca teks → Jalankan Python | Exit `1` |
| [357](trajectory.json#L8181) | Pindah direktori → Baca teks | Exit `0` |
| [358](trajectory.json#L8204) | Pindah direktori → Baca teks | Exit `1` |
| [359](trajectory.json#L8227) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [360](trajectory.json#L8250) | Pindah direktori → Baca teks | Exit `0` |
| [361](trajectory.json#L8273) | Pindah direktori → Baca teks | Exit `0` |
| [362](trajectory.json#L8296) | Pindah direktori → Jalankan Python | Exit `0` |
| [363](trajectory.json#L8319) | Pindah direktori → Baca teks | Exit `0` |
| [364](trajectory.json#L8342) | Pindah direktori → Baca teks | Exit `0` |
| [365](trajectory.json#L8365) | Pindah direktori → Jalankan Python | Exit `0` |
| [366](trajectory.json#L8388) | Pindah direktori → Baca teks | Exit `0` |
| [367](trajectory.json#L8411) | Pindah direktori → Jalankan Python | Exit `0` |
| [368](trajectory.json#L8434) | Pindah direktori → Jalankan Python | Exit `0` |
| [369](trajectory.json#L8457) | Pindah direktori → Jalankan Python | Exit `0` |
| [370](trajectory.json#L8480) | Pindah direktori → Baca teks | Exit `0` |
| [371](trajectory.json#L8503) | Pindah direktori → Baca teks | Exit `0` |
| [372](trajectory.json#L8526) | Pindah direktori → Lihat daftar file → Jalankan Python | Exit `0` |
| [373](trajectory.json#L8549) | Pindah direktori → Baca awal file → Baca teks | Exit `0` |
| [374](trajectory.json#L8572) | Pindah direktori → Baca teks | Exit `0` |
| [375](trajectory.json#L8595) | Pindah direktori → Baca teks | Exit `0` |
| [376](trajectory.json#L8618) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [377](trajectory.json#L8641) | Pindah direktori → Baca teks | Exit `0` |
| [378](trajectory.json#L8664) | Pindah direktori → Jalankan Python | Exit `0` |
| [379](trajectory.json#L8687) | Pindah direktori → Baca teks | Exit `0` |
| [380](trajectory.json#L8710) | Pindah direktori → Baca teks | Exit `1` |
| [381](trajectory.json#L8733) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [382](trajectory.json#L8756) | Pindah direktori → Baca teks | Exit `0` |
| [383](trajectory.json#L8779) | Pindah direktori → Baca teks | Exit `1` |
| [384](trajectory.json#L8802) | Pindah direktori → Jalankan Python | Exit `0` |
| [385](trajectory.json#L8825) | Pindah direktori → Jalankan Python | Exit `1` |
| [386](trajectory.json#L8848) | Pindah direktori → Jalankan Python | Exit `0` |
| [387](trajectory.json#L8871) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [388](trajectory.json#L8894) | Pindah direktori → Jalankan Python | Exit `1` |
| [389](trajectory.json#L8917) | Pindah direktori → Jalankan Python | Exit `0` |
| [390](trajectory.json#L8940) | Pindah direktori → Baca teks | Exit `1` |
| [391](trajectory.json#L8963) | Pindah direktori → Jalankan Python | Exit `0` |
| [392](trajectory.json#L8986) | Pindah direktori → Jalankan Python → Baca teks | Exit `0` |
| [393](trajectory.json#L9009) | Pindah direktori → Jalankan Python | Exit `0` |
| [394](trajectory.json#L9032) | Pindah direktori → Baca teks | Exit `0` |
| [395](trajectory.json#L9055) | Pindah direktori → Jalankan Python | Exit `0` |
| [396](trajectory.json#L9078) | Pindah direktori → Jalankan Python | Exit `0` |
| [397](trajectory.json#L9101) | Pindah direktori → Baca teks | Exit `0` |
| [398](trajectory.json#L9124) | Pindah direktori → Ekstrak teks PDF → Jalankan Python | Exit `0` |
| [399](trajectory.json#L9147) | Pindah direktori → Ekstrak teks PDF | Exit `0` |
| [400](trajectory.json#L9170) | Pindah direktori → Baca teks | Exit `0` |
| [401](trajectory.json#L9193) | Pindah direktori → Jalankan Python | Exit `0` |
| [402](trajectory.json#L9216) | Pindah direktori → Jalankan Python → Baca teks | Exit `1` |
| [403](trajectory.json#L9239) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `1` |
| [404](trajectory.json#L9262) | Pindah direktori → Baca teks | Exit `0` |
| [405](trajectory.json#L9285) | Pindah direktori → Jalankan Python | Exit `0` |
| [406](trajectory.json#L9308) | Pindah direktori → Jalankan Python | Exit `0` |
| [407](trajectory.json#L9331) | Pindah direktori → Baca teks | Exit `0` |
| [408](trajectory.json#L9354) | Pindah direktori → Baca teks | Exit `0` |
| [409](trajectory.json#L9377) | Pindah direktori → Jalankan Python | Exit `0` |
| [410](trajectory.json#L9400) | Pindah direktori → Jalankan Python | Exit `0` |
| [411](trajectory.json#L9423) | Pindah direktori → Jalankan Python | Exit `0` |
| [412](trajectory.json#L9446) | Pindah direktori → Lihat daftar file → Baca awal file → Hitung ukuran atau baris → Ekstrak teks PDF | Exit `0` |
| [413](trajectory.json#L9469) | Pindah direktori → Baca awal file → Cari dalam teks → Baca akhir file → Hitung ukuran atau baris | Exit `0` |
| [414](trajectory.json#L9492) | Pindah direktori → Cari dalam teks → Urutkan data → Baca awal file | Exit `0` |
| [415](trajectory.json#L9515) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [416](trajectory.json#L9538) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [417](trajectory.json#L9561) | Pindah direktori → Buat folder → Baca teks | Exit `0` |
| [418](trajectory.json#L9584) | Pindah direktori → Baca teks | Exit `0` |
| [419](trajectory.json#L9607) | Pindah direktori → Baca teks | Exit `0` |
| [420](trajectory.json#L9630) | Pindah direktori → Jalankan Python | Exit `0` |
| [421](trajectory.json#L9653) | Pindah direktori → Baca teks | Exit `0` |
| [422](trajectory.json#L9676) | Pindah direktori → Baca teks | Exit `0` |
| [423](trajectory.json#L9699) | Pindah direktori → Jalankan Python | Exit `0` |
| [424](trajectory.json#L9722) | Pindah direktori → Baca teks | Exit `0` |
| [425](trajectory.json#L9745) | Pindah direktori → Jalankan Python | Exit `0` |
| [426](trajectory.json#L9768) | Pindah direktori → Jalankan Python | Exit `0` |
| [427](trajectory.json#L9791) | Pindah direktori → Baca teks | Exit `0` |
| [428](trajectory.json#L9814) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [429](trajectory.json#L9837) | Pindah direktori → Cari dalam teks → Urutkan data → Baca awal file | Exit `0` |
| [430](trajectory.json#L9860) | Pindah direktori → Baca teks | Exit `0` |
| [431](trajectory.json#L9883) | Pindah direktori → Jalankan Python | Exit `0` |
| [432](trajectory.json#L9906) | Pindah direktori → Baca teks | Exit `0` |
| [433](trajectory.json#L9929) | Pindah direktori → Jalankan Python | Exit `0` |
| [434](trajectory.json#L9952) | Pindah direktori → Baca teks | Exit `0` |
| [435](trajectory.json#L9975) | Pindah direktori → Baca teks | Exit `1` |
| [436](trajectory.json#L9998) | Pindah direktori → Jalankan Python | Exit `1` |
| [437](trajectory.json#L10021) | Pindah direktori → Jalankan Python | Exit `1` |
| [438](trajectory.json#L10044) | Pindah direktori → Jalankan Python | Exit `0` |
| [439](trajectory.json#L10067) | Pindah direktori → Jalankan Python | Exit `0` |
| [440](trajectory.json#L10090) | Pindah direktori → Jalankan Python | Exit `0` |
| [441](trajectory.json#L10113) | Pindah direktori → Baca teks | Exit `0` |
| [442](trajectory.json#L10136) | Pindah direktori → Jalankan Python | Exit `0` |
| [443](trajectory.json#L10159) | Pindah direktori → Jalankan Python | Exit `0` |
| [444](trajectory.json#L10182) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [445](trajectory.json#L10205) | Pindah direktori → Jalankan Python | Exit `0` |
| [446](trajectory.json#L10228) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [447](trajectory.json#L10251) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [448](trajectory.json#L10274) | Pindah direktori → Baca teks | Exit `0` |
| [449](trajectory.json#L10297) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [450](trajectory.json#L10320) | Pindah direktori → Baca teks | Exit `0` |
| [451](trajectory.json#L10343) | Pindah direktori → Cari dalam teks → Baca awal file → Lihat daftar file | Exit `0` |
| [452](trajectory.json#L10366) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [453](trajectory.json#L10389) | Pindah direktori → Jalankan Python | Exit `0` |
| [454](trajectory.json#L10412) | Pindah direktori → Jalankan Python | Exit `0` |
| [455](trajectory.json#L10435) | Pindah direktori → Jalankan Python | Exit `0` |
| [456](trajectory.json#L10458) | Pindah direktori → Baca teks | Exit `0` |
| [457](trajectory.json#L10481) | Pindah direktori → Jalankan Python | Exit `0` |
| [458](trajectory.json#L10504) | Pindah direktori → Baca teks | Exit `0` |
| [459](trajectory.json#L10527) | Pindah direktori → Jalankan Python | Exit `0` |
| [460](trajectory.json#L10550) | Pindah direktori → Jalankan Python | Exit `0` |
| [461](trajectory.json#L10573) | Pindah direktori → Jalankan Python | Exit `0` |
| [462](trajectory.json#L10596) | Pindah direktori → Baca teks | Exit `0` |
| [463](trajectory.json#L10619) | Pindah direktori → Jalankan Python | Exit `0` |
| [464](trajectory.json#L10642) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [465](trajectory.json#L10665) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [466](trajectory.json#L10688) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [467](trajectory.json#L10711) | Pindah direktori → Jalankan Python → Baca teks | Exit `0` |
| [468](trajectory.json#L10734) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [469](trajectory.json#L10757) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [470](trajectory.json#L10780) | Pindah direktori → Jalankan Python | Exit `0` |
| [471](trajectory.json#L10803) | Pindah direktori → Baca teks | Exit `0` |
| [472](trajectory.json#L10826) | Pindah direktori → Jalankan Python | Exit `0` |
| [473](trajectory.json#L10849) | Pindah direktori → Jalankan Python | Exit `0` |
| [474](trajectory.json#L10872) | Pindah direktori → Jalankan Python | Exit `0` |
| [475](trajectory.json#L10895) | Pindah direktori → Jalankan Python | Exit `0` |
| [476](trajectory.json#L10918) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [477](trajectory.json#L10941) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [478](trajectory.json#L10964) | Pindah direktori → Jalankan Python | Exit `0` |
| [479](trajectory.json#L10987) | Pindah direktori → Jalankan Python | Exit `0` |
| [480](trajectory.json#L11010) | Pindah direktori → Baca teks | Exit `1` |
| [481](trajectory.json#L11033) | Pindah direktori → Jalankan Python | Exit `0` |
| [482](trajectory.json#L11056) | Pindah direktori → Jalankan Python | Exit `0` |
| [483](trajectory.json#L11079) | Pindah direktori → Jalankan Python | Exit `0` |
| [484](trajectory.json#L11102) | Pindah direktori → Jalankan Python → Baca teks | Exit `1` |
| [485](trajectory.json#L11125) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `1` |
| [486](trajectory.json#L11148) | Pindah direktori → Jalankan Python | Exit `0` |
| [487](trajectory.json#L11171) | Pindah direktori → Jalankan Python | Exit `1` |
| [488](trajectory.json#L11194) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `1` |
| [489](trajectory.json#L11217) | Pindah direktori → Jalankan Python | Exit `0` |
| [490](trajectory.json#L11240) | Pindah direktori → Jalankan Python | Exit `0` |
| [491](trajectory.json#L11263) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [492](trajectory.json#L11286) | Pindah direktori → Jalankan Python | Exit `0` |
| [493](trajectory.json#L11309) | Pindah direktori → Jalankan Python | Exit `0` |
| [494](trajectory.json#L11332) | Pindah direktori → Baca teks | Exit `1` |
| [495](trajectory.json#L11355) | Pindah direktori → Jalankan Python | Exit `0` |
| [496](trajectory.json#L11378) | Pindah direktori → Jalankan Python | Exit `1` |
| [497](trajectory.json#L11401) | Pindah direktori → Jalankan Python | Exit `0` |
| [498](trajectory.json#L11424) | Pindah direktori → Jalankan Python | Exit `0` |
| [499](trajectory.json#L11447) | Pindah direktori → Baca teks | Exit `0` |
| [500](trajectory.json#L11470) | Pindah direktori → Baca teks | Exit `0` |
| [501](trajectory.json#L11493) | Pindah direktori → Jalankan Python | Exit `0` |
| [502](trajectory.json#L11516) | Pindah direktori → Buat folder → Hapus file → Salin file → Buat ZIP → Periksa atau ekstrak ZIP | Exit `0` |
| [503](trajectory.json#L11539) | Pindah direktori → Hapus file → Buat folder → Periksa atau ekstrak ZIP → Jalankan Python | Exit `0` |
| [504](trajectory.json#L11562) | Pindah direktori → Jalankan Python | Exit `0` |
| [505](trajectory.json#L11585) | Pindah direktori → Jalankan Python | Exit `0` |
| [506](trajectory.json#L11608) | Pindah direktori → Jalankan Python | Exit `0` |
| [507](trajectory.json#L11631) | Pindah direktori → Jalankan Python | Exit `0` |
| [508](trajectory.json#L11654) | Pindah direktori → Jalankan Python | Exit `0` |
| [509](trajectory.json#L11677) | Pindah direktori → Jalankan Python | Exit `0` |
| [510](trajectory.json#L11700) | Pindah direktori → Jalankan Python | Exit `0` |
| [511](trajectory.json#L11723) | Pindah direktori → Jalankan Python → Hapus file → Salin file | Exit `0` |
| [512](trajectory.json#L11746) | Pindah direktori → Jalankan Python | Exit `0` |
| [513](trajectory.json#L11769) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [514](trajectory.json#L11792) | Pindah direktori → Jalankan Python | Exit `0` |
| [515](trajectory.json#L11815) | Pindah direktori → Jalankan Python | Exit `0` |
| [516](trajectory.json#L11838) | Pindah direktori → Jalankan Python | Exit `0` |
| [517](trajectory.json#L11861) | Pindah direktori → Cari dalam teks | Exit `0` |
| [518](trajectory.json#L11884) | Pindah direktori → Jalankan Python → Hapus file → Salin file | Exit `0` |
| [519](trajectory.json#L11907) | Pindah direktori → Hapus file → Buat folder → Salin file → Buat ZIP → Periksa atau ekstrak ZIP → Lihat daftar file | Exit `0` |
| [520](trajectory.json#L11930) | Pindah direktori → Hapus file → Buat folder → Periksa atau ekstrak ZIP → Jalankan Python | Exit `0` |
| [521](trajectory.json#L11953) | Pindah direktori → Jalankan Python | Exit `0` |
| [522](trajectory.json#L11976) | Pindah direktori → Jalankan Python | Exit `0` |
| [523](trajectory.json#L11999) | Pindah direktori → Jalankan Python | Exit `0` |
| [524](trajectory.json#L12022) | Pindah direktori → Jalankan Python | Exit `0` |
| [525](trajectory.json#L12045) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [526](trajectory.json#L12068) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [527](trajectory.json#L12091) | Pindah direktori → Jalankan Python | Exit `0` |
| [528](trajectory.json#L12114) | Pindah direktori → Hapus file → Buat folder → Salin file → Buat ZIP → Periksa atau ekstrak ZIP → Jalankan Python | Exit `0` |
| [529](trajectory.json#L12137) | Pindah direktori → Jalankan Python | Exit `0` |
| [530](trajectory.json#L12160) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [531](trajectory.json#L12183) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Jalankan Python | Exit `0` |
| [532](trajectory.json#L12206) | Pindah direktori → Hapus file → Buat folder → Salin file → Buat ZIP → Periksa atau ekstrak ZIP → Jalankan Python | Exit `0` |
| [533](trajectory.json#L12229) | Pindah direktori → Jalankan Python | Exit `0` |
| [534](trajectory.json#L12252) | Kirim jawaban akhir | [Buka final message](final_message.md) |
