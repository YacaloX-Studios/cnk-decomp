# Architecture clusters from named hubs (Phase 3G)

Seeds: 60 hubs (edit `hub_names.csv` to rename; re-run to re-colour).
Distances unbounded for reachability; `peer` = shares >= 10% of the hub's callers.

mapped: 9415 / 17911 functions  (unreached: 8496)

## Cluster by hub (fan-in desc)

## 0x00511940  `Obj_Release_Unregister`

- fan-in 1763  |  upstream reach 3058  |  downstream reach 7  |  peers 3
- evidence: singleton 0x725d40; vtable+0x4c; refcount-1; list-walk
- call-site args: ptrx7668, own_a3x3351, own_a2x2650, own_a1x2133, intx966, own_a0x295, ret_0x004c5150x42, ret_0x00545430x18
- top members: 0x002c48f0, 0x002e7870, 0x005137f0, 0x0050a380, 0x00508ec0, 0x00153790
- symboled members: 0x002c48f0(FUN_002c48f0), 0x002e7870(FUN_002e7870), 0x005137f0(FUN_005137f0), 0x0050a380(FUN_0050a380), 0x00508ec0(FUN_00508ec0), 0x00153790(0x00153790)
- co-called peers: 0x004ba240, 0x005118a0, 0x00513210

## 0x004ba240  `Dispatcher_Alloc`

- fan-in 1154  |  upstream reach 2129  |  downstream reach 52  |  peers 1
- evidence: thunk into VU0 kernel 0x0042c238 + 0x004bab00
- call-site args: own_a3x1152, own_a2x1142, own_a1x1015, ptrx779, own_a0x497, intx83, ret_0x00403bd0x2, ret_0x00403cc0x2
- top members: 0x001ca430, 0x001cb220, 0x003994a0, 0x00194f90, 0x00337690, 0x00153790
- symboled members: 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x003994a0(FUN_003994a0), 0x00194f90(FUN_00194f90), 0x00337690(FUN_00337690), 0x00153790(0x00153790)
- co-called peers: 0x00511940

## 0x005118a0  `HUB_UNKNOWN_18a0`

- fan-in 781  |  upstream reach 785  |  downstream reach 1  |  peers 4
- evidence: auto-seed fan-in 781
- call-site args: own_a3x774, own_a2x766, intx587, own_a1x533, ptrx402, ret_0x00511860x61, own_a0x1
- top members: 0x00293550, 0x002e35d0, 0x003099c0, 0x004db530, 0x0054a950, 0x00303820
- symboled members: 0x00293550(0x00293550), 0x002e35d0(0x002e35d0), 0x003099c0(0x003099c0), 0x004db530(0x004db530), 0x0054a950(0x0054a950), 0x00303820(0x00303820)
- co-called peers: 0x00511940, 0x00511860, 0x005110e0, 0x0051e5a0

## 0x00511860  `Engine_Facade_Accessor`

- fan-in 703  |  upstream reach 707  |  downstream reach 1  |  peers 4
- evidence: globals 0x725ee0/0x725f18; virtual vtable+0xb4
- call-site args: intx703, own_a1x703, own_a2x703, own_a3x703
- top members: 0x00293550, 0x002e35d0, 0x003099c0, 0x004db530, 0x0054a950, 0x00303820
- symboled members: 0x00293550(0x00293550), 0x002e35d0(0x002e35d0), 0x003099c0(0x003099c0), 0x004db530(0x004db530), 0x0054a950(0x0054a950), 0x00303820(0x00303820)
- co-called peers: 0x00511940, 0x005118a0, 0x005110e0, 0x0051e5a0

## 0x005110e0  `HUB_UNKNOWN_10e0`

- fan-in 655  |  upstream reach 1104  |  downstream reach 1  |  peers 3
- evidence: auto-seed fan-in 655
- call-site args: own_a3x652, own_a2x646, own_a1x589, intx585, ptrx77, ret_0x00511860x58, own_a0x17
- top members: 0x00293550, 0x002e35d0, 0x003099c0, 0x004db530, 0x0054a950, 0x00303820
- symboled members: 0x00293550(0x00293550), 0x002e35d0(0x002e35d0), 0x003099c0(0x003099c0), 0x004db530(0x004db530), 0x0054a950(0x0054a950), 0x00303820(0x00303820)
- co-called peers: 0x00511940, 0x005118a0, 0x00511860

## 0x00510320  `HUB_UNKNOWN_0320`

- fan-in 518  |  upstream reach 646  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 518
- call-site args: own_a3x531, own_a2x518, own_a1x516, own_a0x509, ptrx41, intx16, ret_0x004d4350x1
- top members: 0x00512da0, 0x004e3af0, 0x004e9aa0, 0x004c6110, 0x005efa60, 0x00511540
- symboled members: 0x00512da0(FUN_00512da0), 0x004e3af0(0x004e3af0), 0x004e9aa0(0x004e9aa0), 0x004c6110(0x004c6110), 0x005efa60(0x005efa60), 0x00511540(0x00511540)
- co-called peers: 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x004d9c40, 0x00503ab0, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x0050fea0  `Facade_Wrapper`

- fan-in 496  |  upstream reach 497  |  downstream reach 37  |  peers 8
- evidence: 3 sub-calls 0x00510320/0x0050e720/0x0050ea30
- call-site args: intx1488, own_a0x304, ptrx192
- top members: 0x004e9aa0, 0x004c6110, 0x005efa60, 0x00290220, 0x0028a0b0, 0x0054c1c0
- symboled members: 0x004e9aa0(0x004e9aa0), 0x004c6110(0x004c6110), 0x005efa60(0x005efa60), 0x00290220(0x00290220), 0x0028a0b0(0x0028a0b0), 0x0054c1c0(0x0054c1c0)
- co-called peers: 0x00510320, 0x0050fe20, 0x0050fde0, 0x004d9c40, 0x00503ab0, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x0050fe20  `HUB_UNKNOWN_fe20`

- fan-in 496  |  upstream reach 497  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 496
- call-site args: own_a0x496, intx496, own_a2x496, own_a3x496
- top members: 0x004e9aa0, 0x004c6110, 0x005efa60, 0x00290220, 0x0028a0b0, 0x0054c1c0
- symboled members: 0x004e9aa0(0x004e9aa0), 0x004c6110(0x004c6110), 0x005efa60(0x005efa60), 0x00290220(0x00290220), 0x0028a0b0(0x0028a0b0), 0x0054c1c0(0x0054c1c0)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fde0, 0x004d9c40, 0x00503ab0, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x0050fde0  `HUB_UNKNOWN_fde0`

