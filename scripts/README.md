# Scripts

## `validate_prompts.py`

Category markdown files under `categories/` must include:

- `## N. Title` heading
- `### Hero`
- `### Cinematic Film` (10s)
- `### Multi-Angle`
- `### Detail`
- Fenced code blocks for each prompt
- Pixel-level reference fidelity language (`pixel-identical` / `100% identical to the reference`)

Run locally:

```bash
python scripts/validate_prompts.py
```

Used by `.github/workflows/validate-prompts.yml` on push/PR and manual dispatch.
