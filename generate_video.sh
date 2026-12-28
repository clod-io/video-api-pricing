#!/usr/bin/env bash
# CLōD video generation with curl. Set CLOD_API_KEY first.
set -euo pipefail

MODEL="clod/dreamina-seedance-2-5-260628"

# 1. Price the clip first (no charge)
curl -s "https://api.clod.io/v1/videos/estimate?model=${MODEL}&seconds=5&resolution=720p" \
  -H "Authorization: Bearer ${CLOD_API_KEY}"
echo

# 2. Create the job (asynchronous). Idempotency-Key makes retries safe.
JOB=$(curl -s -X POST https://api.clod.io/v1/videos \
  -H "Authorization: Bearer ${CLOD_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(date +%s)-demo" \
  -d '{
    "model": "clod/dreamina-seedance-2-5-260628",
    "prompt": "A slow dolly shot through a rainy neon street at night",
    "seconds": 5,
    "resolution": "720p"
  }')
echo "$JOB"
VIDEO_ID=$(echo "$JOB" | python3 -c 'import json,sys; print(json.load(sys.stdin)["id"])')

# 3. Poll until completed
while true; do
  STATUS=$(curl -s "https://api.clod.io/v1/videos/${VIDEO_ID}" -H "Authorization: Bearer ${CLOD_API_KEY}" \
    | python3 -c 'import json,sys; print(json.load(sys.stdin)["status"])')
  echo "status: $STATUS"
  [ "$STATUS" = "completed" ] && break
  [ "$STATUS" = "failed" ] && { echo "Job failed"; exit 1; }
  sleep 5
done

# 4. Download the MP4
curl -s "https://api.clod.io/v1/videos/${VIDEO_ID}/content" \
  -H "Authorization: Bearer ${CLOD_API_KEY}" -o clip.mp4
echo "Saved clip.mp4"
