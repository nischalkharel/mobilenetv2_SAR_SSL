# Where crop placement helps: every test split into situations

Made by `CropPlacement/analysis/situations.py`. Label amount shown: 1 % (all three are in situations.json).
Each cell: score with random crops (plain DINO) -> score with the finder, then in how many repeats the finder scored higher.
Score = share of the group's test pictures classified right (detection: average precision). Mean of the repeats both have.
The results page scores the two chip tests by the average over object types, so their 'All test pictures' line can differ a little from the page.

## Test: ATRNet-STAR. SSL on SARDet-100K

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 29284 | 23.3 -> 26.1 (3/3) | 23.3 -> 25.8 (3/3) | 23.3 -> 23.4 (2/3) |
| Vehicle size (share of the chip) | small (up to 10 %) | 9780 | 17.2 -> 20.1 (3/3) | 17.2 -> 19.6 (3/3) | 17.2 -> 18.3 (3/3) |
| Vehicle size (share of the chip) | medium (10 to 17 %) | 9785 | 18.9 -> 21.1 (3/3) | 18.9 -> 21.0 (3/3) | 18.9 -> 18.7 (1/3) |
| Vehicle size (share of the chip) | large (over 17 %) | 9719 | 33.7 -> 37.2 (3/3) | 33.7 -> 36.8 (3/3) | 33.7 -> 33.3 (1/3) |
| Background scene | bare_soil | 1256 | 25.9 -> 29.2 (3/3) | 25.9 -> 28.0 (2/3) | 25.9 -> 26.0 (1/3) |
| Background scene | factory | 9564 | 23.9 -> 26.9 (3/3) | 23.9 -> 26.3 (3/3) | 23.9 -> 24.1 (2/3) |
| Background scene | sandstone | 4581 | 19.3 -> 22.4 (3/3) | 19.3 -> 22.1 (3/3) | 19.3 -> 19.4 (2/3) |
| Background scene | urban | 12665 | 24.4 -> 27.1 (3/3) | 24.4 -> 27.0 (3/3) | 24.4 -> 24.5 (1/3) |
| Background scene | woodland | 1218 | 19.0 -> 20.3 (2/3) | 19.0 -> 21.0 (2/3) | 19.0 -> 19.0 (1/3) |
| Radar band | KU | 8234 | 23.1 -> 25.6 (3/3) | 23.1 -> 25.4 (3/3) | 23.1 -> 23.2 (2/3) |
| Radar band | X | 21050 | 23.3 -> 26.3 (3/3) | 23.3 -> 26.0 (3/3) | 23.3 -> 23.5 (1/3) |
| Polarization | HH | 7260 | 22.7 -> 25.6 (3/3) | 22.7 -> 25.3 (3/3) | 22.7 -> 23.1 (2/3) |
| Polarization | HV | 7370 | 23.8 -> 26.8 (3/3) | 23.8 -> 26.6 (3/3) | 23.8 -> 23.8 (1/3) |
| Polarization | VH | 7303 | 24.1 -> 26.7 (3/3) | 24.1 -> 26.9 (3/3) | 24.1 -> 24.3 (2/3) |
| Polarization | VV | 7351 | 22.4 -> 25.3 (3/3) | 22.4 -> 24.5 (3/3) | 22.4 -> 22.6 (2/3) |
| Look-down angle | 15 degrees | 6689 | 23.4 -> 26.2 (3/3) | 23.4 -> 25.9 (3/3) | 23.4 -> 23.6 (2/3) |
| Look-down angle | 30 degrees | 7493 | 27.1 -> 31.0 (3/3) | 27.1 -> 30.3 (3/3) | 27.1 -> 27.4 (1/3) |
| Look-down angle | 45 degrees | 7558 | 25.5 -> 28.7 (3/3) | 25.5 -> 28.6 (3/3) | 25.5 -> 25.6 (2/3) |
| Look-down angle | 60 degrees | 7544 | 17.1 -> 18.7 (3/3) | 17.1 -> 18.5 (3/3) | 17.1 -> 17.2 (2/3) |
| Viewing direction | 0-44 degrees | 3715 | 21.7 -> 24.8 (3/3) | 21.7 -> 24.5 (3/3) | 21.7 -> 22.5 (2/3) |
| Viewing direction | 135-179 degrees | 3869 | 23.4 -> 25.7 (3/3) | 23.4 -> 25.9 (3/3) | 23.4 -> 23.1 (1/3) |
| Viewing direction | 180-224 degrees | 3684 | 21.6 -> 23.8 (3/3) | 21.6 -> 23.3 (2/3) | 21.6 -> 21.3 (2/3) |
| Viewing direction | 225-269 degrees | 3465 | 24.0 -> 27.5 (3/3) | 24.0 -> 27.0 (3/3) | 24.0 -> 24.8 (3/3) |
| Viewing direction | 270-314 degrees | 3463 | 22.3 -> 25.3 (3/3) | 22.3 -> 25.3 (3/3) | 22.3 -> 23.0 (3/3) |
| Viewing direction | 315-359 degrees | 3754 | 23.3 -> 26.0 (3/3) | 23.3 -> 25.7 (3/3) | 23.3 -> 23.1 (1/3) |
| Viewing direction | 45-89 degrees | 3678 | 26.0 -> 29.2 (3/3) | 26.0 -> 28.8 (3/3) | 26.0 -> 25.7 (2/3) |
| Viewing direction | 90-134 degrees | 3656 | 23.9 -> 26.7 (3/3) | 23.9 -> 26.0 (3/3) | 23.9 -> 24.0 (1/3) |
| Vehicle type | Buick_Excelle_GT | 609 | 12.7 -> 13.2 (2/3) | 12.7 -> 11.2 (1/3) | 12.7 -> 10.2 (0/3) |
| Vehicle type | Buick_GL8 | 787 | 18.8 -> 20.4 (2/3) | 18.8 -> 18.0 (1/3) | 18.8 -> 15.6 (0/3) |
| Vehicle type | CNHTC_HOWO | 711 | 28.9 -> 34.0 (2/3) | 28.9 -> 34.0 (2/3) | 28.9 -> 28.4 (2/3) |
| Vehicle type | Chang'an_CS75_Plus | 977 | 17.3 -> 15.7 (1/3) | 17.3 -> 15.4 (1/3) | 17.3 -> 16.0 (1/3) |
| Vehicle type | Chang'an_Starlight_4500 | 777 | 11.2 -> 13.6 (2/3) | 11.2 -> 12.6 (2/3) | 11.2 -> 10.4 (1/3) |
| Vehicle type | Changfeng_Cheetah_CFA6473C | 464 | 8.0 -> 8.3 (1/3) | 8.0 -> 7.2 (1/3) | 8.0 -> 7.2 (1/3) |
| Vehicle type | Changlin_8228-5 | 658 | 26.4 -> 28.7 (2/3) | 26.4 -> 24.9 (2/3) | 26.4 -> 26.5 (2/3) |
| Vehicle type | Chery_Arrizo 5 | 660 | 11.0 -> 11.3 (2/3) | 11.0 -> 13.1 (3/3) | 11.0 -> 13.4 (2/3) |
| Vehicle type | Chery_qq3 | 744 | 16.0 -> 15.1 (0/3) | 16.0 -> 13.0 (0/3) | 16.0 -> 17.2 (2/3) |
| Vehicle type | Chevrolet_Blazer_1998 | 554 | 11.1 -> 15.8 (3/3) | 11.1 -> 15.9 (3/3) | 11.1 -> 14.9 (3/3) |
| Vehicle type | Dongfeng_Duolika | 620 | 27.3 -> 25.0 (1/3) | 27.3 -> 26.6 (1/3) | 27.3 -> 23.2 (0/3) |
| Vehicle type | Dongfeng_EQ6608LTV | 1039 | 32.9 -> 34.4 (1/3) | 32.9 -> 31.4 (1/3) | 32.9 -> 31.7 (1/3) |
| Vehicle type | Dongfeng_Forthing_Lingzhi | 916 | 14.3 -> 14.0 (2/3) | 14.3 -> 15.8 (2/3) | 14.3 -> 16.3 (2/3) |
| Vehicle type | Dongfeng_Tianjin_DFH2200B | 664 | 38.4 -> 43.0 (2/3) | 38.4 -> 37.4 (2/3) | 38.4 -> 38.7 (1/3) |
| Vehicle type | Dongfeng_Tianjin_KR230 | 682 | 54.8 -> 65.0 (3/3) | 54.8 -> 65.5 (3/3) | 54.8 -> 57.0 (2/3) |
| Vehicle type | FAW_J6P | 655 | 23.5 -> 30.1 (3/3) | 23.5 -> 27.5 (1/3) | 23.5 -> 19.9 (0/3) |
| Vehicle type | FAW_Jiabao_T51 | 666 | 21.5 -> 25.5 (3/3) | 21.5 -> 25.0 (3/3) | 21.5 -> 22.1 (2/3) |
| Vehicle type | Foton_BJ1045V9JB5-54 | 717 | 37.6 -> 35.4 (1/3) | 37.6 -> 39.0 (2/3) | 37.6 -> 34.0 (1/3) |
| Vehicle type | Great_Wall_Voleex_C50 | 974 | 15.9 -> 17.9 (2/3) | 15.9 -> 18.7 (2/3) | 15.9 -> 18.5 (2/3) |
| Vehicle type | Great_Wall_poer | 818 | 16.5 -> 20.5 (2/3) | 16.5 -> 21.1 (2/3) | 16.5 -> 15.9 (1/3) |
| Vehicle type | Hawtai_EV160B | 790 | 14.0 -> 19.9 (2/3) | 14.0 -> 14.6 (2/3) | 14.0 -> 15.3 (2/3) |
| Vehicle type | Hongqi_CA7180A3E | 750 | 19.6 -> 26.0 (3/3) | 19.6 -> 23.8 (2/3) | 19.6 -> 19.1 (1/3) |
| Vehicle type | Hongqi_h5 | 623 | 5.9 -> 7.7 (2/3) | 5.9 -> 10.4 (2/3) | 5.9 -> 7.5 (2/3) |
| Vehicle type | Huanghai_N1 | 622 | 14.6 -> 16.1 (2/3) | 14.6 -> 17.5 (3/3) | 14.6 -> 13.5 (1/3) |
| Vehicle type | Hyundai_HLF25_II | 695 | 45.1 -> 59.3 (3/3) | 45.1 -> 58.9 (3/3) | 45.1 -> 54.3 (3/3) |
| Vehicle type | JAC_Junling | 822 | 18.2 -> 18.3 (1/3) | 18.2 -> 18.4 (1/3) | 18.2 -> 16.7 (1/3) |
| Vehicle type | JINBEI_SY5033XJH | 873 | 19.1 -> 21.4 (2/3) | 19.1 -> 24.2 (3/3) | 19.1 -> 19.9 (1/3) |
| Vehicle type | Jeep_Patriot | 667 | 9.0 -> 7.5 (1/3) | 9.0 -> 7.5 (0/3) | 9.0 -> 7.5 (0/3) |
| Vehicle type | Lincoln_MKC | 638 | 18.2 -> 19.6 (2/3) | 18.2 -> 22.5 (3/3) | 18.2 -> 17.2 (2/3) |
| Vehicle type | Lveco_Proud_2009 | 848 | 22.4 -> 23.3 (2/3) | 22.4 -> 27.7 (3/3) | 22.4 -> 23.8 (2/3) |
| Vehicle type | MAXUS_V80 | 695 | 22.1 -> 23.2 (2/3) | 22.1 -> 26.9 (3/3) | 22.1 -> 21.8 (2/3) |
| Vehicle type | Mitsubishi_Outlander_2003 | 785 | 14.3 -> 18.4 (2/3) | 14.3 -> 15.8 (3/3) | 14.3 -> 14.1 (1/3) |
| Vehicle type | SDLG_ZL40F | 981 | 36.4 -> 44.6 (3/3) | 36.4 -> 44.6 (3/3) | 36.4 -> 38.2 (2/3) |
| Vehicle type | SHACMAN_DeLong_M3000 | 550 | 23.2 -> 26.3 (2/3) | 23.2 -> 26.7 (3/3) | 23.2 -> 24.8 (2/3) |
| Vehicle type | SHACMAN_DeLong_X3000 | 634 | 86.0 -> 88.6 (2/3) | 86.0 -> 80.7 (0/3) | 86.0 -> 85.4 (1/3) |
| Vehicle type | WAW_Aochi_1800 | 624 | 23.3 -> 29.2 (3/3) | 23.3 -> 32.6 (3/3) | 23.3 -> 22.4 (1/3) |
| Vehicle type | WAW_Aochi_Hongrui | 945 | 21.0 -> 26.6 (3/3) | 21.0 -> 25.4 (3/3) | 21.0 -> 23.6 (3/3) |
| Vehicle type | Wuling_Rongguang_V | 662 | 11.3 -> 11.6 (2/3) | 11.3 -> 11.0 (1/3) | 11.3 -> 10.3 (1/3) |
| Vehicle type | Yangzi_YZK6590XCA | 680 | 21.1 -> 26.5 (3/3) | 21.1 -> 24.4 (2/3) | 21.1 -> 24.3 (3/3) |
| Vehicle type | Yutong_ZK6120HY1 | 708 | 41.3 -> 44.0 (2/3) | 41.3 -> 45.2 (2/3) | 41.3 -> 38.6 (0/3) |

