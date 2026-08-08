# PROGRESS.md — Icon Pack Production Log

## Overall Set Progress

| Stage | Status | Notes |
|---|---|---|
| Image generation (15 icons) | Done | See the table below. All succeeded |
| Background removal (`etsy_listing/minimal_app_icons/icons/`) | Done | All 15 reprocessed in one batch with `remove_background.py` (solid method: 2x supersampling + majority vote across 3 silhouettes + color-expansion defringing) (2026-07-12). Every latent defect of the old version (white blotches on guitar/chat, missing flower badge, calc badge cut off at the top) was resolved |
| Thumbnail (`etsy_listing/minimal_app_icons/thumbnail/`) | Done | `thumbnail.png` (2000×2000, 3×3 grid) |
| `README.txt` license/support fields | Not done | Still placeholders (License/Usage and Support fields not filled in) |
| ZIP packaging | Not done | `minimal-app-icons-v1.zip` not created yet |
| Finalizing Etsy listing information (title, price, tags) | Not done | See the table in `etsy_listing/minimal_app_icons/LISTING.md`; values not yet decided |
| Creating the actual Etsy listing | Not done | - |

The detailed checklist is managed in `etsy_listing/minimal_app_icons/LISTING.md`.

## Per-Icon Generation Log

Status values: pending / in progress / success / failed

| Icon Name | Reference Image (target/) | Status | Final Prompt File | Notes |
|---|---|---|---|---|
| heart | ../../target/Minimal App Icons.png (row 4, col 1) | success | ./heart_123050.md | Fixed as the style baseline prompt. The other icons reuse this prompt's "3D clay render of a [object] icon, ..." structure |
| phone | ../../target/Minimal App Icons.png (row 1, col 2) | success | ./phone_123459.md | - |
| chat | ../../target/Minimal App Icons.png (row 1, col 3) | success | ./chat_125031.md | v1 failed with two tails; regenerated successfully after adding the phrase "single tail" |
| camera | ../../target/Minimal App Icons.png (row 1, col 4) | success | ./camera_130818.md | v1 failed because the lens was too small; regenerated successfully after adding the phrase "oversized large lens" |
| rocket | ../../target/Minimal App Icons.png (row 2, col 1) | success | ./rocket_131359.md | - |
| weather (cloud + sun) | ../../target/Minimal App Icons.png (row 2, col 2) | success | ./weather_131835.md | - |
| clock | ../../target/Minimal App Icons.png (row 2, col 3) | success | ./clock_132218.md | - |
| photos (flower) | ../../target/Minimal App Icons.png (row 2, col 4) | success | ./flower_132551.md | - |
| calculator | ../../target/Minimal App Icons.png (row 3, col 1) | success | ./calc_132952.md | - |
| lightbulb | ../../target/Minimal App Icons.png (row 3, col 2) | success | ./bulb_135033.md | Finalized after 5 attempts. Filament shape, size, and position were all satisfactory |
| bird | ../../target/Minimal App Icons.png (row 3, col 3) | success | ./bird_135459.md | - |
| music | ../../target/Minimal App Icons.png (row 3, col 4) | success | ./music_140419.md | - |
| compass | ../../target/Minimal App Icons.png (row 4, col 2) | success | ./compass_141019.md | v1 failed with misplaced letters and a ring decoration; regenerated successfully after strengthening the wording |
| gear (settings) | ../../target/Minimal App Icons.png (row 4, col 3) | success | ./gear_141311.md | - |
| guitar | ../../target/Minimal App Icons.png (row 4, col 4) | success | ./guitar_141625.md | - |