- fan-in 461  |  upstream reach 1611  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 461
- call-site args: ptrx2659, intx1899, own_a3x1862, own_a0x1174, own_a1x12, own_a2x12, ret_0x00512e00x4, ret_0x0050fe00x1
- top members: 0x002c48f0, 0x00513f30, 0x00153790, 0x00332940, 0x004da1b0, 0x00290220
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x00153790(0x00153790), 0x00332940(0x00332940), 0x004da1b0(0x004da1b0), 0x00290220(0x00290220)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fe20, 0x004d9c40, 0x00503ab0, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x0050f930  `HUB_UNKNOWN_f930`

- fan-in 397  |  upstream reach 1782  |  downstream reach 1  |  peers 3
- evidence: auto-seed fan-in 397
- call-site args: ptrx403, own_a1x395, own_a2x395, own_a3x395, own_a0x4
- top members: 0x0011b8c0, 0x004da1b0, 0x00290220, 0x00554ab0, 0x0022ddb0, 0x005ecce0
- symboled members: 0x0011b8c0(0x0011b8c0), 0x004da1b0(0x004da1b0), 0x00290220(0x00290220), 0x00554ab0(0x00554ab0), 0x0022ddb0(0x0022ddb0), 0x005ecce0(0x005ecce0)
- co-called peers: 0x00508930, 0x00503fb0, 0x0050ea30

## 0x004d9c40  `Facade_Accessor2`

- fan-in 306  |  upstream reach 313  |  downstream reach 55  |  peers 8
- evidence: global 0x724dc8; sub-calls
- call-site args: intx1364, ptrx1040, own_a3x500, own_a0x273, own_a2x11, ret_0x0050fe00x5, own_a1x2, ret_0x00512e00x1
- top members: 0x005efa60, 0x00290220, 0x00274070, 0x00596500, 0x00592840, 0x002f3600
- symboled members: 0x005efa60(0x005efa60), 0x00290220(0x00290220), 0x00274070(0x00274070), 0x00596500(0x00596500), 0x00592840(0x00592840), 0x002f3600(0x002f3600)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x00503ab0, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x00512ee0  `HUB_UNKNOWN_2ee0`

- fan-in 302  |  upstream reach 1945  |  downstream reach 1  |  peers 1
- evidence: auto-seed fan-in 302
- call-site args: ptrx1035, own_a3x422, own_a2x352, own_a0x202, intx92, own_a1x29, ret_0x00514100x10, ret_0x0050fe00x4
- top members: 0x002c48f0, 0x00513f30, 0x001ca430, 0x001cb220, 0x001ebea0, 0x003342e0
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x001ebea0(FUN_001ebea0), 0x003342e0(FUN_003342e0)
- co-called peers: 0x00511940

## 0x0051e5a0  `HUB_UNKNOWN_e5a0`

- fan-in 271  |  upstream reach 1264  |  downstream reach 13  |  peers 9
- evidence: auto-seed fan-in 271
- call-site args: ptrx1139, own_a3x313, own_a2x261, intx119, own_a0x11, own_a1x8, ret_0x004d4350x2, ret_0x00511860x1
- top members: 0x00153790, 0x002e35d0, 0x004db530, 0x004da1b0, 0x00290220, 0x0054c1c0
- symboled members: 0x00153790(0x00153790), 0x002e35d0(0x002e35d0), 0x004db530(0x004db530), 0x004da1b0(0x004da1b0), 0x00290220(0x00290220), 0x0054c1c0(0x0054c1c0)
- co-called peers: 0x00511940, 0x005118a0, 0x00511860, 0x005110e0, 0x00513210, 0x00504220, 0x00504040, 0x00504170

## 0x00510a20  `Facade_Thunk`

- fan-in 260  |  upstream reach 275  |  downstream reach 8  |  peers 0
- evidence: tail-calls 0x00511940
- call-site args: intx260, own_a1x260, own_a2x260, own_a3x260
- top members: 0x002fe780, 0x0028d6e0, 0x0028d0a0, 0x00270d50, 0x00334790, 0x0031e570
- symboled members: 0x002fe780(0x002fe780), 0x0028d6e0(0x0028d6e0), 0x0028d0a0(0x0028d0a0), 0x00270d50(0x00270d50), 0x00334790(0x00334790), 0x0031e570(0x0031e570)

## 0x0033c3b0  `HUB_UNKNOWN_c3b0`

- fan-in 249  |  upstream reach 1335  |  downstream reach 1  |  peers 2
- evidence: auto-seed fan-in 249
- call-site args: ptrx387, own_a3x290, own_a2x224, own_a0x186, intx125, own_a1x40, ret_0x003a86e0x2, ret_0x0033eaf0x1
- top members: 0x0033c170, 0x003994a0, 0x00194f90, 0x00337690, 0x003e4150, 0x003b7970
- symboled members: 0x0033c170(FUN_0033c170), 0x003994a0(FUN_003994a0), 0x00194f90(FUN_00194f90), 0x00337690(FUN_00337690), 0x003e4150(0x003e4150), 0x003b7970(0x003b7970)
- co-called peers: 0x003455e0, 0x003ad9c0

## 0x00513210  `HUB_UNKNOWN_3210`

- fan-in 219  |  upstream reach 2062  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 219
- call-site args: ptrx563, own_a3x411, own_a2x335, own_a1x238, own_a0x210, intx116, ret_0x004c6180x11, ret_0x004c59b0x6
- top members: 0x002c48f0, 0x00513f30, 0x0051d6e0, 0x00153790, 0x00332940, 0x00535240
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x0051d6e0(FUN_0051d6e0), 0x00153790(0x00153790), 0x00332940(0x00332940), 0x00535240(0x00535240)
- co-called peers: 0x00511940, 0x0051e5a0, 0x00513f30, 0x004f2210, 0x00504220, 0x00504040, 0x00504170, 0x004d4350

## 0x00429068  `HUB_UNKNOWN_9068`

