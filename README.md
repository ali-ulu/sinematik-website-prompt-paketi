# Sinematik Website Prompt Paketi

**Version:** 1.23  
**Date:** 2026-12-26  
**Project:** Cinematic Product & Service Websites  
**Owner:** [ali-ulu](https://github.com/ali-ulu)

[![Validate Prompts](https://github.com/ali-ulu/sinematik-website-prompt-paketi/actions/workflows/validate-prompts.yml/badge.svg)](https://github.com/ali-ulu/sinematik-website-prompt-paketi/actions/workflows/validate-prompts.yml)

Premium, consistent, cinematic prompt sets for product and service websites across **60 luxury categories**.

## What's inside each category

1. **Hero** – First impact, emotional connection  
2. **Cinematic Film (10s)** – Continuous ultra-photorealistic commercial take  
3. **Multi-Angle Product Sheet** – Clean e-commerce style views  
4. **Detail Close-ups** – Material, craft, and quality focus  

All prompts emphasize **pixel-level fidelity** to the reference product, luxury cinematic lighting, and photorealistic materials.

## Files in this repo

| Path | Description |
|------|-------------|
| [INDEX.md](./INDEX.md) | Full list of all 60 categories |
| [Sinematik_Website_Prompt_Paketi.md](./Sinematik_Website_Prompt_Paketi.md) | Overview + category index |
| [categories/](./categories/) | Sample full prompt sets |
| [scripts/validate_prompts.py](./scripts/validate_prompts.py) | Structure validator |
| [.github/workflows/](./.github/workflows/) | CI / scheduled automation |

The complete single-file package (all 60 categories, ~131 KB) is the source of truth in the Prompt Projesi workspace (`Sinematik_Website_Prompt_Paketi.md`). Additional category files can be pushed here on request.

## Sample categories (full prompts)

- [categories/01_fashion-apparel.md](./categories/01_fashion-apparel.md)
- [categories/59_luxury-designer-hats-premium-headwear.md](./categories/59_luxury-designer-hats-premium-headwear.md)
- [categories/60_premium-luxury-wallets-small-leather-goods.md](./categories/60_premium-luxury-wallets-small-leather-goods.md)

## GitHub Actions

| Workflow | Tetikleyici | Ne yapar |
|----------|-------------|----------|
| **Validate Prompts** | `push` / `PR` (`categories/**`) + manuel | Hero, Cinematic Film, Multi-Angle, Detail bölümleri, fence ve pixel-fidelity kontrolü |
| **Weekly Category Expansion Reminder** | Her **Pazartesi 07:00 UTC** (≈ 10:00 Istanbul) + manuel | `weekly-expansion` etiketli issue açar |
| **Release Check** | Manuel (`version` input) | Sürüm öncesi validate çalıştırır |

Manuel çalıştırma: **Actions** sekmesi → workflow seç → **Run workflow**.

Yerel validate:

```bash
python scripts/validate_prompts.py
```

## Usage notes

- Keep lighting language, color grade, and reference fidelity consistent across all images for the same product.
- Prefer real product photos as reference when available.
- Hero + Cinematic Film sections benefit strongly from video.

## License

Use freely for your own projects. Attribution appreciated but not required.

---
*Continuously expanded as part of the Prompt Projesi.*