## Test: ATRNet-STAR. SSL on FAIR-CSAR

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 29284 | 24.1 -> 25.9 (3/3) | 24.1 -> 26.7 (3/3) | 24.1 -> 25.4 (3/3) |
| Vehicle size (share of the chip) | small (up to 10 %) | 9780 | 17.9 -> 20.2 (3/3) | 17.9 -> 20.4 (3/3) | 17.9 -> 19.9 (3/3) |
| Vehicle size (share of the chip) | medium (10 to 17 %) | 9785 | 19.2 -> 21.2 (3/3) | 19.2 -> 21.4 (3/3) | 19.2 -> 20.7 (3/3) |
| Vehicle size (share of the chip) | large (over 17 %) | 9719 | 35.3 -> 36.5 (2/3) | 35.3 -> 38.2 (3/3) | 35.3 -> 35.7 (3/3) |
| Background scene | bare_soil | 1256 | 28.3 -> 28.8 (2/3) | 28.3 -> 30.9 (3/3) | 28.3 -> 28.8 (2/3) |
| Background scene | factory | 9564 | 24.3 -> 26.8 (3/3) | 24.3 -> 27.5 (3/3) | 24.3 -> 26.1 (3/3) |
| Background scene | sandstone | 4581 | 20.3 -> 21.8 (3/3) | 20.3 -> 22.7 (3/3) | 20.3 -> 21.2 (2/3) |
| Background scene | urban | 12665 | 25.4 -> 27.0 (3/3) | 25.4 -> 27.4 (3/3) | 25.4 -> 26.6 (3/3) |
| Background scene | woodland | 1218 | 18.6 -> 21.0 (3/3) | 18.6 -> 22.5 (3/3) | 18.6 -> 20.4 (3/3) |
| Radar band | KU | 8234 | 23.5 -> 25.6 (3/3) | 23.5 -> 26.4 (3/3) | 23.5 -> 24.8 (3/3) |
| Radar band | X | 21050 | 24.3 -> 26.1 (3/3) | 24.3 -> 26.7 (3/3) | 24.3 -> 25.7 (3/3) |
| Polarization | HH | 7260 | 23.6 -> 25.5 (3/3) | 23.6 -> 26.0 (3/3) | 23.6 -> 24.9 (3/3) |
| Polarization | HV | 7370 | 24.6 -> 26.7 (3/3) | 24.6 -> 27.2 (3/3) | 24.6 -> 26.2 (3/3) |
| Polarization | VH | 7303 | 25.3 -> 26.8 (3/3) | 25.3 -> 27.7 (3/3) | 25.3 -> 26.5 (3/3) |
| Polarization | VV | 7351 | 22.8 -> 24.7 (3/3) | 22.8 -> 25.7 (3/3) | 22.8 -> 24.1 (3/3) |
| Look-down angle | 15 degrees | 6689 | 24.2 -> 26.1 (3/3) | 24.2 -> 26.9 (3/3) | 24.2 -> 25.5 (3/3) |
| Look-down angle | 30 degrees | 7493 | 28.5 -> 30.7 (3/3) | 28.5 -> 31.7 (3/3) | 28.5 -> 29.7 (3/3) |
| Look-down angle | 45 degrees | 7558 | 26.3 -> 28.4 (3/3) | 26.3 -> 29.1 (3/3) | 26.3 -> 27.9 (3/3) |
| Look-down angle | 60 degrees | 7544 | 17.5 -> 18.6 (3/3) | 17.5 -> 19.0 (3/3) | 17.5 -> 18.6 (3/3) |
| Viewing direction | 0-44 degrees | 3715 | 23.0 -> 24.6 (3/3) | 23.0 -> 25.9 (3/3) | 23.0 -> 24.2 (3/3) |
| Viewing direction | 135-179 degrees | 3869 | 23.5 -> 25.7 (3/3) | 23.5 -> 26.6 (3/3) | 23.5 -> 25.6 (3/3) |
| Viewing direction | 180-224 degrees | 3684 | 21.5 -> 23.9 (3/3) | 21.5 -> 24.9 (3/3) | 21.5 -> 22.7 (3/3) |
| Viewing direction | 225-269 degrees | 3465 | 25.3 -> 26.6 (3/3) | 25.3 -> 27.4 (3/3) | 25.3 -> 26.0 (2/3) |
| Viewing direction | 270-314 degrees | 3463 | 23.7 -> 25.2 (3/3) | 23.7 -> 25.4 (3/3) | 23.7 -> 25.2 (3/3) |
| Viewing direction | 315-359 degrees | 3754 | 23.8 -> 26.3 (3/3) | 23.8 -> 26.7 (3/3) | 23.8 -> 25.8 (3/3) |
| Viewing direction | 45-89 degrees | 3678 | 26.5 -> 28.8 (3/3) | 26.5 -> 28.9 (3/3) | 26.5 -> 28.1 (3/3) |
| Viewing direction | 90-134 degrees | 3656 | 25.7 -> 26.5 (2/3) | 25.7 -> 27.4 (3/3) | 25.7 -> 25.8 (2/3) |
| Vehicle type | Buick_Excelle_GT | 609 | 11.0 -> 14.5 (3/3) | 11.0 -> 12.2 (2/3) | 11.0 -> 11.2 (2/3) |
| Vehicle type | Buick_GL8 | 787 | 18.8 -> 19.7 (2/3) | 18.8 -> 20.9 (3/3) | 18.8 -> 20.3 (3/3) |
| Vehicle type | CNHTC_HOWO | 711 | 29.7 -> 31.3 (1/3) | 29.7 -> 35.9 (2/3) | 29.7 -> 27.5 (1/3) |
| Vehicle type | Chang'an_CS75_Plus | 977 | 17.6 -> 14.6 (0/3) | 17.6 -> 17.4 (1/3) | 17.6 -> 19.1 (2/3) |
| Vehicle type | Chang'an_Starlight_4500 | 777 | 12.8 -> 14.5 (3/3) | 12.8 -> 14.7 (3/3) | 12.8 -> 13.9 (2/3) |
| Vehicle type | Changfeng_Cheetah_CFA6473C | 464 | 6.8 -> 8.8 (2/3) | 6.8 -> 7.5 (2/3) | 6.8 -> 6.9 (2/3) |
| Vehicle type | Changlin_8228-5 | 658 | 23.3 -> 25.0 (2/3) | 23.3 -> 28.0 (3/3) | 23.3 -> 23.4 (2/3) |
| Vehicle type | Chery_Arrizo 5 | 660 | 11.3 -> 12.7 (2/3) | 11.3 -> 13.8 (3/3) | 11.3 -> 12.7 (2/3) |
| Vehicle type | Chery_qq3 | 744 | 16.3 -> 17.6 (1/3) | 16.3 -> 16.7 (1/3) | 16.3 -> 20.7 (3/3) |
| Vehicle type | Chevrolet_Blazer_1998 | 554 | 15.0 -> 18.8 (3/3) | 15.0 -> 15.3 (1/3) | 15.0 -> 18.2 (3/3) |
| Vehicle type | Dongfeng_Duolika | 620 | 24.9 -> 26.3 (2/3) | 24.9 -> 27.0 (2/3) | 24.9 -> 21.2 (0/3) |
| Vehicle type | Dongfeng_EQ6608LTV | 1039 | 32.5 -> 34.7 (2/3) | 32.5 -> 36.3 (2/3) | 32.5 -> 27.8 (0/3) |
| Vehicle type | Dongfeng_Forthing_Lingzhi | 916 | 15.8 -> 15.7 (1/3) | 15.8 -> 18.1 (3/3) | 15.8 -> 16.7 (2/3) |
| Vehicle type | Dongfeng_Tianjin_DFH2200B | 664 | 39.7 -> 37.8 (1/3) | 39.7 -> 42.0 (2/3) | 39.7 -> 42.1 (2/3) |
| Vehicle type | Dongfeng_Tianjin_KR230 | 682 | 58.0 -> 65.2 (3/3) | 58.0 -> 66.6 (3/3) | 58.0 -> 68.3 (2/3) |
| Vehicle type | FAW_J6P | 655 | 23.4 -> 24.7 (2/3) | 23.4 -> 29.0 (3/3) | 23.4 -> 23.7 (2/3) |
| Vehicle type | FAW_Jiabao_T51 | 666 | 19.3 -> 26.3 (3/3) | 19.3 -> 25.6 (3/3) | 19.3 -> 23.9 (3/3) |
| Vehicle type | Foton_BJ1045V9JB5-54 | 717 | 36.0 -> 40.0 (3/3) | 36.0 -> 37.4 (1/3) | 36.0 -> 37.6 (2/3) |
| Vehicle type | Great_Wall_Voleex_C50 | 974 | 17.7 -> 17.7 (2/3) | 17.7 -> 18.3 (2/3) | 17.7 -> 18.9 (2/3) |
| Vehicle type | Great_Wall_poer | 818 | 19.4 -> 24.2 (3/3) | 19.4 -> 22.2 (3/3) | 19.4 -> 22.5 (2/3) |
| Vehicle type | Hawtai_EV160B | 790 | 13.2 -> 13.7 (2/3) | 13.2 -> 16.7 (3/3) | 13.2 -> 14.3 (2/3) |
| Vehicle type | Hongqi_CA7180A3E | 750 | 22.8 -> 23.6 (2/3) | 22.8 -> 23.0 (2/3) | 22.8 -> 27.5 (3/3) |
| Vehicle type | Hongqi_h5 | 623 | 8.3 -> 8.7 (1/3) | 8.3 -> 9.7 (2/3) | 8.3 -> 8.6 (2/3) |
| Vehicle type | Huanghai_N1 | 622 | 13.8 -> 16.7 (3/3) | 13.8 -> 19.5 (3/3) | 13.8 -> 14.7 (1/3) |
| Vehicle type | Hyundai_HLF25_II | 695 | 44.6 -> 57.4 (2/3) | 44.6 -> 57.4 (3/3) | 44.6 -> 56.3 (3/3) |
| Vehicle type | JAC_Junling | 822 | 19.0 -> 20.6 (3/3) | 19.0 -> 20.3 (2/3) | 19.0 -> 19.3 (2/3) |
| Vehicle type | JINBEI_SY5033XJH | 873 | 18.9 -> 23.9 (3/3) | 18.9 -> 20.2 (2/3) | 18.9 -> 19.3 (1/3) |
| Vehicle type | Jeep_Patriot | 667 | 8.8 -> 10.2 (1/3) | 8.8 -> 9.7 (1/3) | 8.8 -> 8.9 (2/3) |
| Vehicle type | Lincoln_MKC | 638 | 16.8 -> 19.6 (2/3) | 16.8 -> 15.7 (1/3) | 16.8 -> 19.5 (2/3) |
| Vehicle type | Lveco_Proud_2009 | 848 | 22.8 -> 22.3 (1/3) | 22.8 -> 25.4 (2/3) | 22.8 -> 23.3 (1/3) |
| Vehicle type | MAXUS_V80 | 695 | 21.9 -> 28.3 (3/3) | 21.9 -> 23.6 (1/3) | 21.9 -> 24.9 (2/3) |
| Vehicle type | Mitsubishi_Outlander_2003 | 785 | 14.2 -> 14.7 (1/3) | 14.2 -> 14.6 (2/3) | 14.2 -> 12.1 (0/3) |
| Vehicle type | SDLG_ZL40F | 981 | 42.3 -> 42.8 (2/3) | 42.3 -> 47.8 (3/3) | 42.3 -> 43.8 (2/3) |
| Vehicle type | SHACMAN_DeLong_M3000 | 550 | 26.5 -> 29.0 (3/3) | 26.5 -> 31.9 (3/3) | 26.5 -> 28.1 (3/3) |
| Vehicle type | SHACMAN_DeLong_X3000 | 634 | 86.2 -> 83.4 (0/3) | 86.2 -> 87.1 (2/3) | 86.2 -> 84.2 (1/3) |
| Vehicle type | WAW_Aochi_1800 | 624 | 25.3 -> 28.8 (2/3) | 25.3 -> 27.1 (2/3) | 25.3 -> 26.8 (2/3) |
| Vehicle type | WAW_Aochi_Hongrui | 945 | 22.5 -> 24.3 (2/3) | 22.5 -> 25.7 (3/3) | 22.5 -> 23.0 (2/3) |
| Vehicle type | Wuling_Rongguang_V | 662 | 10.6 -> 11.4 (1/3) | 10.6 -> 12.8 (3/3) | 10.6 -> 10.7 (1/3) |
| Vehicle type | Yangzi_YZK6590XCA | 680 | 21.3 -> 22.5 (2/3) | 21.3 -> 22.1 (2/3) | 21.3 -> 24.7 (2/3) |
| Vehicle type | Yutong_ZK6120HY1 | 708 | 52.0 -> 47.0 (1/3) | 52.0 -> 48.9 (2/3) | 52.0 -> 50.5 (0/3) |