- fan-in 190  |  upstream reach 4617  |  downstream reach 1  |  peers 7
- evidence: auto-seed fan-in 190
- call-site args: ptrx306, intx253, own_a3x223, own_a2x189, own_a1x122, own_a0x97, ret_0x00429068x8, ret_0x003fb6f8x2
- top members: 0x00432fc0, 0x0042d708, 0x00431390, 0x00433ef0, 0x00433090, 0x0042ba78
- symboled members: 0x00432fc0(format_scan), 0x0042d708(FUN_0042d708), 0x00431390(FUN_00431390), 0x00433ef0(FUN_00433ef0), 0x00433090(FUN_00433090), 0x0042ba78(FUN_0042ba78)
- co-called peers: 0x00511940, 0x0051e5a0, 0x00428df8, 0x00504220, 0x00504040, 0x00504170, 0x00428f48

## 0x00428998  `HUB_UNKNOWN_8998`

- fan-in 180  |  upstream reach 4155  |  downstream reach 1  |  peers 0
- evidence: auto-seed fan-in 180
- call-site args: intx270, own_a3x223, ptrx188, own_a1x135, own_a2x123, own_a0x90, ret_0x004969a8x2, ret_0x00428998x2
- top members: 0x00429de0, 0x00429b80, 0x00429b08, 0x002c48f0, 0x00575b60, 0x00513f30
- symboled members: 0x00429de0(FUN_00429de0), 0x00429b80(FUN_00429b80), 0x00429b08(FUN_00429b08), 0x002c48f0(FUN_002c48f0), 0x00575b60(FUN_00575b60), 0x00513f30(FUN_00513f30)

## 0x004287e0  `HUB_UNKNOWN_87e0`

- fan-in 159  |  upstream reach 3191  |  downstream reach 1  |  peers 1
- evidence: auto-seed fan-in 159
- call-site args: ptrx543, intx315, own_a3x262, own_a2x88, own_a0x73, own_a1x73, ret_0x004287e0x8, ret_0x003fb6f8x5
- top members: 0x00432fc0, 0x0042d708, 0x00431390, 0x00433ef0, 0x00433090, 0x0042c740
- symboled members: 0x00432fc0(format_scan), 0x0042d708(FUN_0042d708), 0x00431390(FUN_00431390), 0x00433ef0(FUN_00433ef0), 0x00433090(FUN_00433090), 0x0042c740(FUN_0042c740)
- co-called peers: 0x00429068

## 0x00513f30  `HUB_UNKNOWN_3f30`

- fan-in 149  |  upstream reach 543  |  downstream reach 11  |  peers 11
- evidence: auto-seed fan-in 149
- call-site args: ptrx1170, own_a3x449, own_a2x378, intx65, own_a1x47, own_a0x30, ret_0x004c6180x7, ret_0x004c31b0x6
- top members: 0x002c48f0, 0x00513f30, 0x00153790, 0x001e29a0, 0x001df6d0, 0x0014f1f0
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x00153790(0x00153790), 0x001e29a0(0x001e29a0), 0x001df6d0(0x001df6d0), 0x0014f1f0(0x0014f1f0)
- co-called peers: 0x00511940, 0x00512ee0, 0x00513210, 0x005c0d40, 0x004f28b0, 0x005a48b0, 0x004bc880, 0x004c6180

## 0x003c1000  `HUB_UNKNOWN_1000`

- fan-in 148  |  upstream reach 392  |  downstream reach 1  |  peers 11
- evidence: auto-seed fan-in 148
- call-site args: ptrx1229, intx947, own_a3x298, own_a2x182, own_a0x106, ret_0x0042d770x12, ret_0x003c1000x7, ret_0x003eceb0x6
- top members: 0x003ebea0, 0x001df6d0, 0x003d83d0, 0x003e95d0, 0x003c0620, 0x003d6ff0
- symboled members: 0x003ebea0(FUN_003ebea0), 0x001df6d0(0x001df6d0), 0x003d83d0(0x003d83d0), 0x003e95d0(0x003e95d0), 0x003c0620(0x003c0620), 0x003d6ff0(0x003d6ff0)
- co-called peers: 0x003fad18, 0x003f2f30, 0x003eceb0, 0x003fb8d0, 0x003ebb50, 0x003e1300, 0x003ed1c0, 0x003c11c0

## 0x00238120  `HUB_UNKNOWN_8120`

- fan-in 144  |  upstream reach 504  |  downstream reach 1  |  peers 12
- evidence: auto-seed fan-in 144
- call-site args: ptrx327, own_a3x166, own_a2x133, intx113, own_a1x77, ret_0x00238120x17, own_a0x6, ret_0x0023dd10x1
- top members: 0x001ca430, 0x002c48f0, 0x001cb220, 0x001d5f60, 0x00153790, 0x001e29a0
- symboled members: 0x001ca430(FUN_001ca430), 0x002c48f0(FUN_002c48f0), 0x001cb220(FUN_001cb220), 0x001d5f60(0x001d5f60), 0x00153790(0x00153790), 0x001e29a0(0x001e29a0)
- co-called peers: 0x0043af80, 0x0011b5d0, 0x0043b320, 0x0010f630, 0x00123910, 0x001238a0, 0x00134db0, 0x002618a0

## 0x0023c590  `HUB_UNKNOWN_c590`

- fan-in 143  |  upstream reach 517  |  downstream reach 29  |  peers 9
- evidence: auto-seed fan-in 143
- call-site args: intx527, ptrx317, own_a3x116, ret_0x001b0de0x35, own_a0x35, ret_0x001124f0x18, ret_0x005c0d40x17, ret_0x00296c70x13
- top members: 0x001ca430, 0x001cb220, 0x00147a30, 0x001e29a0, 0x00150240, 0x0024e2b0
- symboled members: 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x00147a30(FUN_00147a30), 0x001e29a0(0x001e29a0), 0x00150240(0x00150240), 0x0024e2b0(0x0024e2b0)
- co-called peers: 0x00511940, 0x005c0d40, 0x0010f760, 0x00151160, 0x00150ea0, 0x001124f0, 0x00150d60, 0x001eab50

## 0x0058a7a0  `HUB_UNKNOWN_a7a0`

- fan-in 142  |  upstream reach 417  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 142
- call-site args: ptrx255, own_a3x183, own_a2x157, intx129, own_a1x95, own_a0x39, ret_0x001071e0x10, ret_0x00511860x4
- top members: 0x001d5f60, 0x00153790, 0x00293550, 0x001df6d0, 0x0014f1f0, 0x005b2e50
- symboled members: 0x001d5f60(0x001d5f60), 0x00153790(0x00153790), 0x00293550(0x00293550), 0x001df6d0(0x001df6d0), 0x0014f1f0(0x0014f1f0), 0x005b2e50(0x005b2e50)
- co-called peers: 0x00511940, 0x005118a0, 0x00511860, 0x005110e0, 0x001071e0, 0x0058b090, 0x00108b40, 0x00160b90

