---
title: Read a data sheet for AI chips
lead: Forty numbers are on the page. Four decide. After this lesson, you can compare any two chips in two minutes.
---
## The four numbers

1. **Memory size**: does it fit?
2. **Memory bandwidth**: how fast does it [write](@speed-limit)?
3. **Computing power in the format you use** (FP8, FP4): how fast does it [read](@prefill-decode)?
4. **Power consumption**: what does it cost to feed and cool?

And for more than one chip: how fast do they [talk](@many-gpus) to each other?

| Chip | Memory | Bandwidth | Power |
|---|---|---|---|
| [NVIDIA L40S](https://www.nvidia.com/en-us/data-center/l40s.md) | 48 GB | 0.86 TB/s | 350 W |
| [NVIDIA H100](https://www.nvidia.com/en-us/data-center/h100.html) (SXM) | 80 GB | 3.35 TB/s | 700 W |
| [NVIDIA H200](https://www.nvidia.com/en-us/data-center/h200.md) (SXM) | 141 GB | 4.8 TB/s | 700 W |
| [NVIDIA B200](https://www.nvidia.com/en-us/data-center/dgx-b200.md) | 180 GB | 8 TB/s | 1,000 W |
| [NVIDIA Rubin](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72.md) (preliminary) | 288 GB | 22 TB/s | not stated there |
| [AMD MI355X](https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html) | 288 GB | 8 TB/s | 1,400 W |
| [AMD MI455X](https://www.amd.com/en/products/accelerators/instinct/mi400/mi455x.html) | 432 GB | 23.3 TB/s | not stated there |
| [RTX PRO 6000](https://www.nvidia.com/en-us/data-center/rtx-pro-6000-blackwell-server-edition.md) (server) | 96 GB | 1.6 TB/s | 600 W |
| [NVIDIA DGX Spark](https://docs.nvidia.com/dgx/dgx-spark/hardware.html) | 128 GB shared | 0.27 TB/s | 140 W |
| [Mac with M5 Max](https://apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/) | up to 128 GB shared | up to 0.61 TB/s | |

Makers' data, read in December 2026. [[documented]]

## See two worlds

```python run type
chips = {"L40S": (48, 0.86), "H100": (80, 3.35), "H200": (141, 4.8), "B200": (180, 8.0), "Rubin": (288, 22.0),
         "PRO 6000": (96, 1.6), "DGX Spark": (128, 0.27), "M5 Max": (128, 0.61)}
print(f"{'':<11}{'GB':>5}{'TB/s':>7}   seconds to read its whole memory once")
for name, (gb, tbs) in sorted(chips.items(), key=lambda c: c[1][0] / c[1][1]):
    s = gb / (tbs * 1000)
    print(f"{name:<11}{gb:>5}{tbs:>7}   {s:.3f} {'#' * round(s * 100)}")
```

The last column is a useful trick: memory divided by bandwidth. It shows how fast a model that **fills** the chip can write. Chips for data centres need hundredths of a second, desk computers up to half a second.

::: predict DGX Spark and H100: the small one has more memory. When is it the better choice?
---
When few people use a large [mixture-of-experts model](@experts): much memory, little must be read per token. For a dense model with 100 GB, it would write not even three tokens per second. For many users at once, it is not built.
:::

## Price: an hour is not an hour

One hour with an H100, list prices from 27 and 28 December 2026: [Runpod](https://www.runpod.io/pricing) from 2.89 dollars (PCIe version), [Lambda](https://lambda.com/pricing) 4.59, [CoreWeave](https://coreweave.com/pricing) 8.07 (only in groups of 8). In India: [E2E Networks](https://www.e2enetworks.com/pricing.md) 379 rupees plus tax; the state's [IndiaAI portal](https://compute.indiaai.gov.in/indiaaipricecalculator) lists 153 rupees for approved projects, before a possible subsidy. [[documented]]

So the same chip costs three times as much here as there. The reasons are length of contract, network, support, and whether it is available at all.

::: hand What does a token cost?
An H200 for 5.40 dollars per hour writes 4,000 tokens per second together, but over the day it is only used at 30%. What does a million written tokens cost?
---
4,000 × 3,600 = 14.4 million per hour at full load. At 30%: 4.32 million. 5.40 / 4.32 = **1.25 dollars** per million. At full load it would be 0.38. The **use of the capacity** changes the price more than the choice of the chip.
:::

## Buying means more than the chip

A machine with eight H100 takes up to 10.2 kilowatts and weighs as much as two people; one with eight B200 up to 14.3 kilowatts. ([DGX H100](https://docs.nvidia.com/dgx/dgxh100-user-guide/introduction-to-dgxh100.html), [DGX B200](https://docs.nvidia.com/dgx/dgxb200-user-guide/introduction-to-dgxb200.html)) [[documented]] An ordinary office has neither the cable nor the cooling.

```python run
kilowatts, cooling, rupees = 10.2, 1.4, 7.0      # cooling factor and tariff are assumptions
year = kilowatts * 8760 * cooling * rupees
print(f"electricity for one DGX H100: {year / 1e5:.1f} lakh rupees a year, {year / 8760 / 8:.1f} rupees per GPU hour")
```

Compare that with the rent per hour. Electricity is not the big item. The purchase price, divided by the hours in which the machine really works, is.

::: exercise Two offers
Offer A: 8 × L40S, 384 GB together. Offer B: 2 × B200, 360 GB together. The same price. You want to run a dense 70B model at 8 bits for many users.
---
B. Bandwidth together: A 6.9 TB/s, B 16 TB/s. And A would have to cut the model over at least 2, better 4 cards, without a fast link between them (the L40S has no NVLink). Same memory on paper, very different machines.
:::

::: quiz Which number tells you whether a model will start at all?
- [x] Memory size
- [ ] Memory bandwidth
- [ ] Computing power
---
Then bandwidth tells you how fast it writes, and computing power how fast it reads.
:::

::: recap
- Memory, bandwidth, computing power in your format, watts.
- Memory divided by bandwidth shows the character of a chip.
- The same hour costs three times as much elsewhere, so compare on the day.
- How busy the chip is matters more than which chip it is.
:::