## Test: SARDet-100K. SSL on SARDet-100K

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 24000 | 92.4 -> 93.4 (2/3) | 92.4 -> 92.6 (2/3) | 92.4 -> 92.2 (1/3) |
| Object size (longer side) | small (up to 29 px) | 8106 | 88.6 -> 88.0 (2/3) | 88.6 -> 85.8 (0/3) | 88.6 -> 87.5 (1/3) |
| Object size (longer side) | medium (29 to 63 px) | 8028 | 94.5 -> 96.2 (3/3) | 94.5 -> 95.8 (2/3) | 94.5 -> 94.6 (2/3) |
| Object size (longer side) | large (over 63 px) | 7866 | 94.3 -> 95.9 (3/3) | 94.3 -> 96.2 (3/3) | 94.3 -> 94.6 (2/3) |
| Surroundings | land sources | 15464 | 90.2 -> 91.0 (2/3) | 90.2 -> 90.8 (1/3) | 90.2 -> 89.7 (1/3) |
| Surroundings | sea sources | 8536 | 96.4 -> 97.6 (3/3) | 96.4 -> 95.7 (1/3) | 96.4 -> 96.6 (2/3) |
| Crop waste of the source (note 3, P5) | small drop: SADD, SAR-AIRcraft, SIVED, OGSOD | 12358 | 90.4 -> 91.4 (2/3) | 90.4 -> 91.3 (1/3) | 90.4 -> 89.8 (1/3) |
| Crop waste of the source (note 3, P5) | big drop: HRSID, Shipdataset, MSAR, SSDD | 11339 | 94.8 -> 95.6 (3/3) | 94.8 -> 94.3 (1/3) | 94.8 -> 94.9 (2/3) |
| Crop waste of the source (note 3, P5) | in between (AIR_SARShip) | 303 | 85.7 -> 88.2 (2/3) | 85.7 -> 79.3 (1/3) | 85.7 -> 86.7 (2/3) |
| Source dataset | AIR_SARShip | 303 | 85.7 -> 88.2 (2/3) | 85.7 -> 79.3 (1/3) | 85.7 -> 86.7 (2/3) |
| Source dataset | HRSID | 2947 | 93.0 -> 95.7 (3/3) | 93.0 -> 91.6 (1/3) | 93.0 -> 93.4 (2/3) |
| Source dataset | MSAR | 3106 | 89.5 -> 89.4 (2/3) | 89.5 -> 88.9 (1/3) | 89.5 -> 89.6 (2/3) |
| Source dataset | OGSOD | 4673 | 85.3 -> 83.6 (1/3) | 85.3 -> 82.1 (1/3) | 85.3 -> 82.9 (1/3) |
| Source dataset | SADD | 496 | 97.3 -> 96.8 (2/3) | 97.3 -> 96.8 (1/3) | 97.3 -> 97.6 (2/3) |
| Source dataset | SAR-AIRcraft | 5959 | 95.9 -> 97.7 (3/3) | 95.9 -> 99.0 (3/3) | 95.9 -> 96.2 (2/3) |
| Source dataset | SIVED | 1230 | 80.8 -> 88.1 (3/3) | 80.8 -> 87.1 (3/3) | 80.8 -> 81.3 (2/3) |
| Source dataset | SSDD | 269 | 92.9 -> 92.6 (2/3) | 92.9 -> 86.9 (1/3) | 92.9 -> 88.4 (0/3) |
| Source dataset | Shipdataset | 5017 | 99.2 -> 99.6 (3/3) | 99.2 -> 99.5 (3/3) | 99.2 -> 99.5 (3/3) |
| Other objects in the chip | alone | 18866 | 95.8 -> 97.1 (3/3) | 95.8 -> 97.2 (3/3) | 95.8 -> 95.9 (2/3) |
| Other objects in the chip | with neighbors | 5134 | 80.1 -> 79.5 (2/3) | 80.1 -> 75.5 (0/3) | 80.1 -> 78.3 (1/3) |
| Object type | aircraft | 6742 | 93.1 -> 94.6 (3/3) | 93.1 -> 95.6 (3/3) | 93.1 -> 93.8 (2/3) |
| Object type | bridge | 3259 | 94.0 -> 95.1 (1/3) | 94.0 -> 96.6 (3/3) | 94.0 -> 94.3 (1/3) |
| Object type | car | 1230 | 80.8 -> 88.1 (3/3) | 80.8 -> 87.1 (3/3) | 80.8 -> 81.3 (2/3) |
| Object type | harbor | 373 | 56.2 -> 55.5 (1/3) | 56.2 -> 54.8 (1/3) | 56.2 -> 58.8 (2/3) |
| Object type | ship | 10681 | 96.8 -> 97.9 (3/3) | 96.8 -> 96.1 (1/3) | 96.8 -> 97.0 (2/3) |
| Object type | tank | 1715 | 75.7 -> 68.8 (1/3) | 75.7 -> 62.7 (1/3) | 75.7 -> 67.1 (0/3) |

