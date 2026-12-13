# ESP32-S31 Function-CoreBoard-1: reproducible Ethernet RX buffer sensitivity and wired TCP measurements

Author: Josher. Independent measurements, one board, chip revision v0.0. Tested on October 22–24, 2026. This is a discussion draft; no post has been submitted.

I measured Ethernet, Wi-Fi STA/SoftAP and USB MSC reads on one Function-CoreBoard-1. The most useful finding was a repeatable dependence of severe Ethernet RX stalls on DMA buffer size and TCP receive window.

Network configuration: ESP-IDF 6.1-derived firmware, 320 MHz, single-core configuration, PSRAM disabled, YT8531 RGMII, MTU 1500, RX20/TX10 descriptors. RGMII delays and cabling were held fixed during the configuration comparison. Board iperf/iperf-cmd version was 1.0.3.

On the initial mixed wired/AP/PC-Wi-Fi path:

| Configuration | RX Mbps | DMA missed | Descriptor shortage |
|---|---:|---:|---:|
| 512-byte DMA, 65534-byte TCP window, 1 Gbps link, 15 s | 0.723 | 61 | 34 |
| Same baseline, 100 Mbps full-duplex, 15 s | 79.397 | 0 | 0 |
| Return to 1 Gbps, 15 s | 0.919 | 69 | 39 |
| DMA buffer increased to1536 bytes only, 30 s | 2.472 | 40 | 0 |
| 1536-byte DMA plus14400-byte TCP window, 30 s | 45.268 | 0 | 0 |
| Window rolled back to65534 bytes, 15 s | 3.565 | 53 | 0 |
| Window restored to14400 bytes, two30 s repeats | 41.841 / 46.245 | 0 / 0 | 0 / 0 |

A later direct Ethernet test with an OrangePi 6 Plus Linux host, iperf2 2.1.9, confirmed1000 Mbps full-duplex and produced TCP TX152.589 Mbps and RX114.594 Mbps, each averaged across three30 s runs. Six TCP runs had no increments in the sampled DMA/RX descriptor error counters. This later topology was different and is not a single-variable comparison with the mixed path.

UDP RX at requested150 Mbps measured149.998 Mbps with9 DMA missed counts; at200 Mbps it fell to109.705 Mbps with62 counts. At300 Mbps the report task starved, the DMA missed overflow flag was set, and no complete valid one-second reporting window was available. A subsequent10 s TCP RX run recovered113.799 Mbps without reboot. We do not interpret DMA counters as exact per-flow packet loss.

Questions for maintainers/community:

1. Is1536-byte DMA withRX20/TX10 an appropriate baseline for this board/revision and SDK? Are there recommended RX ring/window/queue settings or an official reproducible benchmark?
2. What additional counters or traces would best separate burst absorption, task scheduling and protocol-stack buffering under overload?
3. Are there public, revision-specific integration notes that should be applied before increasing the TCP window for higher-RTT paths?

I am not claiming a confirmed silicon defect. No PHY electrical measurement, multi-board comparison or long-duration thermal test has been performed. The public package contains interval data and de-identified receiver logs, not vendor confidential design files or full flash backups. Public package: https://github.com/Jijianjun365/esp32-s31-function-coreboard-review/releases/tag/v1.1 . This document is a discussion draft; its presence in the repository does not mean it has been posted to a forum.
