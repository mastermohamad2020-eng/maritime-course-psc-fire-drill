#!/usr/bin/env python3
"""
============================================================
🎙️  Maritime Course Audio Generator
    Powered by ElevenLabs API
============================================================
Auto-generates voice-overs for maritime eLearning courses.
Reads voice_scripts.json → produces MP3 files in /output

Author: Maritime Course System
Version: 1.0
============================================================
"""

import os
import sys
import json
import time
from pathlib import Path

# ─── Dependencies check ────────────────────────────────────
try:
    import requests
    from dotenv import load_dotenv
except ImportError:
    print("❌ Missing dependencies. Run: pip install -r requirements.txt")
    sys.exit(1)

# ─── Configuration ─────────────────────────────────────────
load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")
SCRIPTS_FILE = "voice_scripts.json"
OUTPUT_DIR = Path("output")
API_BASE = "https://api.elevenlabs.io/v1"

# ─── Colors for terminal ───────────────────────────────────
class C:
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"
    END = "\033[0m"


def print_header():
    print(f"\n{C.BOLD}{C.CYAN}{'='*60}{C.END}")
    print(f"{C.BOLD}{C.CYAN}🎙️  MARITIME COURSE — AUDIO GENERATOR{C.END}")
    print(f"{C.BOLD}{C.CYAN}    Powered by ElevenLabs API{C.END}")
    print(f"{C.BOLD}{C.CYAN}{'='*60}{C.END}\n")


def validate_setup():
    """Verify API key and files exist."""
    if not API_KEY:
        print(f"{C.RED}❌ ERROR: ELEVENLABS_API_KEY not found.{C.END}")
        print(f"{C.YELLOW}   → Create a .env file and add: ELEVENLABS_API_KEY=sk_your_key{C.END}\n")
        sys.exit(1)

    if not Path(SCRIPTS_FILE).exists():
        print(f"{C.RED}❌ ERROR: {SCRIPTS_FILE} not found.{C.END}\n")
        sys.exit(1)

    OUTPUT_DIR.mkdir(exist_ok=True)


def load_scripts():
    """Load voice scripts JSON."""
    with open(SCRIPTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def check_account():
    """Check ElevenLabs subscription info."""
    try:
        r = requests.get(
            f"{API_BASE}/user/subscription",
            headers={"xi-api-key": API_KEY},
            timeout=10
        )
        if r.status_code == 200:
            d = r.json()
            used = d.get("character_count", 0)
            limit = d.get("character_limit", 0)
            tier = d.get("tier", "unknown")
            remaining = limit - used
            print(f"{C.BLUE}📊 Account Info:{C.END}")
            print(f"   Plan: {C.BOLD}{tier}{C.END}")
            print(f"   Used: {used:,} / {limit:,} characters")
            print(f"   Remaining: {C.GREEN}{remaining:,}{C.END} characters\n")
            return remaining
        else:
            print(f"{C.RED}❌ API key invalid (status {r.status_code}){C.END}\n")
            sys.exit(1)
    except Exception as e:
        print(f"{C.RED}❌ Connection error: {e}{C.END}\n")
        sys.exit(1)


def estimate_cost(scripts):
    """Calculate total characters needed."""
    total = 0
    count = 0
    for slide in scripts["slides"]:
        for seg in slide["audio_segments"]:
            total += len(seg["text"])
            count += 1
    return total, count


def generate_audio(text, voice_id, settings, model_id, filename):
    """Call ElevenLabs API to generate one audio file."""
    url = f"{API_BASE}/text-to-speech/{voice_id}"
    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
    }
    payload = {
        "text": text,
        "model_id": model_id,
        "voice_settings": settings
    }

    try:
        r = requests.post(url, json=payload, headers=headers, timeout=120)
        if r.status_code == 200:
            output_path = OUTPUT_DIR / filename
            with open(output_path, "wb") as f:
                f.write(r.content)
            return True, len(r.content)
        else:
            return False, r.text
    except Exception as e:
        return False, str(e)


def main():
    print_header()
    validate_setup()
    remaining = check_account()

    scripts = load_scripts()
    voices = scripts["voice_mapping"]
    model_id = scripts["model_id"]
    total_chars, total_segments = estimate_cost(scripts)

    print(f"{C.BLUE}📋 Lesson:{C.END} {scripts['lesson_info']['title']}")
    print(f"{C.BLUE}🎬 Slides:{C.END} {len(scripts['slides'])}")
    print(f"{C.BLUE}🎙️  Audio segments:{C.END} {total_segments}")
    print(f"{C.BLUE}📝 Total characters:{C.END} {total_chars:,}")

    if total_chars > remaining:
        print(f"\n{C.RED}⚠️  WARNING: Not enough characters!{C.END}")
        print(f"   Need: {total_chars:,} | Available: {remaining:,}")
        confirm = input(f"\n{C.YELLOW}Continue anyway? (y/n): {C.END}").lower()
        if confirm != "y":
            sys.exit(0)

    print(f"\n{C.YELLOW}Press ENTER to start generation, or Ctrl+C to cancel...{C.END}")
    try:
        input()
    except KeyboardInterrupt:
        print(f"\n{C.RED}Cancelled.{C.END}")
        sys.exit(0)

    print(f"\n{C.BOLD}🚀 Starting generation...{C.END}\n")

    success = 0
    skipped = 0
    failed = 0
    start_time = time.time()

    for slide in scripts["slides"]:
        print(f"{C.BOLD}{C.CYAN}━━━ Slide {slide['slide_number']}: {slide['title']} ━━━{C.END}")

        for seg in slide["audio_segments"]:
            filename = seg["filename"]
            output_path = OUTPUT_DIR / filename

            # Skip if already exists
            if output_path.exists():
                print(f"  {C.YELLOW}⏭  Skipping (exists):{C.END} {filename}")
                skipped += 1
                continue

            voice_key = seg["voice"]
            voice = voices[voice_key]

            print(f"  {C.BLUE}⚙  Generating:{C.END} {filename} "
                  f"[{voice['voice_name']} / {seg['language'].upper()}]...", end=" ", flush=True)

            ok, result = generate_audio(
                text=seg["text"],
                voice_id=voice["voice_id"],
                settings=voice["settings"],
                model_id=model_id,
                filename=filename
            )

            if ok:
                size_kb = result / 1024
                print(f"{C.GREEN}✓{C.END} ({size_kb:.1f} KB)")
                success += 1
            else:
                print(f"{C.RED}✗ FAILED{C.END}")
                print(f"     {C.RED}Error: {result[:150]}{C.END}")
                failed += 1

            time.sleep(0.5)  # be polite to API

        print()

    elapsed = time.time() - start_time
    print(f"{C.BOLD}{C.GREEN}{'='*60}{C.END}")
    print(f"{C.BOLD}{C.GREEN}🎉 GENERATION COMPLETE{C.END}")
    print(f"{C.BOLD}{C.GREEN}{'='*60}{C.END}")
    print(f"  ✅ Success:  {success}")
    print(f"  ⏭  Skipped:  {skipped}")
    print(f"  ❌ Failed:   {failed}")
    print(f"  ⏱  Time:     {elapsed:.1f} seconds")
    print(f"  📁 Output:   {OUTPUT_DIR.absolute()}")
    print(f"{C.BOLD}{C.GREEN}{'='*60}{C.END}\n")


if __name__ == "__main__":
    main()