## Test: SARDet-100K. SSL on FAIR-CSAR

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 24000 | 92.1 -> 92.2 (1/3) | 92.1 -> 91.9 (1/3) | 92.1 -> 91.6 (1/3) |
| Object size (longer side) | small (up to 29 px) | 8106 | 86.3 -> 86.9 (2/3) | 86.3 -> 86.2 (1/3) | 86.3 -> 86.6 (2/3) |
| Object size (longer side) | medium (29 to 63 px) | 8028 | 95.3 -> 95.4 (2/3) | 95.3 -> 95.7 (3/3) | 95.3 -> 94.3 (1/3) |
| Object size (longer side) | large (over 63 px) | 7866 | 94.9 -> 94.3 (1/3) | 94.9 -> 94.0 (0/3) | 94.9 -> 94.0 (0/3) |
| Surroundings | land sources | 15464 | 89.5 -> 90.0 (1/3) | 89.5 -> 89.3 (1/3) | 89.5 -> 89.8 (1/3) |
| Surroundings | sea sources | 8536 | 97.0 -> 96.1 (1/3) | 97.0 -> 96.6 (1/3) | 97.0 -> 94.9 (0/3) |
| Crop waste of the source (note 3, P5) | small drop: SADD, SAR-AIRcraft, SIVED, OGSOD | 12358 | 89.5 -> 90.1 (1/3) | 89.5 -> 89.2 (1/3) | 89.5 -> 90.1 (1/3) |
| Crop waste of the source (note 3, P5) | big drop: HRSID, Shipdataset, MSAR, SSDD | 11339 | 95.3 -> 95.1 (1/3) | 95.3 -> 95.3 (1/3) | 95.3 -> 93.6 (1/3) |
| Crop waste of the source (note 3, P5) | in between (AIR_SARShip) | 303 | 79.5 -> 66.7 (0/3) | 79.5 -> 77.8 (1/3) | 79.5 -> 76.9 (1/3) |
| Source dataset | AIR_SARShip | 303 | 79.5 -> 66.7 (0/3) | 79.5 -> 77.8 (1/3) | 79.5 -> 76.9 (1/3) |
| Source dataset | HRSID | 2947 | 94.9 -> 94.2 (1/3) | 94.9 -> 94.1 (1/3) | 94.9 -> 91.1 (0/3) |
| Source dataset | MSAR | 3106 | 89.3 -> 89.6 (1/3) | 89.3 -> 90.0 (2/3) | 89.3 -> 88.6 (1/3) |
| Source dataset | OGSOD | 4673 | 80.8 -> 81.4 (1/3) | 80.8 -> 80.4 (0/3) | 80.8 -> 81.7 (2/3) |
| Source dataset | SADD | 496 | 98.5 -> 96.6 (0/3) | 98.5 -> 97.6 (1/3) | 98.5 -> 96.6 (0/3) |
| Source dataset | SAR-AIRcraft | 5959 | 96.7 -> 96.6 (1/3) | 96.7 -> 95.8 (1/3) | 96.7 -> 97.4 (2/3) |
| Source dataset | SIVED | 1230 | 83.8 -> 88.7 (2/3) | 83.8 -> 87.1 (2/3) | 83.8 -> 84.2 (2/3) |
| Source dataset | SSDD | 269 | 92.7 -> 89.0 (0/3) | 92.7 -> 92.2 (2/3) | 92.7 -> 83.1 (0/3) |
| Source dataset | Shipdataset | 5017 | 99.5 -> 99.4 (2/3) | 99.5 -> 99.5 (2/3) | 99.5 -> 98.8 (1/3) |
| Other objects in the chip | alone | 18866 | 96.7 -> 96.5 (0/3) | 96.7 -> 96.4 (1/3) | 96.7 -> 95.6 (0/3) |
| Other objects in the chip | with neighbors | 5134 | 75.2 -> 76.2 (1/3) | 75.2 -> 75.5 (2/3) | 75.2 -> 77.1 (2/3) |
| Object type | aircraft | 6742 | 93.9 -> 94.2 (1/3) | 93.9 -> 93.1 (1/3) | 93.9 -> 94.8 (2/3) |
| Object type | bridge | 3259 | 96.7 -> 96.3 (2/3) | 96.7 -> 96.0 (1/3) | 96.7 -> 92.5 (0/3) |
| Object type | car | 1230 | 83.8 -> 88.7 (2/3) | 83.8 -> 87.1 (2/3) | 83.8 -> 84.2 (2/3) |
| Object type | harbor | 373 | 54.4 -> 55.1 (2/3) | 54.4 -> 51.3 (1/3) | 54.4 -> 51.0 (1/3) |
| Object type | ship | 10681 | 97.4 -> 96.4 (1/3) | 97.4 -> 97.1 (1/3) | 97.4 -> 95.4 (0/3) |
| Object type | tank | 1715 | 58.2 -> 60.5 (1/3) | 58.2 -> 60.0 (2/3) | 58.2 -> 68.2 (3/3) |

