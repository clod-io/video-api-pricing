#!/usr/bin/env python3
"""Generate a video with the CLōD Multimodal AI API (OpenAI-style /v1/videos).

Uses only the Python standard library.

Usage:
  export CLOD_API_KEY="your_clod_api_key"
  python3 generate_video.py --estimate-only
  python3 generate_video.py --prompt "A slow dolly shot through a rainy neon street at night" --out clip.mp4

By default the script prices the clip with GET /v1/videos/estimate (no charge),
shows the estimate, and asks for confirmation before creating a billable job.
Pass --yes to skip the confirmation.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

API_BASE = "https://api.clod.io/v1"


def request(method, path, key, body=None, headers=None, raw=False):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API_BASE + path, data=data, method=method)
    req.add_header("Authorization", f"Bearer {key}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            payload = resp.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")
        try:
            detail = json.loads(detail)["error"]["message"]
        except Exception:
            pass
        raise SystemExit(f"HTTP {e.code} on {method} {path}: {detail}")
    return payload if raw else json.loads(payload)


def main():
    p = argparse.ArgumentParser(description="Generate a video with the CLōD API.")
    p.add_argument("--model", default="clod/dreamina-seedance-2-5-260628")
    p.add_argument("--prompt", default="A slow dolly shot through a rainy neon street at night")
    p.add_argument("--seconds", type=int, default=5)
    p.add_argument("--resolution", default="720p", help="For example 480p, 720p, 1080p, 4k (model dependent)")
    p.add_argument("--out", default="clip.mp4")
    p.add_argument("--estimate-only", action="store_true", help="Only print the price, do not generate")
    p.add_argument("--yes", action="store_true", help="Skip the confirmation prompt")
    p.add_argument("--poll-seconds", type=int, default=5)
    p.add_argument("--timeout", type=int, default=900, help="Max seconds to wait for the job")
    args = p.parse_args()

    key = os.environ.get("CLOD_API_KEY")
    if not key:
        raise SystemExit("Set CLOD_API_KEY first.")

    query = urllib.parse.urlencode({"model": args.model, "seconds": args.seconds, "resolution": args.resolution})
    est = request("GET", f"/videos/estimate?{query}", key)
    print(f"Estimate: {args.model} | {args.seconds}s | {est.get('size')} | "
          f"${est.get('price_per_second')}/s | total ${est.get('estimate_usd'):.3f}")
    if args.estimate_only:
        return

    if not args.yes:
        answer = input("Create this billable video job? [y/N] ").strip().lower()
        if answer != "y":
            print("Cancelled.")
            return

    job = request("POST", "/videos", key, {
        "model": args.model,
        "prompt": args.prompt,
        "seconds": args.seconds,
        "resolution": args.resolution,
    }, {"Idempotency-Key": uuid.uuid4().hex})
    print(f"Job {job['id']} created, status {job['status']}")

    start = time.time()
    while job.get("status") in ("queued", "in_progress"):
        if time.time() - start > args.timeout:
            raise SystemExit(f"Timed out waiting for job {job['id']}. Check it later with GET /v1/videos/{job['id']}.")
        time.sleep(args.poll_seconds)
        job = request("GET", f"/videos/{job['id']}", key)
        print(f"  status: {job.get('status')}")

    if job.get("status") != "completed":
        raise SystemExit(f"Job ended with status {job.get('status')}: {job.get('error')}")

    content = request("GET", f"/videos/{job['id']}/content", key, raw=True)
    with open(args.out, "wb") as f:
        f.write(content)
    cost = job.get("cost")
    print(f"Saved {args.out}" + (f" (cost ${cost})" if cost is not None else ""))


if __name__ == "__main__":
    main()