## 0x005c0d40  `HUB_UNKNOWN_0d40`

- fan-in 140  |  upstream reach 402  |  downstream reach 1  |  peers 19
- evidence: auto-seed fan-in 140
- call-site args: ptrx635, intx222, own_a3x167, own_a2x107, own_a0x32, own_a1x14, ret_0x00216740x12, ret_0x004c5150x8
- top members: 0x00153790, 0x001e29a0, 0x001df6d0, 0x0014f1f0, 0x00171790, 0x0021c910
- symboled members: 0x00153790(0x00153790), 0x001e29a0(0x001e29a0), 0x001df6d0(0x001df6d0), 0x0014f1f0(0x0014f1f0), 0x00171790(0x00171790), 0x0021c910(0x0021c910)
- co-called peers: 0x00511940, 0x00512ee0, 0x00513210, 0x00513f30, 0x0023c590, 0x0011b5d0, 0x001124f0, 0x005c0ee0

## 0x004f2210  `HUB_UNKNOWN_2210`

- fan-in 136  |  upstream reach 1076  |  downstream reach 9  |  peers 4
- evidence: auto-seed fan-in 136
- call-site args: ptrx737, own_a3x194, intx106, own_a0x101, own_a1x100, own_a2x73, ret_0x001071e0x5, ret_0x00584360x3
- top members: 0x002c48f0, 0x00513f30, 0x00153790, 0x00596200, 0x001e29a0, 0x0053e870
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x00153790(0x00153790), 0x00596200(0x00596200), 0x001e29a0(0x001e29a0), 0x0053e870(0x0053e870)
- co-called peers: 0x00511940, 0x00513210, 0x005dbbd0, 0x00107370

## 0x00428df8  `HUB_UNKNOWN_8df8`

- fan-in 134  |  upstream reach 4279  |  downstream reach 1  |  peers 4
- evidence: auto-seed fan-in 134
- call-site args: intx355, ptrx324, own_a3x248, own_a2x203, own_a0x120, own_a1x49, ret_0x00428df8x4, ret_0x0042f3a0x1
- top members: 0x00432fc0, 0x0042d708, 0x00431390, 0x00433ef0, 0x00433090, 0x0042ba78
- symboled members: 0x00432fc0(format_scan), 0x0042d708(FUN_0042d708), 0x00431390(FUN_00431390), 0x00433ef0(FUN_00433ef0), 0x00433090(FUN_00433090), 0x0042ba78(FUN_0042ba78)
- co-called peers: 0x00511940, 0x0051e5a0, 0x00429068, 0x0042aac8

## 0x0033c170  `HUB_UNKNOWN_c170`

- fan-in 126  |  upstream reach 957  |  downstream reach 2  |  peers 4
- evidence: auto-seed fan-in 126
- call-site args: ptrx261, own_a3x174, own_a2x160, intx120, own_a1x86, own_a0x20, ret_0x0033c120x3, ret_0x0033eaf0x2
- top members: 0x00194f90, 0x003994a0, 0x0033c170, 0x00337690, 0x0039ccb0, 0x00347ed0
- symboled members: 0x00194f90(FUN_00194f90), 0x003994a0(FUN_003994a0), 0x0033c170(FUN_0033c170), 0x00337690(FUN_00337690), 0x0039ccb0(0x0039ccb0), 0x00347ed0(0x00347ed0)
- co-called peers: 0x004ba240, 0x0033c120, 0x0042bd70, 0x00429f38

## 0x0043fb68  `HUB_UNKNOWN_fb68`

- fan-in 120  |  upstream reach 464  |  downstream reach 10  |  peers 11
- evidence: auto-seed fan-in 120
- call-site args: intx266, own_a2x85, own_a3x76, ptrx32, own_a0x21, own_a1x11, ret_0x0043cae0x8, ret_0x0043cd60x1
- top members: 0x00153790, 0x003fe820, 0x001df6d0, 0x00483b60, 0x00538140, 0x003c0620
- symboled members: 0x00153790(0x00153790), 0x003fe820(0x003fe820), 0x001df6d0(0x001df6d0), 0x00483b60(0x00483b60), 0x00538140(0x00538140), 0x003c0620(0x003c0620)
- co-called peers: 0x0043cb00, 0x0043cb20, 0x0042a798, 0x0043cae0, 0x0043caf0, 0x003fe388, 0x0043f278, 0x004407b8

## 0x00504220  `HUB_UNKNOWN_4220`

- fan-in 118  |  upstream reach 971  |  downstream reach 1  |  peers 10
- evidence: auto-seed fan-in 118
- call-site args: ptrx237, own_a3x139, own_a2x98, intx78, own_a1x60, own_a0x42, ret_0x00504040x12, ret_0x0051d750x2
- top members: 0x00153790, 0x00596200, 0x004e9aa0, 0x004ce670, 0x0053e870, 0x004c6110
- symboled members: 0x00153790(0x00153790), 0x00596200(0x00596200), 0x004e9aa0(0x004e9aa0), 0x004ce670(0x004ce670), 0x0053e870(0x0053e870), 0x004c6110(0x004c6110)
- co-called peers: 0x00511940, 0x00512ee0, 0x0051e5a0, 0x00513210, 0x00429068, 0x00504040, 0x00504170, 0x0042aa40

## 0x00504040  `HUB_UNKNOWN_4040`

- fan-in 118  |  upstream reach 971  |  downstream reach 5  |  peers 10
- evidence: auto-seed fan-in 118
- call-site args: ptrx199, own_a3x139, own_a2x102, intx92, own_a1x73, own_a0x22, ret_0x00504170x13, ret_0x00504040x12
- top members: 0x00153790, 0x00596200, 0x004e9aa0, 0x004ce670, 0x0053e870, 0x004c6110
- symboled members: 0x00153790(0x00153790), 0x00596200(0x00596200), 0x004e9aa0(0x004e9aa0), 0x004ce670(0x004ce670), 0x0053e870(0x0053e870), 0x004c6110(0x004c6110)
- co-called peers: 0x00511940, 0x00512ee0, 0x0051e5a0, 0x00513210, 0x00429068, 0x00504220, 0x00504170, 0x0042aa40