## Test: FAIR-CSAR. SSL on SARDet-100K

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 4486 | 44.5 -> 46.1 (2/3) | 44.5 -> 46.7 (3/3) | 44.5 -> 45.4 (2/3) |
| Object size (longer side) | small (up to 42 px) | 1547 | 51.0 -> 52.7 (2/3) | 51.0 -> 52.5 (2/3) | 51.0 -> 52.3 (2/3) |
| Object size (longer side) | medium (42 to 69 px) | 1499 | 46.9 -> 47.3 (2/3) | 46.9 -> 48.2 (2/3) | 46.9 -> 46.8 (2/3) |
| Object size (longer side) | large (over 69 px) | 1440 | 35.0 -> 37.5 (3/3) | 35.0 -> 38.9 (3/3) | 35.0 -> 36.6 (3/3) |
| Object category | Aircraft | 813 | 22.9 -> 22.8 (1/3) | 22.9 -> 23.9 (3/3) | 22.9 -> 24.3 (3/3) |
| Object category | Bridge | 227 | 27.2 -> 31.4 (3/3) | 27.2 -> 29.5 (2/3) | 27.2 -> 30.8 (3/3) |
| Object category | Ship | 1928 | 31.6 -> 32.5 (2/3) | 31.6 -> 32.2 (2/3) | 31.6 -> 32.1 (2/3) |
| Object category | Tank | 1340 | 82.8 -> 85.9 (3/3) | 82.8 -> 87.3 (3/3) | 82.8 -> 83.8 (2/3) |
| Object category | Tower_Crane | 178 | 16.1 -> 17.4 (2/3) | 16.1 -> 23.4 (3/3) | 16.1 -> 16.1 (1/3) |
| Object type | Airbus_A220 | 216 | 33.6 -> 28.7 (0/3) | 33.6 -> 31.0 (1/3) | 33.6 -> 32.3 (2/3) |
| Object type | Airbus_A320 | 72 | 14.8 -> 11.1 (0/3) | 14.8 -> 13.4 (1/3) | 14.8 -> 16.7 (2/3) |
| Object type | Airbus_A330 | 53 | 39.0 -> 35.9 (1/3) | 39.0 -> 28.9 (0/3) | 39.0 -> 30.8 (0/3) |
| Object type | Boeing737 | 77 | 17.3 -> 27.3 (2/3) | 17.3 -> 26.0 (2/3) | 17.3 -> 18.2 (2/3) |
| Object type | Boeing767 | 48 | 36.8 -> 27.8 (1/3) | 36.8 -> 36.1 (2/3) | 36.8 -> 39.6 (2/3) |
| Object type | Boeing777 | 31 | 6.5 -> 6.5 (1/3) | 6.5 -> 6.5 (1/3) | 6.5 -> 5.4 (0/3) |
| Object type | Bridge | 227 | 27.2 -> 31.4 (3/3) | 27.2 -> 29.5 (2/3) | 27.2 -> 30.8 (3/3) |
| Object type | Bulk_Carrier | 58 | 28.7 -> 24.7 (1/3) | 28.7 -> 23.0 (1/3) | 28.7 -> 26.4 (1/3) |
| Object type | Container_Ship | 99 | 24.2 -> 19.9 (1/3) | 24.2 -> 22.6 (1/3) | 24.2 -> 19.5 (1/3) |
| Object type | General_Cargo_Ship | 745 | 34.8 -> 36.3 (2/3) | 34.8 -> 36.0 (1/3) | 34.8 -> 34.4 (1/3) |
| Object type | Gulfstream | 79 | 3.8 -> 5.9 (2/3) | 3.8 -> 2.5 (1/3) | 3.8 -> 10.1 (1/3) |
| Object type | Helicopter | 78 | 15.8 -> 22.2 (2/3) | 15.8 -> 22.6 (2/3) | 15.8 -> 22.7 (3/3) |
| Object type | Motion_Defocusing_Ship | 182 | 53.1 -> 51.8 (1/3) | 53.1 -> 54.4 (1/3) | 53.1 -> 47.4 (1/3) |
| Object type | Oil_Tanker | 76 | 10.1 -> 10.5 (2/3) | 10.1 -> 12.3 (2/3) | 10.1 -> 9.2 (2/3) |
| Object type | Other_Aircraft | 113 | 17.4 -> 21.5 (2/3) | 17.4 -> 24.8 (2/3) | 17.4 -> 21.5 (2/3) |
| Object type | Other_Ship | 677 | 27.8 -> 30.1 (2/3) | 27.8 -> 28.2 (1/3) | 27.8 -> 31.9 (2/3) |
| Object type | Tank | 1340 | 82.8 -> 85.9 (3/3) | 82.8 -> 87.3 (3/3) | 82.8 -> 83.8 (2/3) |
| Object type | Tower_Crane | 178 | 16.1 -> 17.4 (2/3) | 16.1 -> 23.4 (3/3) | 16.1 -> 16.1 (1/3) |
| Object type | Warship | 91 | 19.8 -> 17.9 (1/3) | 19.8 -> 19.4 (1/3) | 19.8 -> 20.5 (2/3) |
| Satellite | GF3 | 4206 | 44.5 -> 46.2 (2/3) | 44.5 -> 46.6 (3/3) | 44.5 -> 45.4 (2/3) |
| Satellite | GF3B | 280 | 44.3 -> 44.8 (2/3) | 44.3 -> 47.0 (3/3) | 44.3 -> 45.5 (2/3) |

