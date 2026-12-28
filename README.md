# CLōD Video API Pricing per Second, by Resolution

Per-second prices for video models on [CLōD](https://clod.io/?utm_source=github&utm_medium=social_brand&utm_campaign=video-api-pricing-breakdown), a Multimodal AI API with one OpenAI API compatible key for video, image, audio and LLMs.

**Last checked: December 28, 2026.** Prices in USD per second of output video, from the live catalog at [app.clod.io/models.json](https://app.clod.io/models.json) and spot checks with `GET /v1/videos/estimate`.

"Not offered" means the model is not available at that resolution on CLōD. Compare prices at the same resolution: a 480p rate and a 720p rate are not comparable.

## Pricing table

| Model | Model id | 480p | 720p | 1080p | 4K | Endpoint |
| --- | --- | --- | --- | --- | --- | --- |
| Seedance 2.6 | `clod/dreamina-seedance-2-6-261215` | Not offered | $0.253 | $0.625 | $1.008 | `https://api.clod.io/v1/videos` |
| Seedance 2.6 Flash | `clod/dreamina-seedance-2-6-flash-261215` | Not offered | $0.166 | $0.414 | Not offered | `https://api.clod.io/v1/videos` |
| Seedance 2.5 | `clod/dreamina-seedance-2-5-260628` | Not offered | $0.239 | $0.589 | $0.946 | `https://api.clod.io/v1/videos` |
| Seedance 2.5 Flash | `clod/dreamina-seedance-2-5-flash-261115` | Not offered | $0.156 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Seedance 2.0 | `clod/dreamina-seedance-2-0-260128` | Not offered | $0.156 | $0.388 | $0.805 | `https://api.clod.io/v1/videos` |
| Seedance 2.0 Fast | `clod/dreamina-seedance-2-0-fast-260128` | Not offered | $0.122 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Seedance 2.0 Mini | `clod/dreamina-seedance-2-0-mini-260615` | Not offered | $0.078 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Seedance 1.0 Pro | `clod/seedance-1-0-pro` | Not offered | $0.055 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Seedance 1.0 Pro Fast | `clod/seedance-1-0-pro-fast-251015` | Not offered | $0.022 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Kling 4.0 | `clod/kling-4p0` | Not offered | $0.146 | $0.219 | $0.569 | `https://api.clod.io/v1/videos` |
| Kling 4.0 Flash | `clod/kling-4p0-flash` | Not offered | $0.088 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Kling 4.5 Preview | `clod/kling-4p5-preview` | $0.069 | Not offered | $0.258 | Not offered | `https://api.clod.io/v1/videos` |
| Veo 3.1 | `clod/google-veo-3-1` | Not offered | $0.414 | $0.414 | Not offered | `https://api.clod.io/v1/videos` |
| Veo 3.1 Fast | `clod/google-veo-3-1-fast` | Not offered | $0.104 | $0.125 | Not offered | `https://api.clod.io/v1/videos` |
| Veo 3.1 Lite | `clod/google-veo-3-1-lite` | Not offered | $0.052 | $0.083 | Not offered | `https://api.clod.io/v1/videos` |
| MiniMax H3 | `clod/minimax-h3` | Not offered | $0.058 (768p output) | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| MiniMax H3 Lite | `clod/minimax-h3-lite` | $0.040 | $0.040 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| MiniMax H3 Highspeed | `clod/minimax-h3-highspeed` | $0.060 | $0.060 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Wan 3.0 | `clod/wan3p0-video` | $0.044 | $0.088 | $0.175 | Not offered | `https://api.clod.io/v1/videos` |
| HappyWan | `clod/happywan` | $0.043 | $0.086 | $0.171 | Not offered | `https://api.clod.io/v1/videos` |
| Wan 2.2 TI2V 5B | `clod/wan2p2-ti2v-5b` | Not offered | $0.030 | Not offered | Not offered | `https://api.clod.io/v1/videos` |
| Vidu Q3 Pro | `clod/vidu-q3-pro` | Not offered | $0.104 | $0.125 | Not offered | `https://api.clod.io/v1/videos` |
| Vidu Q3 Pro Fast | `clod/vidu-q3-pro-fast` | Not offered | $0.063 | $0.078 | Not offered | `https://api.clod.io/v1/videos` |
| Vidu Q3 Turbo | `clod/vidu-q3-turbo` | Not offered | $0.063 | $0.068 | Not offered | `https://api.clod.io/v1/videos` |
| Vidu Q4 | `clod/vidu-q4` | Not offered | $0.083 | $0.083 | $0.332 | `https://api.clod.io/v1/videos` |
| LTX 2.5 | `clod/ltx-2p5` | Not offered | $0.040 | $0.040 | Not offered | `https://api.clod.io/v1/videos` |

Notes:

- Seedance 2.5, 2.5 Flash, 2.0 and 2.0 Mini prices are launch prices through December 31, 2026. From January 1, 2027, usage is billed at standard CLōD rates.
- Other tiers: MiniMax H3 2K $0.094/s; Vidu Q3 Pro 540p $0.047/s; Vidu Q3 Turbo 540p $0.037/s; Vidu Q4 540p $0.047/s and 2K $0.166/s.
- Kling 4.0 HDR adds $0.049/s at 1080p and $0.081/s at 4K.
- MiniMax H3 is not available in the US, EU, UK or South Korea.
- Machine-readable catalog: [https://app.clod.io/models.json](https://app.clod.io/models.json). Full pricing page: [clod.io/video-api-pricing](https://clod.io/video-api-pricing?utm_source=github&utm_medium=social_brand&utm_campaign=video-api-pricing-breakdown).

## Quickstart

1. Get a CLōD API key at [app.clod.io](https://app.clod.io/?utm_source=github&utm_medium=social_brand&utm_campaign=video-api-pricing-breakdown).
2. Export it:

```bash
export CLOD_API_KEY="your_clod_api_key"
```

3. Check the price of a clip without generating anything:

```bash
python3 generate_video.py --estimate-only
# or
curl "https://api.clod.io/v1/videos/estimate?model=clod/dreamina-seedance-2-5-260628&seconds=5&resolution=720p" \
  -H "Authorization: Bearer $CLOD_API_KEY"
```

4. Generate a video (the script shows the estimate and asks before creating a billable job):

```bash
python3 generate_video.py \
  --model clod/dreamina-seedance-2-5-260628 \
  --prompt "A slow dolly shot through a rainy neon street at night" \
  --seconds 5 --resolution 720p --out clip.mp4
```

Or use the curl version: `bash generate_video.sh`.

No extra Python packages are needed (Python 3.8+).

## How the API works

| Step | Call |
| --- | --- |
| Price a clip | `GET https://api.clod.io/v1/videos/estimate?model={id}&seconds={n}&resolution={tier}` |
| Create a job | `POST https://api.clod.io/v1/videos` with `model`, `prompt`, `seconds`, `resolution` |
| Check status | `GET https://api.clod.io/v1/videos/{id}` (status: `queued`, `in_progress`, `completed`, `failed`) |
| Download | `GET https://api.clod.io/v1/videos/{id}/content` |

Authentication: `Authorization: Bearer $CLOD_API_KEY`. Send an `Idempotency-Key` header so a retry returns the first job instead of billing twice. Jobs are billed when they complete; failed jobs are not charged.

## Files

- `generate_video.py`: runnable Python script (estimate, create, poll, download)
- `generate_video.sh`: the same flow with curl
- `pricing.json`: the table above as JSON

## Links

- Docs: [clod.io/docs](https://clod.io/docs?utm_source=github&utm_medium=social_brand&utm_campaign=video-api-pricing-breakdown)
- Seedance pricing: [clod.io/seedance-api](https://clod.io/seedance-api?utm_source=github&utm_medium=social_brand&utm_campaign=video-api-pricing-breakdown)