## 0x0042f3a0  `HUB_UNKNOWN_f3a0`

- fan-in 118  |  upstream reach 502  |  downstream reach 1  |  peers 4
- evidence: auto-seed fan-in 118
- call-site args: intx1027, own_a3x381, own_a2x345, ptrx188, own_a0x158, own_a1x107, ret_0x0042f3a0x30, ret_0x001862d0x2
- top members: 0x001ca430, 0x001cb220, 0x00147a30, 0x00153790, 0x001e29a0, 0x00332940
- symboled members: 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x00147a30(FUN_00147a30), 0x00153790(0x00153790), 0x001e29a0(0x001e29a0), 0x00332940(0x00332940)
- co-called peers: 0x00512ee0, 0x005c0d40, 0x00150ea0, 0x00151b70

## 0x00504170  `HUB_UNKNOWN_4170`

- fan-in 117  |  upstream reach 971  |  downstream reach 14  |  peers 10
- evidence: auto-seed fan-in 117
- call-site args: ptrx262, own_a3x142, own_a2x123, intx87, own_a1x62
- top members: 0x00153790, 0x00596200, 0x004e9aa0, 0x004ce670, 0x0053e870, 0x004c6110
- symboled members: 0x00153790(0x00153790), 0x00596200(0x00596200), 0x004e9aa0(0x004e9aa0), 0x004ce670(0x004ce670), 0x0053e870(0x0053e870), 0x004c6110(0x004c6110)
- co-called peers: 0x00511940, 0x00512ee0, 0x0051e5a0, 0x00513210, 0x00429068, 0x00504220, 0x00504040, 0x0042aa40

## 0x003fad18  `HUB_UNKNOWN_ad18`

- fan-in 112  |  upstream reach 804  |  downstream reach 4  |  peers 15
- evidence: auto-seed fan-in 112
- call-site args: ptrx716, intx423, own_a3x228, own_a2x131, own_a0x118, own_a1x87, ret_0x00237bf0x15, ret_0x003fb928x9
- top members: 0x0047ab38, 0x001ca430, 0x001cb220, 0x00446150, 0x00446c68, 0x00540850
- symboled members: 0x0047ab38(FUN_0047ab38), 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x00446150(FUN_00446150), 0x00446c68(FUN_00446c68), 0x00540850(FUN_00540850)
- co-called peers: 0x003c1000, 0x003f2f30, 0x003eceb0, 0x003fb210, 0x003fb8d0, 0x003fb748, 0x003fb150, 0x003e1300

## 0x0033c1b0  `HUB_UNKNOWN_c1b0`

- fan-in 112  |  upstream reach 894  |  downstream reach 2  |  peers 15
- evidence: auto-seed fan-in 112
- call-site args: intx156, own_a2x150, own_a3x145, ptrx132, own_a1x52, own_a0x30, ret_0x0033c1b0x12, ret_0x00345cc0x5
- top members: 0x00194f90, 0x003994a0, 0x00337690, 0x00376d50, 0x001df6d0, 0x00363910
- symboled members: 0x00194f90(FUN_00194f90), 0x003994a0(FUN_003994a0), 0x00337690(FUN_00337690), 0x00376d50(0x00376d50), 0x001df6d0(0x001df6d0), 0x00363910(0x00363910)
- co-called peers: 0x00345a10, 0x003579e0, 0x00357950, 0x0033f800, 0x00357b60, 0x00347740, 0x0035ac50, 0x00347960

## 0x00503ab0  `Object_Method_Dispatch`

- fan-in 109  |  upstream reach 110  |  downstream reach 1  |  peers 9
- evidence: virtual vtable+0x80
- call-site args: ptrx239, own_a3x172, intx139, own_a0x114, ret_0x0050fde0x37, ret_0x00512e00x2, ret_0x0050fe00x1
- top members: 0x004e9aa0, 0x004d6f40, 0x004d8ff0, 0x00599bc0, 0x00290220, 0x005904e0
- symboled members: 0x004e9aa0(0x004e9aa0), 0x004d6f40(0x004d6f40), 0x004d8ff0(0x004d8ff0), 0x00599bc0(0x00599bc0), 0x00290220(0x00290220), 0x005904e0(0x005904e0)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x004d9c40, 0x004ef390, 0x004f7c70, 0x004fe2b0

## 0x00508930  `HUB_UNKNOWN_8930`

- fan-in 104  |  upstream reach 122  |  downstream reach 1  |  peers 6
- evidence: auto-seed fan-in 104
- call-site args: own_a3x147, own_a2x120, own_a0x115, own_a1x114, ptrx45, intx28, ret_0x004bc880x5, ret_0x004c6b40x4
- top members: 0x004e9b30, 0x004db2c0, 0x0027ed50, 0x004d8ff0, 0x0032adc0, 0x0032b710
- symboled members: 0x004e9b30(0x004e9b30), 0x004db2c0(0x004db2c0), 0x0027ed50(0x0027ed50), 0x004d8ff0(0x004d8ff0), 0x0032adc0(0x0032adc0), 0x0032b710(0x0032b710)
- co-called peers: 0x00511940, 0x0050f930, 0x00503fb0, 0x0050ea30, 0x005a1cb0, 0x005dbae0

## 0x0050fe00  `HUB_UNKNOWN_fe00`

- fan-in 90  |  upstream reach 300  |  downstream reach 1  |  peers 9
- evidence: auto-seed fan-in 90
- call-site args: intx101, own_a3x93, own_a2x78, ptrx73, own_a0x68, own_a1x3
- top members: 0x002c48f0, 0x001ed7b0, 0x004e3af0, 0x00153790, 0x004ce670, 0x00145230
- symboled members: 0x002c48f0(FUN_002c48f0), 0x001ed7b0(0x001ed7b0), 0x004e3af0(0x004e3af0), 0x00153790(0x00153790), 0x004ce670(0x004ce670), 0x00145230(0x00145230)
- co-called peers: 0x00511940, 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x00512ee0, 0x00512e00, 0x0050fd50

## 0x0033c120  `HUB_UNKNOWN_c120`

