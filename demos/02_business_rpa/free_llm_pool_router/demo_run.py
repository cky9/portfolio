#!/usr/bin/env python3
"""Zero-dependency demo: Multi-LLM 429 fallback router + Apparel tiered quoting."""

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class ProviderChannel:
    name: str
    model: str
    latency_ms: int
    rate_limited: bool = False


class FreePoolRouter:
    """Simulates LiteLLM cross-group 429 auto-fallback routing."""

    def __init__(self, channels: List[ProviderChannel]) -> None:
        self.channels = channels

    def route_request(self, task_name: str) -> Dict[str, str]:
        for ch in self.channels:
            if ch.rate_limited:
                print(f"  [WARN] {ch.name} ({ch.model}) returned HTTP 429 -> falling back...")
                continue
            print(f"  [OK]   {task_name} served by {ch.name} ({ch.model}, ~{ch.latency_ms}ms, $0.00)")
            return {"provider": ch.name, "model": ch.model, "status": "200 OK"}
        raise RuntimeError("All free pool channels exhausted")


def calculate_tiered_quotes(
    style_name: str,
    fabric_rmb: float,
    gsd_cmt_rmb: float,
    trims_rmb: float,
    pack_rmb: float,
    fx_rate: float = 7.15,
) -> List[Dict[str, float]]:
    """Compute 100 / 300 / 1000 pc EXW, FOB, and DDP unit quotes in USD."""
    base_cost = fabric_rmb + gsd_cmt_rmb + trims_rmb + pack_rmb
    tiers = [
        {"qty": 100, "small_batch_factor": 1.18, "margin": 1.25},
        {"qty": 300, "small_batch_factor": 1.06, "margin": 1.20},
        {"qty": 1000, "small_batch_factor": 1.00, "margin": 1.15},
    ]
    results = []
    for t in tiers:
        exw_rmb = base_cost * t["small_batch_factor"] * t["margin"]
        exw_usd = round(exw_rmb / fx_rate, 2)
        fob_usd = round(exw_usd + 0.45, 2)
        ddp_usd = round(fob_usd * 1.16 + 1.35, 2)
        results.append({"qty": t["qty"], "exw_usd": exw_usd, "fob_usd": fob_usd, "ddp_usd": ddp_usd})
    return results


def main() -> None:
    print("=== 1. Free LLM Pool 429 Auto-Fallback Simulation ===")
    router = FreePoolRouter([
        ProviderChannel("free-groq", "qwen-27b-fast", 580, rate_limited=True),
        ProviderChannel("free-sf-v3", "deepseek-v3", 1420, rate_limited=False),
        ProviderChannel("free-glm", "glm-4.7-flash", 950, rate_limited=False),
    ])
    router.route_request("Extract_Shopify_Brand_Specs")
    router.route_request("Generate_Bilingual_GSD_Quote")

    print("\n=== 2. Apparel BOM + GSD Tiered Quote Matrix ===")
    style = "Women Seamless Bonded Bikini Set (210GSM Recycled Nylon)"
    quotes = calculate_tiered_quotes(
        style_name=style,
        fabric_rmb=18.5,
        gsd_cmt_rmb=11.0,
        trims_rmb=4.0,
        pack_rmb=1.8,
    )
    print(f"Style: {style}")
    print(f"{'MOQ (pcs)':<12} {'EXW (USD)':<12} {'FOB (USD)':<12} {'DDP US (USD)':<12}")
    print("-" * 48)
    for row in quotes:
        print(f"{row['qty']:<12} ${row['exw_usd']:<11.2f} ${row['fob_usd']:<11.2f} ${row['ddp_usd']:<11.2f}")


if __name__ == "__main__":
    main()