## Test: FAIR-CSAR. SSL on FAIR-CSAR

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all | 4486 | 46.9 -> 47.3 (2/3) | 46.9 -> 47.7 (3/3) | 46.9 -> 47.5 (2/3) |
| Object size (longer side) | small (up to 42 px) | 1547 | 53.4 -> 53.2 (1/3) | 53.4 -> 54.2 (1/3) | 53.4 -> 54.1 (2/3) |
| Object size (longer side) | medium (42 to 69 px) | 1499 | 48.9 -> 50.0 (3/3) | 48.9 -> 49.7 (3/3) | 48.9 -> 49.8 (2/3) |
| Object size (longer side) | large (over 69 px) | 1440 | 37.8 -> 38.3 (1/3) | 37.8 -> 38.5 (1/3) | 37.8 -> 38.1 (1/3) |
| Object category | Aircraft | 813 | 25.7 -> 24.1 (1/3) | 25.7 -> 24.2 (0/3) | 25.7 -> 25.1 (1/3) |
| Object category | Bridge | 227 | 31.1 -> 34.5 (3/3) | 31.1 -> 32.6 (2/3) | 31.1 -> 30.2 (1/3) |
| Object category | Ship | 1928 | 32.5 -> 33.6 (1/3) | 32.5 -> 34.5 (2/3) | 32.5 -> 33.5 (3/3) |
| Object category | Tank | 1340 | 87.1 -> 87.1 (2/3) | 87.1 -> 87.3 (2/3) | 87.1 -> 88.3 (2/3) |
| Object category | Tower_Crane | 178 | 18.0 -> 20.0 (2/3) | 18.0 -> 19.3 (2/3) | 18.0 -> 17.2 (1/3) |
| Object type | Airbus_A220 | 216 | 38.6 -> 34.6 (0/3) | 38.6 -> 34.3 (0/3) | 38.6 -> 36.3 (0/3) |
| Object type | Airbus_A320 | 72 | 14.8 -> 19.0 (2/3) | 14.8 -> 13.4 (1/3) | 14.8 -> 21.3 (2/3) |
| Object type | Airbus_A330 | 53 | 38.4 -> 41.5 (2/3) | 38.4 -> 44.0 (3/3) | 38.4 -> 44.7 (3/3) |
| Object type | Boeing737 | 77 | 29.4 -> 26.8 (2/3) | 29.4 -> 26.0 (1/3) | 29.4 -> 28.1 (1/3) |
| Object type | Boeing767 | 48 | 43.8 -> 38.2 (0/3) | 43.8 -> 31.9 (0/3) | 43.8 -> 41.7 (2/3) |
| Object type | Boeing777 | 31 | 8.6 -> 4.3 (0/3) | 8.6 -> 7.5 (2/3) | 8.6 -> 12.9 (2/3) |
| Object type | Bridge | 227 | 31.1 -> 34.5 (3/3) | 31.1 -> 32.6 (2/3) | 31.1 -> 30.2 (1/3) |
| Object type | Bulk_Carrier | 58 | 24.1 -> 27.0 (3/3) | 24.1 -> 30.5 (3/3) | 24.1 -> 22.4 (1/3) |
| Object type | Container_Ship | 99 | 13.5 -> 20.2 (2/3) | 13.5 -> 12.8 (1/3) | 13.5 -> 14.8 (2/3) |
| Object type | General_Cargo_Ship | 745 | 39.9 -> 39.6 (1/3) | 39.9 -> 43.1 (2/3) | 39.9 -> 37.9 (1/3) |
| Object type | Gulfstream | 79 | 4.6 -> 2.1 (0/3) | 4.6 -> 6.3 (2/3) | 4.6 -> 2.1 (1/3) |
| Object type | Helicopter | 78 | 14.5 -> 17.9 (2/3) | 14.5 -> 17.1 (2/3) | 14.5 -> 15.4 (1/3) |
| Object type | Motion_Defocusing_Ship | 182 | 48.5 -> 53.1 (2/3) | 48.5 -> 52.9 (3/3) | 48.5 -> 54.9 (3/3) |
| Object type | Oil_Tanker | 76 | 9.2 -> 9.7 (1/3) | 9.2 -> 7.9 (1/3) | 9.2 -> 11.4 (2/3) |
| Object type | Other_Aircraft | 113 | 15.6 -> 15.9 (2/3) | 15.6 -> 18.0 (3/3) | 15.6 -> 12.7 (1/3) |
| Object type | Other_Ship | 677 | 27.5 -> 28.6 (1/3) | 27.5 -> 28.3 (2/3) | 27.5 -> 30.8 (2/3) |
| Object type | Tank | 1340 | 87.1 -> 87.1 (2/3) | 87.1 -> 87.3 (2/3) | 87.1 -> 88.3 (2/3) |
| Object type | Tower_Crane | 178 | 18.0 -> 20.0 (2/3) | 18.0 -> 19.3 (2/3) | 18.0 -> 17.2 (1/3) |
| Object type | Warship | 91 | 22.3 -> 20.9 (1/3) | 22.3 -> 20.9 (2/3) | 22.3 -> 20.1 (0/3) |
| Satellite | GF3 | 4206 | 46.6 -> 47.2 (2/3) | 46.6 -> 47.6 (2/3) | 46.6 -> 47.4 (2/3) |
| Satellite | GF3B | 280 | 51.4 -> 50.1 (1/3) | 51.4 -> 49.4 (1/3) | 51.4 -> 49.3 (2/3) |