- fan-in 90  |  upstream reach 724  |  downstream reach 3  |  peers 6
- evidence: auto-seed fan-in 90
- call-site args: intx113, own_a3x91, own_a2x76, ptrx57, own_a0x34, own_a1x13, ret_0x0033c120x6, ret_0x00362bd0x1
- top members: 0x00194f90, 0x003994a0, 0x00337690, 0x00376d50, 0x001df6d0, 0x00363910
- symboled members: 0x00194f90(FUN_00194f90), 0x003994a0(FUN_003994a0), 0x00337690(FUN_00337690), 0x00376d50(0x00376d50), 0x001df6d0(0x001df6d0), 0x00363910(0x00363910)
- co-called peers: 0x003c1000, 0x0033c170, 0x003f2f30, 0x0042bd70, 0x00429f38, 0x00340bf0

## 0x0050e310  `HUB_UNKNOWN_e310`

- fan-in 87  |  upstream reach 103  |  downstream reach 52  |  peers 0
- evidence: auto-seed fan-in 87
- call-site args: intx259, own_a3x87, own_a1x1, own_a2x1
- top members: 0x00316d60, 0x00596200, 0x0053e870, 0x004da1b0, 0x005431b0, 0x005a5970
- symboled members: 0x00316d60(0x00316d60), 0x00596200(0x00596200), 0x0053e870(0x0053e870), 0x004da1b0(0x004da1b0), 0x005431b0(0x005431b0), 0x005a5970(0x005a5970)

## 0x00428f48  `HUB_UNKNOWN_8f48`

- fan-in 85  |  upstream reach 669  |  downstream reach 1  |  peers 7
- evidence: auto-seed fan-in 85
- call-site args: intx163, ptrx127, own_a3x111, own_a2x77, own_a0x36, own_a1x32, ret_0x00336fd0x8, ret_0x00429068x4
- top members: 0x00428b18, 0x00428f48, 0x00194f90, 0x001ca430, 0x002c48f0, 0x001cb220
- symboled members: 0x00428b18(strcat), 0x00428f48(strcpy), 0x00194f90(FUN_00194f90), 0x001ca430(FUN_001ca430), 0x002c48f0(FUN_002c48f0), 0x001cb220(FUN_001cb220)
- co-called peers: 0x00429068, 0x0042aa40, 0x00428b18, 0x003fa920, 0x00171e70, 0x004baac0, 0x004ba2a0

## 0x0010f760  `HUB_UNKNOWN_f760`

- fan-in 85  |  upstream reach 145  |  downstream reach 3  |  peers 13
- evidence: auto-seed fan-in 85
- call-site args: ptrx110, intx95, own_a3x88, own_a2x71, own_a1x48, ret_0x0026d4a0x21, own_a0x16, ret_0x001b0de0x10
- top members: 0x001e29a0, 0x0020e230, 0x00145230, 0x0011d1a0, 0x00170d60, 0x001a3530
- symboled members: 0x001e29a0(0x001e29a0), 0x0020e230(0x0020e230), 0x00145230(0x00145230), 0x0011d1a0(0x0011d1a0), 0x00170d60(0x00170d60), 0x001a3530(0x001a3530)
- co-called peers: 0x00511940, 0x00512ee0, 0x0023c590, 0x0042f3a0, 0x0026d230, 0x0026d6f0, 0x0026d4a0, 0x0026daf0

## 0x004f2100  `HUB_UNKNOWN_2100`

- fan-in 84  |  upstream reach 1143  |  downstream reach 8  |  peers 2
- evidence: auto-seed fan-in 84
- call-site args: own_a0x183, own_a3x96, ptrx74, own_a1x29, intx12, own_a2x6
- top members: 0x002c48f0, 0x00513f30, 0x00153790, 0x00596200, 0x001e29a0, 0x0053e870
- symboled members: 0x002c48f0(FUN_002c48f0), 0x00513f30(FUN_00513f30), 0x00153790(0x00153790), 0x00596200(0x00596200), 0x001e29a0(0x001e29a0), 0x0053e870(0x0053e870)
- co-called peers: 0x00511940, 0x004f2210

## 0x002b3920  `HUB_UNKNOWN_3920`

- fan-in 82  |  upstream reach 167  |  downstream reach 1  |  peers 4
- evidence: auto-seed fan-in 82
- call-site args: ptrx202, own_a3x189, own_a2x187, own_a1x153, own_a0x21, intx4
- top members: 0x00153790, 0x002999a0, 0x002b9b30, 0x0014f1f0, 0x002b7110, 0x001404a0
- symboled members: 0x00153790(0x00153790), 0x002999a0(0x002999a0), 0x002b9b30(0x002b9b30), 0x0014f1f0(0x0014f1f0), 0x002b7110(0x002b7110), 0x001404a0(0x001404a0)
- co-called peers: 0x00511940, 0x004ba240, 0x002b39d0, 0x002b38d0

## 0x003f2f30  `HUB_UNKNOWN_2f30`

- fan-in 79  |  upstream reach 346  |  downstream reach 1  |  peers 11
- evidence: auto-seed fan-in 79
- call-site args: intx194, ptrx161, own_a3x74, own_a2x48, own_a0x9, own_a1x8, ret_0x003fad18x7, ret_0x003fb8d0x5
- top members: 0x003ebea0, 0x001df6d0, 0x003d83d0, 0x003e95d0, 0x003c0620, 0x003e4150
- symboled members: 0x003ebea0(FUN_003ebea0), 0x001df6d0(0x001df6d0), 0x003d83d0(0x003d83d0), 0x003e95d0(0x003e95d0), 0x003c0620(0x003c0620), 0x003e4150(0x003e4150)
- co-called peers: 0x003c1000, 0x003fad18, 0x0033c120, 0x003eceb0, 0x003fb8d0, 0x003ebb50, 0x003e1300, 0x003ed1c0

## 0x0049f028  `HUB_UNKNOWN_f028`

- fan-in 75  |  upstream reach 151  |  downstream reach 1  |  peers 4
- evidence: auto-seed fan-in 75
- call-site args: intx105, own_a3x92, own_a2x87, own_a1x77, ptrx28, own_a0x6, ret_0x0049b438x1
- top members: 0x001ca430, 0x001cb220, 0x00153790, 0x0049be10, 0x00498e90, 0x00499a98
- symboled members: 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x00153790(0x00153790), 0x0049be10(0x0049be10), 0x00498e90(0x00498e90), 0x00499a98(0x00499a98)
- co-called peers: 0x0049b8d8, 0x0049c508, 0x0049c530, 0x0049a3e0

## 0x0026d230  `HUB_UNKNOWN_d230`

