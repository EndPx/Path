# Alur kerja wind-diaphragm-shear

**Skor 10,48%** · Starter Pi + DeepSeek V4.1 Flash 1017

[Trajectory JSON](trajectory.json) · [Final message](final_message.md) · [Metadata skor](score.json)

## Ringkasan run

- **564 panggilan tool** · 561 panggilan shell, 3 penulisan file.
- **File yang tersedia** · [submission.zip](files/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip).
- **Status shell** · 513 panggilan berakhir dengan exit code 0 dan 48 dengan exit code lain.

## Urutan tindakan

Nomor langkah membuka baris terkait di JSON. Nama tindakan diringkas dari panggilan tool yang tercatat.

| Langkah | Tindakan agent | Status yang tercatat |
| ---: | --- | --- |
| [2](trajectory.json#L16) | Pindah direktori → Cari file → Baca awal file → Baca teks | Exit `0` |
| [3](trajectory.json#L39) | Pindah direktori → Lihat daftar file → Cek ukuran file | Exit `0` |
| [4](trajectory.json#L62) | Pindah direktori → Jalankan Python | Exit `0` |
| [5](trajectory.json#L85) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [6](trajectory.json#L108) | Pindah direktori → Jalankan Python | Exit `0` |
| [7](trajectory.json#L131) | Pindah direktori → Jalankan Python | Exit `0` |
| [8](trajectory.json#L154) | Pindah direktori → Baca awal file → Hitung ukuran atau baris → Jalankan Python | Exit `0` |
| [9](trajectory.json#L177) | Pindah direktori → Jalankan Python | Exit `0` |
| [10](trajectory.json#L200) | Pindah direktori → Jalankan Python | Exit `0` |
| [11](trajectory.json#L223) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [12](trajectory.json#L246) | Pindah direktori → Jalankan Python | Exit `0` |
| [13](trajectory.json#L269) | Pindah direktori → Jalankan Python | Exit `0` |
| [14](trajectory.json#L292) | Pindah direktori → Baca awal file → Hitung ukuran atau baris → Cari dalam teks | Exit `0` |
| [15](trajectory.json#L315) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [16](trajectory.json#L338) | Pindah direktori → Jalankan Python | Exit `0` |
| [17](trajectory.json#L361) | Pindah direktori → Jalankan Python | Exit `0` |
| [18](trajectory.json#L384) | Pindah direktori → Jalankan Python | Exit `0` |
| [19](trajectory.json#L407) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [20](trajectory.json#L430) | Pindah direktori → Jalankan Python | Exit `1` |
| [21](trajectory.json#L453) | Pindah direktori → Jalankan Python | Exit `0` |
| [22](trajectory.json#L476) | Pindah direktori → Baca awal file → Baca teks → Jalankan Python | Exit `0` |
| [23](trajectory.json#L499) | Pindah direktori → Jalankan Python | Exit `0` |
| [24](trajectory.json#L522) | Pindah direktori → Jalankan Python | Exit `1` |
| [25](trajectory.json#L545) | Pindah direktori → Jalankan Python | Exit `0` |
| [26](trajectory.json#L568) | Pindah direktori → Jalankan Python | Exit `0` |
| [27](trajectory.json#L591) | Pindah direktori → Jalankan Python | Exit `0` |
| [28](trajectory.json#L614) | Pindah direktori → Jalankan Python | Exit `0` |
| [29](trajectory.json#L637) | Pindah direktori → Jalankan Python | Exit `0` |
| [30](trajectory.json#L660) | Pindah direktori → Jalankan Python | Exit `0` |
| [31](trajectory.json#L683) | Pindah direktori → Buat folder → Jalankan Python | Exit `0` |
| [32](trajectory.json#L706) | Tulis file | Respons tercatat |
| [33](trajectory.json#L730) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [34](trajectory.json#L753) | Tulis file | Respons tercatat |
| [35](trajectory.json#L777) | Pindah direktori → Jalankan Python | Exit `0` |
| [36](trajectory.json#L800) | Pindah direktori → Jalankan Python | Exit `0` |
| [37](trajectory.json#L823) | Pindah direktori → Jalankan Python | Exit `0` |
| [38](trajectory.json#L846) | Pindah direktori → Baca teks | Exit `0` |
| [39](trajectory.json#L869) | Pindah direktori → Jalankan Python | Exit `0` |
| [40](trajectory.json#L892) | Pindah direktori → Jalankan Python | Exit `0` |
| [41](trajectory.json#L915) | Pindah direktori → Jalankan Python | Exit `0` |
| [42](trajectory.json#L938) | Pindah direktori → Baca teks | Exit `1` |
| [43](trajectory.json#L961) | Pindah direktori → Jalankan Python | Exit `0` |
| [44](trajectory.json#L984) | Pindah direktori → Lihat daftar file | Exit `2` |
| [45](trajectory.json#L1007) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [46](trajectory.json#L1030) | Pindah direktori → Jalankan Python | Exit `0` |
| [47](trajectory.json#L1053) | Pindah direktori → Jalankan Python | Exit `0` |
| [48](trajectory.json#L1076) | Pindah direktori → Jalankan Python | Exit `0` |
| [49](trajectory.json#L1099) | Pindah direktori → Jalankan Python | Exit `0` |
| [50](trajectory.json#L1122) | Pindah direktori → Jalankan Python | Exit `0` |
| [51](trajectory.json#L1145) | Pindah direktori → Jalankan Python | Exit `0` |
| [52](trajectory.json#L1168) | Pindah direktori → Jalankan Python | Exit `0` |
| [53](trajectory.json#L1191) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `1` |
| [54](trajectory.json#L1214) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [55](trajectory.json#L1237) | Pindah direktori → Jalankan Python | Exit `0` |
| [56](trajectory.json#L1260) | Pindah direktori → Jalankan Python | Exit `0` |
| [57](trajectory.json#L1283) | Pindah direktori → Jalankan Python | Exit `0` |
| [58](trajectory.json#L1306) | Pindah direktori → Baca teks | Exit `0` |
| [59](trajectory.json#L1329) | Pindah direktori → Baca teks | Exit `1` |
| [60](trajectory.json#L1352) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [61](trajectory.json#L1375) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [62](trajectory.json#L1398) | Pindah direktori → Jalankan Python | Exit `1` |
| [63](trajectory.json#L1421) | Pindah direktori → Jalankan Python | Exit `0` |
| [64](trajectory.json#L1444) | Pindah direktori → Jalankan Python | Exit `0` |
| [65](trajectory.json#L1467) | Pindah direktori → Jalankan Python | Exit `0` |
| [66](trajectory.json#L1490) | Pindah direktori → Baca teks | Exit `0` |
| [67](trajectory.json#L1513) | Pindah direktori → Jalankan Python | Exit `0` |
| [68](trajectory.json#L1536) | Tulis file | Respons tercatat |
| [69](trajectory.json#L1560) | Pindah direktori → Jalankan Python | Exit `1` |
| [70](trajectory.json#L1583) | Pindah direktori → Jalankan Python | Exit `0` |
| [71](trajectory.json#L1606) | Pindah direktori → Jalankan Python | Exit `0` |
| [72](trajectory.json#L1629) | Pindah direktori → Jalankan Python | Exit `0` |
| [73](trajectory.json#L1652) | Pindah direktori → Jalankan Python | Exit `0` |
| [74](trajectory.json#L1675) | Pindah direktori → Jalankan Python | Exit `1` |
| [75](trajectory.json#L1698) | Pindah direktori → Jalankan Python | Exit `0` |
| [76](trajectory.json#L1721) | Pindah direktori → Jalankan Python | Exit `0` |
| [77](trajectory.json#L1744) | Pindah direktori → Jalankan Python | Exit `1` |
| [78](trajectory.json#L1767) | Pindah direktori → Jalankan Python | Exit `0` |
| [79](trajectory.json#L1790) | Pindah direktori → Jalankan Python | Exit `0` |
| [80](trajectory.json#L1813) | Pindah direktori → Jalankan Python | Exit `1` |
| [81](trajectory.json#L1836) | Pindah direktori → Jalankan Python | Exit `0` |
| [82](trajectory.json#L1859) | Pindah direktori → Jalankan Python | Exit `0` |
| [83](trajectory.json#L1882) | Pindah direktori → Jalankan Python | Exit `1` |
| [84](trajectory.json#L1905) | Pindah direktori → Jalankan Python | Exit `0` |
| [85](trajectory.json#L1928) | Pindah direktori → Jalankan Python | Exit `0` |
| [86](trajectory.json#L1951) | Pindah direktori → Jalankan Python | Exit `0` |
| [87](trajectory.json#L1974) | Pindah direktori → Jalankan Python | Exit `0` |
| [88](trajectory.json#L1997) | Pindah direktori → Jalankan Python | Exit `0` |
| [89](trajectory.json#L2020) | Pindah direktori → Jalankan Python | Exit `0` |
| [90](trajectory.json#L2043) | Pindah direktori → Jalankan Python | Exit `0` |
| [91](trajectory.json#L2066) | Pindah direktori → Jalankan Python | Exit `0` |
| [92](trajectory.json#L2089) | Pindah direktori → Jalankan Python | Exit `0` |
| [93](trajectory.json#L2112) | Pindah direktori → Jalankan Python | Exit `0` |
| [94](trajectory.json#L2135) | Pindah direktori → Jalankan Python | Exit `0` |
| [95](trajectory.json#L2158) | Pindah direktori → Jalankan Python | Exit `1` |
| [96](trajectory.json#L2181) | Pindah direktori → Jalankan Python | Exit `0` |
| [97](trajectory.json#L2204) | Pindah direktori → Jalankan Python | Exit `0` |
| [98](trajectory.json#L2227) | Pindah direktori → Jalankan Python | Exit `0` |
| [99](trajectory.json#L2250) | Pindah direktori → Jalankan Python | Exit `0` |
| [100](trajectory.json#L2273) | Pindah direktori → Jalankan Python | Exit `0` |
| [101](trajectory.json#L2296) | Pindah direktori → Jalankan Python | Exit `1` |
| [102](trajectory.json#L2319) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [103](trajectory.json#L2342) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [104](trajectory.json#L2365) | Pindah direktori → Jalankan Python | Exit `0` |
| [105](trajectory.json#L2388) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Jalankan Python | Exit `0` |
| [106](trajectory.json#L2411) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [107](trajectory.json#L2434) | Pindah direktori → Baca teks | Exit `0` |
| [108](trajectory.json#L2457) | Pindah direktori → Baca teks | Exit `0` |
| [109](trajectory.json#L2480) | Pindah direktori → Jalankan Python | Exit `0` |
| [110](trajectory.json#L2503) | Pindah direktori → Jalankan Python | Exit `0` |
| [111](trajectory.json#L2526) | Pindah direktori → Jalankan Python | Exit `1` |
| [112](trajectory.json#L2549) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [113](trajectory.json#L2572) | Pindah direktori → Jalankan Python | Exit `0` |
| [114](trajectory.json#L2595) | Pindah direktori → Jalankan Python | Exit `0` |
| [115](trajectory.json#L2618) | Pindah direktori → Jalankan Python | Exit `0` |
| [116](trajectory.json#L2641) | Pindah direktori → Jalankan Python | Exit `0` |
| [117](trajectory.json#L2664) | Pindah direktori → Jalankan Python | Exit `0` |
| [118](trajectory.json#L2687) | Pindah direktori → Jalankan Python | Exit `0` |
| [119](trajectory.json#L2710) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [120](trajectory.json#L2733) | Pindah direktori → Jalankan Python | Exit `0` |
| [121](trajectory.json#L2756) | Pindah direktori → Jalankan Python | Exit `0` |
| [122](trajectory.json#L2779) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [123](trajectory.json#L2802) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [124](trajectory.json#L2825) | Pindah direktori → Jalankan Python | Exit `0` |
| [125](trajectory.json#L2848) | Pindah direktori → Jalankan Python | Exit `1` |
| [126](trajectory.json#L2871) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [127](trajectory.json#L2894) | Pindah direktori → Jalankan Python | Exit `0` |
| [128](trajectory.json#L2917) | Pindah direktori → Jalankan Python | Exit `0` |
| [129](trajectory.json#L2940) | Pindah direktori → Jalankan Python | Exit `0` |
| [130](trajectory.json#L2963) | Pindah direktori → Jalankan Python | Exit `0` |
| [131](trajectory.json#L2986) | Pindah direktori → Jalankan Python | Exit `0` |
| [132](trajectory.json#L3009) | Pindah direktori → Jalankan Python | Exit `0` |
| [133](trajectory.json#L3032) | Pindah direktori → Jalankan Python | Exit `0` |
| [134](trajectory.json#L3055) | Pindah direktori → Jalankan Python | Exit `0` |
| [135](trajectory.json#L3078) | Pindah direktori → Jalankan Python | Exit `0` |
| [136](trajectory.json#L3101) | Pindah direktori → Jalankan Python | Exit `0` |
| [137](trajectory.json#L3124) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [138](trajectory.json#L3147) | Pindah direktori → Jalankan Python | Exit `0` |
| [139](trajectory.json#L3170) | Pindah direktori → Jalankan Python | Exit `0` |
| [140](trajectory.json#L3193) | Pindah direktori → Jalankan Python | Exit `0` |
| [141](trajectory.json#L3216) | Pindah direktori → Jalankan Python → Cari dalam teks → Lihat daftar file | Exit `0` |
| [142](trajectory.json#L3239) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [143](trajectory.json#L3262) | Pindah direktori → Baca teks | Exit `0` |
| [144](trajectory.json#L3285) | Pindah direktori → Jalankan Python | Exit `0` |
| [145](trajectory.json#L3308) | Pindah direktori → Jalankan Python | Exit `0` |
| [146](trajectory.json#L3331) | Pindah direktori → Jalankan Python | Exit `0` |
| [147](trajectory.json#L3354) | Pindah direktori → Jalankan Python | Exit `0` |
| [148](trajectory.json#L3377) | Pindah direktori → Baca teks | Exit `0` |
| [149](trajectory.json#L3400) | Pindah direktori → Jalankan Python | Exit `0` |
| [150](trajectory.json#L3423) | Pindah direktori → Baca teks | Exit `0` |
| [151](trajectory.json#L3446) | Pindah direktori → Jalankan Python | Exit `0` |
| [152](trajectory.json#L3469) | Pindah direktori → Baca teks | Exit `1` |
| [153](trajectory.json#L3492) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [154](trajectory.json#L3515) | Pindah direktori → Jalankan Python | Exit `0` |
| [155](trajectory.json#L3538) | Pindah direktori → Jalankan Python | Exit `0` |
| [156](trajectory.json#L3561) | Pindah direktori → Jalankan Python | Exit `0` |
| [157](trajectory.json#L3584) | Pindah direktori → Jalankan Python | Exit `0` |
| [158](trajectory.json#L3607) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [159](trajectory.json#L3630) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [160](trajectory.json#L3653) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [161](trajectory.json#L3676) | Pindah direktori → Jalankan Python | Exit `0` |
| [162](trajectory.json#L3699) | Pindah direktori → Jalankan Python → Hitung ukuran atau baris → Baca awal file | Exit `0` |
| [163](trajectory.json#L3722) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [164](trajectory.json#L3745) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [165](trajectory.json#L3768) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [166](trajectory.json#L3791) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [167](trajectory.json#L3814) | Pindah direktori → Jalankan Python | Exit `0` |
| [168](trajectory.json#L3837) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [169](trajectory.json#L3860) | Pindah direktori → Jalankan Python | Exit `0` |
| [170](trajectory.json#L3883) | Pindah direktori → Jalankan Python | Exit `0` |
| [171](trajectory.json#L3906) | Pindah direktori → Jalankan Python | Exit `0` |
| [172](trajectory.json#L3929) | Pindah direktori → Jalankan Python | Exit `0` |
| [173](trajectory.json#L3952) | Pindah direktori → Baca akhir file | Exit `0` |
| [174](trajectory.json#L3975) | Pindah direktori → Jalankan Python | Exit `1` |
| [175](trajectory.json#L3998) | Pindah direktori → Jalankan Python | Exit `0` |
| [176](trajectory.json#L4021) | Pindah direktori → Jalankan Python | Exit `0` |
| [177](trajectory.json#L4044) | Pindah direktori → Jalankan Python | Exit `0` |
| [178](trajectory.json#L4067) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [179](trajectory.json#L4090) | Pindah direktori → Baca teks | Exit `1` |
| [180](trajectory.json#L4113) | Pindah direktori → Jalankan Python | Exit `0` |
| [181](trajectory.json#L4136) | Pindah direktori → Jalankan Python | Exit `0` |
| [182](trajectory.json#L4159) | Pindah direktori → Jalankan Python | Exit `0` |
| [183](trajectory.json#L4182) | Pindah direktori → Jalankan Python | Exit `0` |
| [184](trajectory.json#L4205) | Pindah direktori → Baca teks | Exit `0` |
| [185](trajectory.json#L4228) | Pindah direktori → Jalankan Python | Exit `0` |
| [186](trajectory.json#L4251) | Pindah direktori → Jalankan Python | Exit `0` |
| [187](trajectory.json#L4274) | Pindah direktori → Jalankan Python → Baca teks | Exit `1` |
| [188](trajectory.json#L4297) | Pindah direktori → Jalankan Python | Exit `0` |
| [189](trajectory.json#L4320) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [190](trajectory.json#L4343) | Pindah direktori → Baca teks → Baca awal file → Jalankan Python | Exit `0` |
| [191](trajectory.json#L4366) | Pindah direktori → Jalankan Python | Exit `0` |
| [192](trajectory.json#L4389) | Pindah direktori → Baca teks | Exit `0` |
| [193](trajectory.json#L4412) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [194](trajectory.json#L4435) | Pindah direktori → Baca teks | Exit `0` |
| [195](trajectory.json#L4458) | Pindah direktori → Cari dalam teks | Exit `0` |
| [196](trajectory.json#L4481) | Pindah direktori → Jalankan Python → Baca teks | Exit `1` |
| [197](trajectory.json#L4504) | Pindah direktori → Jalankan Python | Exit `0` |
| [198](trajectory.json#L4527) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [199](trajectory.json#L4550) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [200](trajectory.json#L4573) | Pindah direktori → Jalankan Python → Salin file → Cari dalam teks | Exit `0` |
| [201](trajectory.json#L4596) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [202](trajectory.json#L4619) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [203](trajectory.json#L4642) | Pindah direktori → Jalankan Python | Exit `0` |
| [204](trajectory.json#L4665) | Pindah direktori → Jalankan Python | Exit `0` |
| [205](trajectory.json#L4688) | Pindah direktori → Jalankan Python | Exit `0` |
| [206](trajectory.json#L4711) | Pindah direktori → Baca teks | Exit `1` |
| [207](trajectory.json#L4734) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [208](trajectory.json#L4757) | Pindah direktori → Baca teks | Exit `0` |
| [209](trajectory.json#L4780) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [210](trajectory.json#L4803) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python | Exit `0` |
| [211](trajectory.json#L4826) | Pindah direktori → Jalankan Python | Exit `0` |
| [212](trajectory.json#L4849) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [213](trajectory.json#L4872) | Pindah direktori → Buat folder → Hapus file → Jalankan Python | Exit `0` |
| [214](trajectory.json#L4895) | Pindah direktori → Baca teks → Baca awal file | Exit `0` |
| [215](trajectory.json#L4918) | Pindah direktori → Ambil atau olah teks → Lihat daftar file | Exit `0` |
| [216](trajectory.json#L4941) | Pindah direktori → Lihat daftar file → Baca awal file | Exit `0` |
| [217](trajectory.json#L4964) | Pindah direktori → Baca teks → Jalankan Python | Exit `0` |
| [218](trajectory.json#L4987) | Pindah direktori → Baca teks | Exit `0` |
| [219](trajectory.json#L5010) | Pindah direktori → Jalankan Python → Baca teks → Baca awal file → Lihat daftar file | Exit `0` |
| [220](trajectory.json#L5033) | Pindah direktori → Jalankan Python | Exit `0` |
| [221](trajectory.json#L5056) | Pindah direktori → Jalankan Python | Exit `0` |
| [222](trajectory.json#L5079) | Pindah direktori → Ambil atau olah teks → Baca akhir file | Exit `0` |
| [223](trajectory.json#L5102) | Pindah direktori → Jalankan Python | Exit `0` |
| [224](trajectory.json#L5125) | Pindah direktori → Jalankan Python | Exit `0` |
| [225](trajectory.json#L5148) | Pindah direktori → Jalankan Python | Exit `0` |
| [226](trajectory.json#L5171) | Pindah direktori → Jalankan Python | Exit `0` |
| [227](trajectory.json#L5194) | Pindah direktori → Jalankan Python | Exit `0` |
| [228](trajectory.json#L5217) | Pindah direktori → Lihat daftar file → Jalankan Python | Exit `0` |
| [229](trajectory.json#L5240) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [230](trajectory.json#L5263) | Pindah direktori → Jalankan Python | Exit `0` |
| [231](trajectory.json#L5286) | Pindah direktori → Jalankan Python | Exit `0` |
| [232](trajectory.json#L5309) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [233](trajectory.json#L5332) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [234](trajectory.json#L5355) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [235](trajectory.json#L5378) | Pindah direktori → Baca teks | Exit `0` |
| [236](trajectory.json#L5401) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [237](trajectory.json#L5424) | Pindah direktori → Baca teks | Exit `0` |
| [238](trajectory.json#L5447) | Pindah direktori → Jalankan Python | Exit `0` |
| [239](trajectory.json#L5470) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [240](trajectory.json#L5493) | Pindah direktori → Jalankan Python | Exit `0` |
| [241](trajectory.json#L5516) | Pindah direktori → Jalankan Python | Exit `0` |
| [242](trajectory.json#L5539) | Pindah direktori → Baca teks → Ambil atau olah teks → Baca awal file | Exit `0` |
| [243](trajectory.json#L5562) | Pindah direktori → Jalankan Python | Exit `0` |
| [244](trajectory.json#L5585) | Pindah direktori → Jalankan Python | Exit `0` |
| [245](trajectory.json#L5608) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [246](trajectory.json#L5631) | Pindah direktori → Baca teks | Exit `1` |
| [247](trajectory.json#L5654) | Pindah direktori | Exit `0` |
| [248](trajectory.json#L5677) | Pindah direktori → Baca teks → Baca akhir file | Exit `0` |
| [249](trajectory.json#L5700) | Pindah direktori | Exit `0` |
| [250](trajectory.json#L5723) | Pindah direktori → Baca teks | Exit `1` |
| [251](trajectory.json#L5746) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [252](trajectory.json#L5769) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [253](trajectory.json#L5792) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [254](trajectory.json#L5815) | Pindah direktori → Jalankan Python | Exit `0` |
| [255](trajectory.json#L5838) | Pindah direktori → Jalankan Python | Exit `0` |
| [256](trajectory.json#L5861) | Pindah direktori → Jalankan Python | Exit `0` |
| [257](trajectory.json#L5884) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [258](trajectory.json#L5907) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [259](trajectory.json#L5930) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [260](trajectory.json#L5953) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [261](trajectory.json#L5976) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [262](trajectory.json#L5999) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [263](trajectory.json#L6022) | Pindah direktori → Jalankan Python | Exit `0` |
| [264](trajectory.json#L6045) | Pindah direktori → Jalankan Python | Exit `0` |
| [265](trajectory.json#L6068) | Pindah direktori | Exit `0` |
| [266](trajectory.json#L6091) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [267](trajectory.json#L6114) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [268](trajectory.json#L6137) | Pindah direktori → Jalankan Python | Exit `0` |
| [269](trajectory.json#L6160) | Pindah direktori → Baca teks → Baca awal file | Exit `0` |
| [270](trajectory.json#L6183) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [271](trajectory.json#L6206) | Pindah direktori → Jalankan Python | Exit `0` |
| [272](trajectory.json#L6229) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [273](trajectory.json#L6252) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [274](trajectory.json#L6275) | Pindah direktori → Ambil atau olah teks → Baca teks | Exit `0` |
| [275](trajectory.json#L6298) | Pindah direktori | Exit `0` |
| [276](trajectory.json#L6321) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [277](trajectory.json#L6344) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [278](trajectory.json#L6367) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [279](trajectory.json#L6390) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [280](trajectory.json#L6413) | Pindah direktori → Baca akhir file | Exit `0` |
| [281](trajectory.json#L6436) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [282](trajectory.json#L6459) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [283](trajectory.json#L6482) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [284](trajectory.json#L6505) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [285](trajectory.json#L6528) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [286](trajectory.json#L6551) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [287](trajectory.json#L6574) | Pindah direktori → Baca akhir file | Exit `0` |
| [288](trajectory.json#L6597) | Pindah direktori → Baca akhir file | Exit `0` |
| [289](trajectory.json#L6620) | Pindah direktori → Jalankan Python | Exit `0` |
| [290](trajectory.json#L6643) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [291](trajectory.json#L6666) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [292](trajectory.json#L6689) | Pindah direktori → Jalankan Python | Exit `0` |
| [293](trajectory.json#L6712) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [294](trajectory.json#L6735) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [295](trajectory.json#L6758) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [296](trajectory.json#L6781) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [297](trajectory.json#L6804) | Pindah direktori → Jalankan Python | Exit `0` |
| [298](trajectory.json#L6827) | Pindah direktori → Jalankan Python → Ambil atau olah teks | Exit `0` |
| [299](trajectory.json#L6850) | Pindah direktori → Jalankan Python | Exit `0` |
| [300](trajectory.json#L6873) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [301](trajectory.json#L6896) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [302](trajectory.json#L6919) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [303](trajectory.json#L6942) | Pindah direktori → Jalankan Python | Exit `0` |
| [304](trajectory.json#L6965) | Pindah direktori → Jalankan Python | Exit `0` |
| [305](trajectory.json#L6988) | Pindah direktori → Cari dalam teks | Exit `0` |
| [306](trajectory.json#L7011) | Pindah direktori → Jalankan Python | Exit `0` |
| [307](trajectory.json#L7034) | Pindah direktori → Lihat daftar file → Baca awal file → Baca teks | Exit `0` |
| [308](trajectory.json#L7057) | Pindah direktori → Jalankan Python | Exit `0` |
| [309](trajectory.json#L7080) | Pindah direktori → Jalankan Python | Exit `0` |
| [310](trajectory.json#L7103) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [311](trajectory.json#L7126) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [312](trajectory.json#L7149) | Pindah direktori → Jalankan Python | Exit `0` |
| [313](trajectory.json#L7172) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [314](trajectory.json#L7195) | Pindah direktori → Jalankan Python | Exit `0` |
| [315](trajectory.json#L7218) | Pindah direktori → Jalankan Python | Exit `0` |
| [316](trajectory.json#L7241) | Pindah direktori → Jalankan Python | Exit `0` |
| [317](trajectory.json#L7264) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [318](trajectory.json#L7287) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [319](trajectory.json#L7310) | Pindah direktori → Jalankan Python | Exit `0` |
| [320](trajectory.json#L7333) | Pindah direktori → Jalankan Python | Exit `0` |
| [321](trajectory.json#L7356) | Pindah direktori → Jalankan Python | Exit `0` |
| [322](trajectory.json#L7379) | Pindah direktori → Jalankan Python → Baca teks → Baca awal file → Olah teks → Urutkan data | Exit `0` |
| [323](trajectory.json#L7402) | Pindah direktori → Jalankan Python | Exit `0` |
| [324](trajectory.json#L7425) | Pindah direktori → Jalankan Python | Exit `0` |
| [325](trajectory.json#L7448) | Pindah direktori → Baca akhir file | Exit `0` |
| [326](trajectory.json#L7471) | Pindah direktori → Jalankan Python | Exit `0` |
| [327](trajectory.json#L7494) | Pindah direktori → Baca akhir file | Exit `0` |
| [328](trajectory.json#L7517) | Pindah direktori → Jalankan Python | Exit `0` |
| [329](trajectory.json#L7540) | Pindah direktori → Jalankan Python | Exit `0` |
| [330](trajectory.json#L7563) | Pindah direktori → Jalankan Python | Exit `0` |
| [331](trajectory.json#L7586) | Pindah direktori → Jalankan Python | Exit `0` |
| [332](trajectory.json#L7609) | Pindah direktori → Jalankan Python | Exit `0` |
| [333](trajectory.json#L7632) | Pindah direktori → Jalankan Python | Exit `0` |
| [334](trajectory.json#L7655) | Pindah direktori → Jalankan Python → Lihat daftar file | Exit `0` |
| [335](trajectory.json#L7678) | Pindah direktori → Jalankan Python | Exit `0` |
| [336](trajectory.json#L7701) | Pindah direktori → Jalankan Python | Exit `0` |
| [337](trajectory.json#L7724) | Pindah direktori → Jalankan Python | Exit `0` |
| [338](trajectory.json#L7747) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [339](trajectory.json#L7770) | Pindah direktori → Jalankan Python | Exit `0` |
| [340](trajectory.json#L7793) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [341](trajectory.json#L7816) | Pindah direktori → Cari dalam teks | Exit `0` |
| [342](trajectory.json#L7839) | Pindah direktori → Jalankan Python | Exit `0` |
| [343](trajectory.json#L7862) | Pindah direktori → Jalankan Python | Exit `0` |
| [344](trajectory.json#L7885) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [345](trajectory.json#L7908) | Pindah direktori → Jalankan Python | Exit `0` |
| [346](trajectory.json#L7931) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [347](trajectory.json#L7954) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [348](trajectory.json#L7977) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [349](trajectory.json#L8000) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [350](trajectory.json#L8023) | Pindah direktori → Jalankan Python | Exit `0` |
| [351](trajectory.json#L8046) | Pindah direktori → Jalankan Python | Exit `1` |
| [352](trajectory.json#L8069) | Pindah direktori → Jalankan Python | Exit `0` |
| [353](trajectory.json#L8092) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [354](trajectory.json#L8115) | Pindah direktori → Cari dalam teks → Urutkan data | Exit `0` |
| [355](trajectory.json#L8138) | Pindah direktori → Cari dalam teks → Baca awal file → Baca akhir file | Exit `0` |
| [356](trajectory.json#L8161) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [357](trajectory.json#L8184) | Pindah direktori → Cari dalam teks | Exit `0` |
| [358](trajectory.json#L8207) | Pindah direktori → Jalankan Python | Exit `0` |
| [359](trajectory.json#L8230) | Pindah direktori → Jalankan Python → Baca awal file | Exit `0` |
| [360](trajectory.json#L8253) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [361](trajectory.json#L8276) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [362](trajectory.json#L8299) | Pindah direktori → Jalankan Python | Exit `0` |
| [363](trajectory.json#L8322) | Pindah direktori → Baca akhir file | Exit `0` |
| [364](trajectory.json#L8345) | Pindah direktori | Exit `0` |
| [365](trajectory.json#L8368) | Pindah direktori | Exit `0` |
| [366](trajectory.json#L8391) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [367](trajectory.json#L8414) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [368](trajectory.json#L8437) | Pindah direktori → Cari dalam teks | Exit `0` |
| [369](trajectory.json#L8460) | Pindah direktori → Jalankan Python | Exit `0` |
| [370](trajectory.json#L8483) | Pindah direktori | Exit `0` |
| [371](trajectory.json#L8506) | Pindah direktori → Cari dalam teks | Exit `0` |
| [372](trajectory.json#L8529) | Pindah direktori → Jalankan Python | Exit `0` |
| [373](trajectory.json#L8552) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [374](trajectory.json#L8575) | Pindah direktori → Jalankan Python → Baca teks | Exit `0` |
| [375](trajectory.json#L8598) | Pindah direktori → Baca akhir file | Exit `0` |
| [376](trajectory.json#L8621) | Pindah direktori → Baca akhir file | Exit `0` |
| [377](trajectory.json#L8644) | Pindah direktori → Jalankan Python | Exit `0` |
| [378](trajectory.json#L8667) | Pindah direktori → Cari dalam teks | Exit `0` |
| [379](trajectory.json#L8690) | Pindah direktori → Jalankan Python | Exit `0` |
| [380](trajectory.json#L8713) | Pindah direktori | Exit `0` |
| [381](trajectory.json#L8736) | Pindah direktori | Exit `1` |
| [382](trajectory.json#L8759) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [383](trajectory.json#L8782) | Pindah direktori | Exit `0` |
| [384](trajectory.json#L8805) | Pindah direktori → Jalankan Python | Exit `1` |
| [385](trajectory.json#L8828) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [386](trajectory.json#L8851) | Pindah direktori → Jalankan Python | Exit `0` |
| [387](trajectory.json#L8874) | Pindah direktori | Exit `0` |
| [388](trajectory.json#L8897) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [389](trajectory.json#L8920) | Pindah direktori → Cari dalam teks | Exit `0` |
| [390](trajectory.json#L8943) | Pindah direktori | Exit `0` |
| [391](trajectory.json#L8966) | Pindah direktori → Jalankan Python | Exit `1` |
| [392](trajectory.json#L8989) | Pindah direktori | Exit `1` |
| [393](trajectory.json#L9012) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [394](trajectory.json#L9035) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [395](trajectory.json#L9058) | Pindah direktori | Exit `0` |
| [396](trajectory.json#L9081) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [397](trajectory.json#L9104) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [398](trajectory.json#L9127) | Pindah direktori | Exit `0` |
| [399](trajectory.json#L9150) | Pindah direktori | Exit `0` |
| [400](trajectory.json#L9173) | Pindah direktori | Exit `0` |
| [401](trajectory.json#L9196) | Pindah direktori | Exit `0` |
| [402](trajectory.json#L9219) | Pindah direktori | Exit `0` |
| [403](trajectory.json#L9242) | Pindah direktori | Exit `0` |
| [404](trajectory.json#L9265) | Pindah direktori | Exit `0` |
| [405](trajectory.json#L9288) | Pindah direktori → Cari dalam teks → Ambil atau olah teks | Exit `0` |
| [406](trajectory.json#L9311) | Pindah direktori | Exit `0` |
| [407](trajectory.json#L9334) | Pindah direktori | Exit `0` |
| [408](trajectory.json#L9357) | Pindah direktori | Exit `0` |
| [409](trajectory.json#L9380) | Pindah direktori | Exit `0` |
| [410](trajectory.json#L9403) | Pindah direktori | Exit `0` |
| [411](trajectory.json#L9426) | Pindah direktori | Exit `0` |
| [412](trajectory.json#L9449) | Pindah direktori → Jalankan Python | Exit `0` |
| [413](trajectory.json#L9472) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [414](trajectory.json#L9495) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [415](trajectory.json#L9518) | Pindah direktori | Exit `0` |
| [416](trajectory.json#L9541) | Pindah direktori | Exit `0` |
| [417](trajectory.json#L9564) | Pindah direktori | Exit `0` |
| [418](trajectory.json#L9587) | Pindah direktori → Baca teks | Exit `0` |
| [419](trajectory.json#L9610) | Pindah direktori → Cari dalam teks | Exit `0` |
| [420](trajectory.json#L9633) | Pindah direktori | Exit `0` |
| [421](trajectory.json#L9656) | Pindah direktori | Exit `0` |
| [422](trajectory.json#L9679) | Pindah direktori | Exit `0` |
| [423](trajectory.json#L9702) | Pindah direktori | Exit `0` |
| [424](trajectory.json#L9725) | Pindah direktori | Exit `0` |
| [425](trajectory.json#L9748) | Pindah direktori | Exit `0` |
| [426](trajectory.json#L9771) | Pindah direktori → Cari dalam teks | Exit `0` |
| [427](trajectory.json#L9794) | Pindah direktori | Exit `0` |
| [428](trajectory.json#L9817) | Pindah direktori | Exit `0` |
| [429](trajectory.json#L9840) | Pindah direktori | Exit `0` |
| [430](trajectory.json#L9863) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [431](trajectory.json#L9886) | Pindah direktori → Jalankan Python | Exit `0` |
| [432](trajectory.json#L9909) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [433](trajectory.json#L9932) | Pindah direktori → Jalankan Python | Exit `0` |
| [434](trajectory.json#L9955) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [435](trajectory.json#L9978) | Pindah direktori | Exit `0` |
| [436](trajectory.json#L10001) | Pindah direktori | Exit `0` |
| [437](trajectory.json#L10024) | Pindah direktori | Exit `0` |
| [438](trajectory.json#L10047) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [439](trajectory.json#L10070) | Pindah direktori | Exit `0` |
| [440](trajectory.json#L10093) | Pindah direktori → Ambil atau olah teks → Cari dalam teks → Baca awal file | Exit `0` |
| [441](trajectory.json#L10116) | Pindah direktori → Cari dalam teks → Baca awal file → Baca akhir file | Exit `0` |
| [442](trajectory.json#L10139) | Pindah direktori → Cari dalam teks | Exit `0` |
| [443](trajectory.json#L10162) | Pindah direktori → Jalankan Python | Exit `0` |
| [444](trajectory.json#L10185) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [445](trajectory.json#L10208) | Pindah direktori → Jalankan Python | Exit `0` |
| [446](trajectory.json#L10231) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [447](trajectory.json#L10254) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [448](trajectory.json#L10277) | Pindah direktori → Jalankan Python | Exit `0` |
| [449](trajectory.json#L10300) | Pindah direktori | Exit `0` |
| [450](trajectory.json#L10323) | Pindah direktori → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [451](trajectory.json#L10346) | Pindah direktori → Jalankan Python | Exit `0` |
| [452](trajectory.json#L10369) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [453](trajectory.json#L10392) | Pindah direktori → Jalankan Python | Exit `1` |
| [454](trajectory.json#L10415) | Pindah direktori → Jalankan Python | Exit `1` |
| [455](trajectory.json#L10438) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [456](trajectory.json#L10461) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [457](trajectory.json#L10484) | Pindah direktori | Exit `0` |
| [458](trajectory.json#L10507) | Pindah direktori → Jalankan Python | Exit `0` |
| [459](trajectory.json#L10530) | Pindah direktori → Jalankan Python | Exit `0` |
| [460](trajectory.json#L10553) | Pindah direktori → Baca teks | Exit `0` |
| [461](trajectory.json#L10576) | Pindah direktori → Ambil atau olah teks → Baca teks → Baca akhir file | Exit `0` |
| [462](trajectory.json#L10599) | Pindah direktori → Baca teks | Exit `0` |
| [463](trajectory.json#L10622) | Pindah direktori → Baca teks | Exit `0` |
| [464](trajectory.json#L10645) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [465](trajectory.json#L10668) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [466](trajectory.json#L10691) | Pindah direktori → Jalankan Python | Exit `0` |
| [467](trajectory.json#L10714) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [468](trajectory.json#L10737) | Pindah direktori → Jalankan Python | Exit `0` |
| [469](trajectory.json#L10760) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [470](trajectory.json#L10783) | Pindah direktori → Jalankan Python | Exit `0` |
| [471](trajectory.json#L10806) | Pindah direktori → Jalankan Python → Baca akhir file | Exit `0` |
| [472](trajectory.json#L10829) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [473](trajectory.json#L10852) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [474](trajectory.json#L10875) | Pindah direktori | Exit `0` |
| [475](trajectory.json#L10898) | Pindah direktori | Exit `0` |
| [476](trajectory.json#L10921) | Pindah direktori | Exit `0` |
| [477](trajectory.json#L10944) | Pindah direktori | Exit `0` |
| [478](trajectory.json#L10967) | Pindah direktori → Baca akhir file | Exit `0` |
| [479](trajectory.json#L10990) | Pindah direktori → Jalankan Python → Cari dalam teks | Exit `0` |
| [480](trajectory.json#L11013) | Pindah direktori → Jalankan Python | Exit `0` |
| [481](trajectory.json#L11036) | Pindah direktori → Baca akhir file | Exit `0` |
| [482](trajectory.json#L11059) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [483](trajectory.json#L11082) | Pindah direktori → Baca akhir file | Exit `0` |
| [484](trajectory.json#L11105) | Pindah direktori | Exit `1` |
| [485](trajectory.json#L11128) | Pindah direktori → Jalankan Python | Exit `0` |
| [486](trajectory.json#L11151) | Pindah direktori → Jalankan Python | Exit `1` |
| [487](trajectory.json#L11174) | Pindah direktori → Jalankan Python | Exit `0` |
| [488](trajectory.json#L11197) | Pindah direktori → Jalankan Python | Exit `0` |
| [489](trajectory.json#L11220) | Pindah direktori → Jalankan Python | Exit `1` |
| [490](trajectory.json#L11243) | Pindah direktori → Jalankan Python | Exit `0` |
| [491](trajectory.json#L11266) | Pindah direktori → Jalankan Python | Exit `1` |
| [492](trajectory.json#L11289) | Pindah direktori → Jalankan Python | Exit `1` |
| [493](trajectory.json#L11312) | Pindah direktori → Jalankan Python | Exit `0` |
| [494](trajectory.json#L11335) | Pindah direktori → Jalankan Python | Exit `1` |
| [495](trajectory.json#L11358) | Pindah direktori → Jalankan Python | Exit `0` |
| [496](trajectory.json#L11381) | Pindah direktori → Cari dalam teks | Exit `0` |
| [497](trajectory.json#L11404) | Pindah direktori → Jalankan Python | Exit `1` |
| [498](trajectory.json#L11427) | Pindah direktori → Jalankan Python | Exit `1` |
| [499](trajectory.json#L11450) | Pindah direktori → Jalankan Python | Exit `0` |
| [500](trajectory.json#L11473) | Pindah direktori → Jalankan Python | Exit `1` |
| [501](trajectory.json#L11496) | Pindah direktori → Jalankan Python | Exit `0` |
| [502](trajectory.json#L11519) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [503](trajectory.json#L11542) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [504](trajectory.json#L11565) | Pindah direktori → Jalankan Python | Exit `1` |
| [505](trajectory.json#L11588) | Pindah direktori → Jalankan Python | Exit `1` |
| [506](trajectory.json#L11611) | Pindah direktori → Jalankan Python | Exit `1` |
| [507](trajectory.json#L11634) | Pindah direktori → Cari dalam teks → Baca awal file → Ambil atau olah teks | Exit `0` |
| [508](trajectory.json#L11657) | Pindah direktori → Jalankan Python | Exit `0` |
| [509](trajectory.json#L11680) | Pindah direktori | Exit `0` |
| [510](trajectory.json#L11703) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [511](trajectory.json#L11726) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [512](trajectory.json#L11749) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [513](trajectory.json#L11772) | Pindah direktori → Ambil atau olah teks → Cari dalam teks | Exit `0` |
| [514](trajectory.json#L11795) | Pindah direktori | Exit `1` |
| [515](trajectory.json#L11818) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [516](trajectory.json#L11841) | Pindah direktori | Exit `0` |
| [517](trajectory.json#L11864) | Pindah direktori | Exit `0` |
| [518](trajectory.json#L11887) | Pindah direktori | Exit `0` |
| [519](trajectory.json#L11910) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [520](trajectory.json#L11933) | Pindah direktori | Exit `0` |
| [521](trajectory.json#L11956) | Pindah direktori | Exit `1` |
| [522](trajectory.json#L11979) | Pindah direktori → Cari dalam teks → Baca awal file | Exit `0` |
| [523](trajectory.json#L12002) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [524](trajectory.json#L12025) | Pindah direktori → Cari dalam teks → Baca awal file → Jalankan Python → Baca akhir file | Exit `0` |
| [525](trajectory.json#L12048) | Pindah direktori → Lihat daftar file → Jalankan Python → Cari dalam teks → Baca awal file | Exit `0` |
| [526](trajectory.json#L12071) | Pindah direktori | Exit `0` |
| [527](trajectory.json#L12094) | Pindah direktori | Exit `0` |
| [528](trajectory.json#L12117) | Pindah direktori → Cari dalam teks | Exit `0` |
| [529](trajectory.json#L12140) | Pindah direktori | Exit `0` |
| [530](trajectory.json#L12163) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [531](trajectory.json#L12186) | Pindah direktori | Exit `1` |
| [532](trajectory.json#L12209) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [533](trajectory.json#L12232) | Pindah direktori → Ambil atau olah teks → Jalankan Python | Exit `0` |
| [534](trajectory.json#L12255) | Pindah direktori | Exit `0` |
| [535](trajectory.json#L12278) | Pindah direktori | Exit `0` |
| [536](trajectory.json#L12301) | Pindah direktori | Exit `0` |
| [537](trajectory.json#L12324) | Pindah direktori | Exit `0` |
| [538](trajectory.json#L12347) | Pindah direktori | Exit `0` |
| [539](trajectory.json#L12370) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [540](trajectory.json#L12393) | Pindah direktori | Exit `0` |
| [541](trajectory.json#L12416) | Pindah direktori | Exit `0` |
| [542](trajectory.json#L12439) | Pindah direktori | Exit `0` |
| [543](trajectory.json#L12462) | Pindah direktori | Exit `0` |
| [544](trajectory.json#L12485) | Pindah direktori | Exit `0` |
| [545](trajectory.json#L12508) | Pindah direktori | Exit `0` |
| [546](trajectory.json#L12531) | Pindah direktori | Exit `0` |
| [547](trajectory.json#L12554) | Pindah direktori | Exit `1` |
| [548](trajectory.json#L12577) | Pindah direktori | Exit `0` |
| [549](trajectory.json#L12600) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [550](trajectory.json#L12623) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [551](trajectory.json#L12646) | Pindah direktori | Exit `0` |
| [552](trajectory.json#L12669) | Pindah direktori | Exit `0` |
| [553](trajectory.json#L12692) | Pindah direktori | Exit `0` |
| [554](trajectory.json#L12715) | Pindah direktori → Ambil atau olah teks | Exit `0` |
| [555](trajectory.json#L12738) | Pindah direktori → Cari dalam teks | Exit `0` |
| [556](trajectory.json#L12761) | Pindah direktori | Exit `0` |
| [557](trajectory.json#L12784) | Pindah direktori | Exit `1` |
| [558](trajectory.json#L12807) | Pindah direktori | Exit `0` |
| [559](trajectory.json#L12830) | Pindah direktori | Exit `0` |
| [560](trajectory.json#L12853) | Pindah direktori | Exit `0` |
| [561](trajectory.json#L12876) | Pindah direktori | Exit `0` |
| [562](trajectory.json#L12899) | Pindah direktori | Exit `0` |
| [563](trajectory.json#L12922) | Pindah direktori → Cek ukuran file | Exit `0` |
| [564](trajectory.json#L12945) | Pindah direktori | Exit `0` |
| [565](trajectory.json#L12968) | Pindah direktori → Baca teks | Exit `0` |
| [566](trajectory.json#L12991) | Kirim jawaban akhir | [Buka final message](final_message.md) |