## Test: SARDet-100K detection. SSL on SARDet-100K

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all |  | 17.6 -> 18.1 (3/3) | 17.6 -> 17.8 (3/3) | 17.6 -> 18.2 (3/3) |
| Object size | small |  | 15.3 -> 15.5 (2/3) | 15.3 -> 15.8 (3/3) | 15.3 -> 15.5 (2/3) |
| Object size | medium |  | 23.7 -> 24.8 (3/3) | 23.7 -> 24.2 (3/3) | 23.7 -> 24.5 (2/3) |
| Object size | large |  | 10.8 -> 11.0 (2/3) | 10.8 -> 10.2 (0/3) | 10.8 -> 10.8 (1/3) |
| Object type | aircraft |  | 21.8 -> 21.8 (1/3) | 21.8 -> 21.2 (0/3) | 21.8 -> 22.3 (2/3) |
| Object type | bridge |  | 5.2 -> 5.5 (3/3) | 5.2 -> 5.3 (2/3) | 5.2 -> 5.5 (3/3) |
| Object type | car |  | 28.6 -> 30.2 (3/3) | 28.6 -> 30.0 (3/3) | 28.6 -> 30.6 (3/3) |
| Object type | harbor |  | 5.3 -> 5.0 (1/3) | 5.3 -> 4.9 (1/3) | 5.3 -> 5.0 (1/3) |
| Object type | ship |  | 34.5 -> 34.4 (1/3) | 34.5 -> 34.6 (2/3) | 34.5 -> 34.9 (3/3) |
| Object type | tank |  | 10.5 -> 11.4 (3/3) | 10.5 -> 11.0 (3/3) | 10.5 -> 10.7 (2/3) |
| Source dataset | AIR_SARShip |  | 8.2 -> 8.6 (3/3) | 8.2 -> 8.5 (2/3) | 8.2 -> 9.2 (3/3) |
| Source dataset | HRSID |  | 32.5 -> 33.1 (1/3) | 32.5 -> 33.6 (3/3) | 32.5 -> 33.3 (3/3) |
| Source dataset | MSAR |  | 18.6 -> 19.6 (3/3) | 18.6 -> 19.2 (3/3) | 18.6 -> 19.1 (2/3) |
| Source dataset | OGSOD |  | 3.7 -> 3.6 (1/3) | 3.7 -> 3.6 (2/3) | 3.7 -> 3.7 (2/3) |
| Source dataset | SADD |  | 22.1 -> 20.7 (0/3) | 22.1 -> 20.2 (0/3) | 22.1 -> 20.6 (0/3) |
| Source dataset | SAR-AIRcraft |  | 22.9 -> 23.0 (2/3) | 22.9 -> 22.3 (0/3) | 22.9 -> 23.5 (2/3) |
| Source dataset | SIVED |  | 28.9 -> 30.5 (3/3) | 28.9 -> 30.2 (3/3) | 28.9 -> 30.8 (3/3) |
| Source dataset | SSDD |  | 36.3 -> 35.6 (1/3) | 36.3 -> 36.2 (1/3) | 36.3 -> 36.2 (1/3) |
| Source dataset | Shipdataset |  | 39.5 -> 39.0 (0/3) | 39.5 -> 39.1 (1/3) | 39.5 -> 39.6 (1/3) |