- fan-in 74  |  upstream reach 125  |  downstream reach 55  |  peers 10
- evidence: auto-seed fan-in 74
- call-site args: intx131, ptrx130, own_a3x63, ret_0x0026d4a0x40, own_a2x37, own_a1x7, ret_0x0010f760x5, own_a0x4
- top members: 0x001e29a0, 0x0020e230, 0x00145230, 0x0011d1a0, 0x001a3530, 0x0016cf70
- symboled members: 0x001e29a0(0x001e29a0), 0x0020e230(0x0020e230), 0x00145230(0x00145230), 0x0011d1a0(0x0011d1a0), 0x001a3530(0x001a3530), 0x0016cf70(0x0016cf70)
- co-called peers: 0x0023c590, 0x0042f3a0, 0x0010f760, 0x0026d6f0, 0x0026d4a0, 0x0026daf0, 0x0026e060, 0x0026d320

## 0x00512e00  `HUB_UNKNOWN_2e00`

- fan-in 72  |  upstream reach 80  |  downstream reach 11  |  peers 8
- evidence: auto-seed fan-in 72
- call-site args: ptrx166, own_a3x75, own_a2x64, own_a0x4, own_a1x3
- top members: 0x004e3af0, 0x0027d090, 0x00513300, 0x003227c0, 0x00583b20, 0x00548410
- symboled members: 0x004e3af0(0x004e3af0), 0x0027d090(0x0027d090), 0x00513300(0x00513300), 0x003227c0(0x003227c0), 0x00583b20(0x00583b20), 0x00548410(0x00548410)
- co-called peers: 0x00511940, 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x0050fe00, 0x0050fd50, 0x004d83b0

## 0x003eceb0  `HUB_UNKNOWN_ceb0`

- fan-in 71  |  upstream reach 251  |  downstream reach 3  |  peers 12
- evidence: auto-seed fan-in 71
- call-site args: ptrx210, own_a3x85, intx82, own_a2x77, own_a1x54, own_a0x36, ret_0x003eceb0x7, ret_0x003ed040x1
- top members: 0x003e1fd0, 0x002d1dc0, 0x0020e230, 0x003e3e70, 0x001df6d0, 0x003e6880
- symboled members: 0x003e1fd0(0x003e1fd0), 0x002d1dc0(0x002d1dc0), 0x0020e230(0x0020e230), 0x003e3e70(0x003e3e70), 0x001df6d0(0x001df6d0), 0x003e6880(0x003e6880)
- co-called peers: 0x003c1000, 0x003fad18, 0x003f2f30, 0x003ebb50, 0x003e1300, 0x003ed1c0, 0x003c11c0, 0x003d88b0

## 0x0043af80  `HUB_UNKNOWN_af80`

- fan-in 69  |  upstream reach 333  |  downstream reach 1  |  peers 28
- evidence: auto-seed fan-in 69
- call-site args: ptrx140, own_a3x55, own_a2x43, own_a1x34, intx22, own_a0x21, ret_0x003fb210x3, ret_0x00238120x2
- top members: 0x00194f90, 0x001ca430, 0x001cb220, 0x00337690, 0x001d5f60, 0x0035d2c0
- symboled members: 0x00194f90(FUN_00194f90), 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x00337690(FUN_00337690), 0x001d5f60(0x001d5f60), 0x0035d2c0(0x0035d2c0)
- co-called peers: 0x00512ee0, 0x00238120, 0x0011b5d0, 0x0043b320, 0x001207c0, 0x00120750, 0x00120780, 0x001206f0

## 0x0011b5d0  `HUB_UNKNOWN_b5d0`

- fan-in 69  |  upstream reach 146  |  downstream reach 1  |  peers 27
- evidence: auto-seed fan-in 69
- call-site args: intx154, ptrx84, own_a3x64, own_a2x51, own_a1x34, own_a0x31, ret_0x001124f0x24, ret_0x005c0d40x21
- top members: 0x001e29a0, 0x00131aa0, 0x001dcdd0, 0x001fcdd0, 0x0014d550, 0x00213420
- symboled members: 0x001e29a0(0x001e29a0), 0x00131aa0(0x00131aa0), 0x001dcdd0(0x001dcdd0), 0x001fcdd0(0x001fcdd0), 0x0014d550(0x0014d550), 0x00213420(0x00213420)
- co-called peers: 0x00511940, 0x00238120, 0x0023c590, 0x005c0d40, 0x0043af80, 0x0043b320, 0x001124f0, 0x001238a0

## 0x004ef390  `HUB_UNKNOWN_f390`

- fan-in 66  |  upstream reach 67  |  downstream reach 1  |  peers 9
- evidence: auto-seed fan-in 66
- call-site args: ptrx146, own_a3x96, intx74, own_a0x54, ret_0x0050fde0x23, ret_0x00512e00x3
- top members: 0x00328c90, 0x002f9f60, 0x003272c0, 0x004d9f40, 0x004da340, 0x004e2e90
- symboled members: 0x00328c90(0x00328c90), 0x002f9f60(0x002f9f60), 0x003272c0(0x003272c0), 0x004d9f40(0x004d9f40), 0x004da340(0x004da340), 0x004e2e90(0x004e2e90)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x004d9c40, 0x00503ab0, 0x004f7c70, 0x004fe2b0

## 0x0043b320  `HUB_UNKNOWN_b320`

- fan-in 66  |  upstream reach 291  |  downstream reach 1  |  peers 28
- evidence: auto-seed fan-in 66
- call-site args: ptrx133, own_a3x55, own_a2x44, own_a1x40, own_a0x20, intx18, ret_0x00238120x2
- top members: 0x00194f90, 0x00337690, 0x001d5f60, 0x001c6350, 0x001aaff0, 0x001d9310
- symboled members: 0x00194f90(FUN_00194f90), 0x00337690(FUN_00337690), 0x001d5f60(0x001d5f60), 0x001c6350(0x001c6350), 0x001aaff0(0x001aaff0), 0x001d9310(0x001d9310)
- co-called peers: 0x00512ee0, 0x00238120, 0x0043af80, 0x0011b5d0, 0x001207c0, 0x00120750, 0x00120780, 0x001206f0

## 0x00345a10  `HUB_UNKNOWN_5a10`

