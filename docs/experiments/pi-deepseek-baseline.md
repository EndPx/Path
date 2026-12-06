# Baseline lokal Pi + DeepSeek V4.1 Flash 1017

Snapshot 2026-12-06, 07:01 WIB. **29 dari 29** task punya skor valid.

Starter Pi memakai DeepSeek V4.1 Flash 1017 MaaS di GCP. Klik nama task untuk membuka deliverable dan final message. Kolom Trajectory membuka JSON berformat ATIF yang mempertahankan langkah, argumen tool yang dapat dibagikan, dan contoh respons perhitungan. Prompt, isi data proyek, dan keluaran tool yang belum dapat dipisahkan dari input disaring.

Untuk mencocokkan langkah di trajectory dengan brief, buka Instruction dan Project files pada tabel Notion. Input resmi tersedia setelah meminta akses ke [dataset PLE di Hugging Face](https://huggingface.co/datasets/google/physical-engineerings-last-exam).

File evaluator untuk backfeed-energization-reply dan permission-to-operate-memo ditahan karena paketnya memuat salinan input proyek.

| No. | Public task | Metode grading | Judge aktual | Skor | Trajectory |
|---:|---|---|---|---:|---|
| 1 | [data-hall-mep-routing](pi-deepseek-baseline/data-hall-mep-routing/) | Checks | Tidak berlaku | 0,00% | [JSON](pi-deepseek-baseline/data-hall-mep-routing/trajectory.json) |
| 2 | [fire-test-validation-memo](pi-deepseek-baseline/fire-test-validation-memo/) | Rubric | Gemma 4 26B A4B IT | 98,08% | [JSON](pi-deepseek-baseline/fire-test-validation-memo/trajectory.json) |
| 3 | [data-hall-mep-routing-offset](pi-deepseek-baseline/data-hall-mep-routing-offset/) | Checks | Tidak berlaku | 0,00% | [JSON](pi-deepseek-baseline/data-hall-mep-routing-offset/trajectory.json) |
| 4 | [eor-review-corrections](pi-deepseek-baseline/eor-review-corrections/) | Checks + Judge | Tidak dipanggil | 0,00% | [JSON](pi-deepseek-baseline/eor-review-corrections/trajectory.json) |
| 5 | [foundation-strategy](pi-deepseek-baseline/foundation-strategy/) | Checks + Judge | Gemma 4 26B A4B IT | 23,12% | [JSON](pi-deepseek-baseline/foundation-strategy/trajectory.json) |
| 6 | [landscape-sheet-revision](pi-deepseek-baseline/landscape-sheet-revision/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/landscape-sheet-revision/trajectory.json) |
| 7 | [data-center-site-model](pi-deepseek-baseline/data-center-site-model/) | Checks | Tidak berlaku | 0,00% | [JSON](pi-deepseek-baseline/data-center-site-model/trajectory.json) |
| 8 | [engineers-estimate-check](pi-deepseek-baseline/engineers-estimate-check/) | Rubric | Gemma 4 26B A4B IT | 8,70% | [JSON](pi-deepseek-baseline/engineers-estimate-check/trajectory.json) |
| 9 | [footing-settlement-verification](pi-deepseek-baseline/footing-settlement-verification/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/footing-settlement-verification/trajectory.json) |
| 10 | [solar-supplemental-review](pi-deepseek-baseline/solar-supplemental-review/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/solar-supplemental-review/trajectory.json) |
| 11 | [solar-witness-test-package](pi-deepseek-baseline/solar-witness-test-package/) | Rubric | Gemma 4 26B A4B IT | 65,67% | [JSON](pi-deepseek-baseline/solar-witness-test-package/trajectory.json) |
| 12 | [frame-extension-method](pi-deepseek-baseline/frame-extension-method/) | Checks | Tidak berlaku | 28,04% | [JSON](pi-deepseek-baseline/frame-extension-method/trajectory.json) |
| 13 | [fire-solve-convergence](pi-deepseek-baseline/fire-solve-convergence/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/fire-solve-convergence/trajectory.json) |
| 14 | [les-mesh-resolution](pi-deepseek-baseline/les-mesh-resolution/) | Rubric | Gemma 4 26B A4B IT | 12,20% | [JSON](pi-deepseek-baseline/les-mesh-resolution/trajectory.json) |
| 15 | [mv-conveyance-study](pi-deepseek-baseline/mv-conveyance-study/) | Checks | Tidak berlaku | 26,12% | [JSON](pi-deepseek-baseline/mv-conveyance-study/trajectory.json) |
| 16 | [data-hall-device-takeoff](pi-deepseek-baseline/data-hall-device-takeoff/) | Checks | Tidak berlaku | 0,00% | [JSON](pi-deepseek-baseline/data-hall-device-takeoff/trajectory.json) |
| 17 | [division-26-specifications](pi-deepseek-baseline/division-26-specifications/) | Checks | Tidak berlaku | 12,34% | [JSON](pi-deepseek-baseline/division-26-specifications/trajectory.json) |
| 18 | [heat-rejection-life-cycle-cost](pi-deepseek-baseline/heat-rejection-life-cycle-cost/) | Checks | Tidak berlaku | 27,14% | [JSON](pi-deepseek-baseline/heat-rejection-life-cycle-cost/trajectory.json) |
| 19 | [cooling-water-flush-plan](pi-deepseek-baseline/cooling-water-flush-plan/) | Checks | Tidak berlaku | 15,83% | [JSON](pi-deepseek-baseline/cooling-water-flush-plan/trajectory.json) |
| 20 | [wind-diaphragm-shear](pi-deepseek-baseline/wind-diaphragm-shear/) | Checks | Tidak berlaku | 10,48% | [JSON](pi-deepseek-baseline/wind-diaphragm-shear/trajectory.json) |
| 21 | [seismic-diaphragm-shear](pi-deepseek-baseline/seismic-diaphragm-shear/) | Checks | Tidak berlaku | 18,49% | [JSON](pi-deepseek-baseline/seismic-diaphragm-shear/trajectory.json) |
| 22 | [roof-deck-design](pi-deepseek-baseline/roof-deck-design/) | Checks | Tidak berlaku | 7,14% | [JSON](pi-deepseek-baseline/roof-deck-design/trajectory.json) |
| 23 | [fill-compaction-acceptance](pi-deepseek-baseline/fill-compaction-acceptance/) | Rubric | Gemma 4 26B A4B IT | 90,74% | [JSON](pi-deepseek-baseline/fill-compaction-acceptance/trajectory.json) |
| 24 | [shoring-design-verification](pi-deepseek-baseline/shoring-design-verification/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/shoring-design-verification/trajectory.json) |
| 25 | [emergency-spillway-check](pi-deepseek-baseline/emergency-spillway-check/) | Rubric | Gemma 4 26B A4B IT | 70,27% | [JSON](pi-deepseek-baseline/emergency-spillway-check/trajectory.json) |
| 26 | [pre-application-capacity-response](pi-deepseek-baseline/pre-application-capacity-response/) | Rubric | Gemma 4 26B A4B IT | 100,00% | [JSON](pi-deepseek-baseline/pre-application-capacity-response/trajectory.json) |
| 27 | [permission-to-operate-memo](pi-deepseek-baseline/permission-to-operate-memo/) | Rubric | Gemma 4 26B A4B IT | 15,91% | [JSON](pi-deepseek-baseline/permission-to-operate-memo/trajectory.json) |
| 28 | [backfeed-energization-reply](pi-deepseek-baseline/backfeed-energization-reply/) | Rubric | Gemma 4 26B A4B IT | 16,39% | [JSON](pi-deepseek-baseline/backfeed-energization-reply/trajectory.json) |
| 29 | [lv-cable-sizing](pi-deepseek-baseline/lv-cable-sizing/) | Checks + Judge | Tidak dipanggil | 0,00% | [JSON](pi-deepseek-baseline/lv-cable-sizing/trajectory.json) |