## Test: SARDet-100K detection. SSL on FAIR-CSAR

| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |
|---|---|---|---|---|---|
| All test pictures | all |  | 17.2 -> 17.3 (1/3) | 17.2 -> 17.4 (2/3) | 17.2 -> 17.6 (3/3) |
| Object size | small |  | 15.2 -> 15.3 (2/3) | 15.2 -> 15.0 (2/3) | 15.2 -> 15.4 (3/3) |
| Object size | medium |  | 24.3 -> 24.0 (1/3) | 24.3 -> 24.3 (2/3) | 24.3 -> 24.4 (2/3) |
| Object size | large |  | 9.5 -> 9.4 (2/3) | 9.5 -> 10.0 (2/3) | 9.5 -> 10.4 (3/3) |
| Object type | aircraft |  | 21.0 -> 20.9 (2/3) | 21.0 -> 21.3 (1/3) | 21.0 -> 21.4 (2/3) |
| Object type | bridge |  | 5.2 -> 5.1 (2/3) | 5.2 -> 5.2 (1/3) | 5.2 -> 5.3 (2/3) |
| Object type | car |  | 28.4 -> 28.7 (2/3) | 28.4 -> 28.2 (1/3) | 28.4 -> 29.0 (2/3) |
| Object type | harbor |  | 3.9 -> 4.5 (3/3) | 3.9 -> 5.0 (3/3) | 3.9 -> 5.0 (2/3) |
| Object type | ship |  | 33.9 -> 33.7 (1/3) | 33.9 -> 33.8 (1/3) | 33.9 -> 33.9 (1/3) |
| Object type | tank |  | 10.9 -> 10.9 (3/3) | 10.9 -> 11.0 (2/3) | 10.9 -> 11.1 (2/3) |
| Source dataset | AIR_SARShip |  | 8.4 -> 9.2 (2/3) | 8.4 -> 7.3 (0/3) | 8.4 -> 9.2 (3/3) |
| Source dataset | HRSID |  | 32.4 -> 32.6 (2/3) | 32.4 -> 32.8 (2/3) | 32.4 -> 32.5 (2/3) |
| Source dataset | MSAR |  | 19.4 -> 18.8 (0/3) | 19.4 -> 19.2 (1/3) | 19.4 -> 19.2 (2/3) |
| Source dataset | OGSOD |  | 3.2 -> 3.4 (3/3) | 3.2 -> 3.6 (3/3) | 3.2 -> 3.7 (3/3) |
| Source dataset | SADD |  | 20.5 -> 19.0 (0/3) | 20.5 -> 18.9 (0/3) | 20.5 -> 19.9 (1/3) |
| Source dataset | SAR-AIRcraft |  | 22.1 -> 22.1 (2/3) | 22.1 -> 22.6 (2/3) | 22.1 -> 22.6 (2/3) |
| Source dataset | SIVED |  | 28.7 -> 29.0 (2/3) | 28.7 -> 28.4 (1/3) | 28.7 -> 29.2 (2/3) |
| Source dataset | SSDD |  | 35.4 -> 34.8 (1/3) | 35.4 -> 36.0 (2/3) | 35.4 -> 35.3 (2/3) |
| Source dataset | Shipdataset |  | 39.0 -> 38.6 (1/3) | 39.0 -> 38.6 (0/3) | 39.0 -> 38.8 (2/3) |

Groups left out (fewer than 30 test pictures): 3