- fan-in 66  |  upstream reach 240  |  downstream reach 1  |  peers 11
- evidence: auto-seed fan-in 66
- call-site args: ptrx202, intx110, own_a3x85, own_a2x61, own_a1x46, own_a0x31, ret_0x0033f800x14, ret_0x00345cc0x7
- top members: 0x001ab880, 0x003994a0, 0x00194f90, 0x00337690, 0x001b0b50, 0x003af8e0
- symboled members: 0x001ab880(FUN_001ab880), 0x003994a0(FUN_003994a0), 0x00194f90(FUN_00194f90), 0x00337690(FUN_00337690), 0x001b0b50(0x001b0b50), 0x003af8e0(0x003af8e0)
- co-called peers: 0x0033c1b0, 0x0033f800, 0x003455e0, 0x00345640, 0x00345660, 0x003674c0, 0x003adaf0, 0x00337930

## 0x0050fd50  `HUB_UNKNOWN_fd50`

- fan-in 65  |  upstream reach 66  |  downstream reach 7  |  peers 9
- evidence: auto-seed fan-in 65
- call-site args: ptrx91, own_a3x65, ret_0x0050fe00x62, own_a2x57, intx7, ret_0x00512e00x6
- top members: 0x004e09a0, 0x004e3af0, 0x005900e0, 0x004e7700, 0x0027d970, 0x0027d090
- symboled members: 0x004e09a0(0x004e09a0), 0x004e3af0(0x004e3af0), 0x005900e0(0x005900e0), 0x004e7700(0x004e7700), 0x0027d970(0x0027d970), 0x0027d090(0x0027d090)
- co-called peers: 0x00510320, 0x0050fea0, 0x0050fe20, 0x0050fde0, 0x004d9c40, 0x00503ab0, 0x0050fe00, 0x00512e00

## 0x0043eb80  `HUB_UNKNOWN_eb80`

- fan-in 65  |  upstream reach 331  |  downstream reach 28  |  peers 7
- evidence: auto-seed fan-in 65
- call-site args: intx205, own_a3x109, ptrx83, own_a2x69, own_a1x50, own_a0x7, ret_0x0043eb80x3, ret_0x00448018x1
- top members: 0x0047ab38, 0x00446150, 0x00446c68, 0x00540850, 0x00446c30, 0x00153790
- symboled members: 0x0047ab38(FUN_0047ab38), 0x00446150(FUN_00446150), 0x00446c68(FUN_00446c68), 0x00540850(FUN_00540850), 0x00446c30(FUN_00446c30), 0x00153790(0x00153790)
- co-called peers: 0x00428998, 0x0043fb68, 0x0043cb00, 0x0047ac78, 0x0045bd70, 0x0043f998, 0x0043f328

## 0x0042bd70  `HUB_UNKNOWN_bd70`

- fan-in 64  |  upstream reach 2462  |  downstream reach 2  |  peers 4
- evidence: auto-seed fan-in 64
- call-site args: intx68, ptrx66, own_a3x63, own_a2x58, own_a0x4, own_a1x4, ret_0x003fb9c8x1
- top members: 0x0042bd70, 0x004490b0, 0x001ca430, 0x001cb220, 0x003994a0, 0x00194f90
- symboled members: 0x0042bd70(FUN_0042bd70), 0x004490b0(FUN_004490b0), 0x001ca430(FUN_001ca430), 0x001cb220(FUN_001cb220), 0x003994a0(FUN_003994a0), 0x00194f90(FUN_00194f90)
- co-called peers: 0x0033c170, 0x0033c120, 0x00429f38, 0x00340bf0

## 0x00429f38  `HUB_UNKNOWN_9f38`

- fan-in 64  |  upstream reach 586  |  downstream reach 46  |  peers 4
- evidence: auto-seed fan-in 64
- call-site args: intx73, ptrx69, own_a3x63, own_a2x54, ret_0x0043c688x1
- top members: 0x00194f90, 0x003994a0, 0x004490b0, 0x00448d40, 0x00337690, 0x00376d50
- symboled members: 0x00194f90(FUN_00194f90), 0x003994a0(FUN_003994a0), 0x004490b0(FUN_004490b0), 0x00448d40(FUN_00448d40), 0x00337690(FUN_00337690), 0x00376d50(0x00376d50)
- co-called peers: 0x0033c170, 0x0033c120, 0x0042bd70, 0x00340bf0

## 0x001071e0  `HUB_UNKNOWN_71e0`

- fan-in 64  |  upstream reach 208  |  downstream reach 1  |  peers 8
- evidence: auto-seed fan-in 64
- call-site args: ptrx245, own_a3x125, own_a0x70, own_a2x68, intx44, ret_0x001071e0x29, own_a1x23, ret_0x0058b9d0x2
- top members: 0x001071e0, 0x0056dd40, 0x0056dfb0, 0x001e29a0, 0x00145230, 0x001fcdd0
- symboled members: 0x001071e0(memcpy64), 0x0056dd40(FUN_0056dd40), 0x0056dfb0(FUN_0056dfb0), 0x001e29a0(0x001e29a0), 0x00145230(0x00145230), 0x001fcdd0(0x001fcdd0)
- co-called peers: 0x00511940, 0x0058a7a0, 0x004f2210, 0x0058b090, 0x00108b40, 0x0058b0b0, 0x0058c3a0, 0x00160b90

## 0x003fb210  `HUB_UNKNOWN_b210`

- fan-in 63  |  upstream reach 1841  |  downstream reach 4  |  peers 14
- evidence: auto-seed fan-in 63
- call-site args: ptrx346, own_a3x263, intx226, own_a2x184, own_a0x117, own_a1x43, ret_0x003fb210x19, ret_0x003fb1a8x16
- top members: 0x00432fc0, 0x00433090, 0x0042f100, 0x00432588, 0x0042f130, 0x0042ba78
- symboled members: 0x00432fc0(format_scan), 0x00433090(FUN_00433090), 0x0042f100(FUN_0042f100), 0x00432588(FUN_00432588), 0x0042f130(FUN_0042f130), 0x0042ba78(FUN_0042ba78)
- co-called peers: 0x003c1000, 0x003fad18, 0x003fb8d0, 0x003fb748, 0x003fb150, 0x003fb1a8, 0x003fb498, 0x003fb6f8

## Seed next (biggest unreached fan-in)

- `0x004f7c70` fan-in 63
- `0x001207c0` fan-in 62
- `0x004a56e8` fan-in 62
- `0x004fe2b0` fan-in 62
- `0x0050ea30` fan-in 61
- `0x0049b8d8` fan-in 60
- `0x00357950` fan-in 59
- `0x003fb8d0` fan-in 59

