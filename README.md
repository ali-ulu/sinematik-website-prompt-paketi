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

## Repo structure

| Path | Description |
|------|-------------|
| [INDEX.md](./INDEX.md) | Full list of all 60 categories with links |
| [categories/](./categories/) | **60** full prompt files (`01`–`60`) |
| [scripts/validate_prompts.py](./scripts/validate_prompts.py) | Structure validator |
| [.github/workflows/](./.github/workflows/) | CI + weekly expansion reminder |

## GitHub Actions

| Workflow | Trigger | What it does |
|----------|---------|--------------|
| **Validate Prompts** | `push` / `PR` + manual | Section structure, fences, pixel-fidelity checks |
| **Weekly Category Expansion Reminder** | Monday 07:00 UTC (≈ 10:00 Istanbul) + manual | Opens `weekly-expansion` issue |
| **Release Check** | Manual (`version` input) | Pre-release validate |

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
