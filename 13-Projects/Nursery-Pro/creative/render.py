#!/usr/bin/env python3
"""Render campaign.json in the approved style (style.json) to PNGs and a Reel draft in out/."""
import html, json, os, pathlib, shutil, subprocess, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
WIKI = HERE.parents[2]
APP = pathlib.Path(os.environ.get("NURSERYPRO_APP", "~/Documents/Projects/NurseryPro/mobile")).expanduser()
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
OUT = HERE / "out"

FONTS = APP / "node_modules/@expo-google-fonts"
SHOTS = APP / "docs/store-listing/assets/app-store-iphone"
FILES = {
    "egg": WIKI / "01-Brand-Brain/Assets/Nursery-Pro/mobile-app/eggy-character-with-hands-and-legs.png",
    "classes": SHOTS / "01-teacher-classes-1290x2796.jpg",
    "sleep": SHOTS / "03-activity-log-1290x2796.jpg",
}


def font(family, folder, name, weight):
    path = FONTS / folder / name / f"{'Quicksand' if family == 'Q' else 'NotoSansArabic'}_{name}.ttf"
    if not path.exists():
        sys.exit(f"missing font: {path}")
    return f"@font-face{{font-family:{family};font-weight:{weight};src:url('{path.as_uri()}')}}"


def css(style, height):
    tokens = ";".join(f"--{k}:{v}" for k, v in style.items() if k != "name")
    faces = "".join([font("Q", "quicksand", "500Medium", 500), font("Q", "quicksand", "700Bold", 700),
                     font("A", "noto-sans-arabic", "500Medium", 500), font("A", "noto-sans-arabic", "700Bold", 700)])
    egg = FILES["egg"].as_uri()
    return f"""{faces}:root{{{tokens}}}
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:{height}px;overflow:hidden}}
body{{font-family:Q;font-weight:500;background:var(--cream);color:var(--ink);position:relative}}
body[dir=rtl]{{font-family:A}}
.brand{{position:absolute;top:72px;left:80px;font:700 44px Q;z-index:2}}[dir=rtl] .brand{{left:auto;right:80px}}
.copy{{position:absolute;top:184px;left:80px;right:80px;z-index:2}}
h1{{font-size:98px;line-height:1.1;letter-spacing:-.02em;text-wrap:balance}}[dir=rtl] h1{{letter-spacing:0;line-height:1.45}}
p{{font-size:46px;line-height:1.4;margin-top:34px;text-wrap:pretty}}[dir=rtl] p{{line-height:1.8}}
.art{{position:absolute;left:0;right:0;bottom:0;height:60%;background:url('{egg}') 84% bottom/cover;
-webkit-mask-image:linear-gradient(transparent,#000 22%)}}
.feature{{background:var(--teal);color:#fff}}
.phone{{position:absolute;left:100px;width:540px;aspect-ratio:9/19;border:18px solid var(--ink);border-radius:80px;
background:#fff top/cover;box-shadow:0 40px 90px #0005}}
.peek{{position:absolute;right:0;bottom:0;width:380px;height:500px;background:url('{egg}') 80% bottom/auto 100%;border-radius:100% 0 0 0/80% 0 0 0}}
.text .peek{{width:560px;height:660px}}"""


def page(frame, style, height):
    layout, lang = frame["layout"], frame.get("lang", "")
    attrs = ' dir="rtl"' if lang == "ar" else ""
    # French spacing: keep ":" and "?" on the same line as the word before them.
    frame = {k: v.replace(" :", "\u00a0:").replace(" ?", "\u00a0?") for k, v in frame.items()}
    copy = f'<div class="copy"><h1>{html.escape(frame["title"])}</h1><p>{html.escape(frame["body"])}</p></div>'
    if layout == "scene":
        art = '<div class="art"></div>'
    elif layout == "text":
        art = '<div class="peek"></div>'
    elif layout == "feature":
        top = 690 if height == 1350 else 720
        art = f'<div class="phone" style="top:{top}px;background-image:url(\'{FILES[frame["shot"]].as_uri()}\')"></div><div class="peek"></div>'
    else:
        sys.exit(f"unknown layout: {layout}")
    return (f'<!doctype html><meta charset="utf-8"><style>{css(style, height)}</style>'
            f'<body class="{layout}"{attrs}>{art}<div class="brand">NurseryPRO</div>{copy}</body>')


def shoot(work, name, frame, style, height):
    src, dst = work / f"{name}.html", OUT / f"{name}.png"
    src.write_text(page(frame, style, height), encoding="utf-8")
    # Headless Chrome can write the screenshot and then never exit, so wait for the file and stop our own process.
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                             "--disable-background-networking", "--disable-component-update", "--use-mock-keychain",
                             "--force-device-scale-factor=1", f"--user-data-dir={work / name}", "--allow-file-access-from-files",
                             f"--window-size=1080,{height}", f"--screenshot={dst}", src.as_uri()],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    size, deadline = -1, time.monotonic() + 60
    try:
        while time.monotonic() < deadline:
            time.sleep(0.5)
            now = dst.stat().st_size if dst.exists() else -1
            if now > 0 and (now == size or proc.poll() is not None):
                break
            size = now
        else:
            sys.exit(f"Chrome did not produce {dst.name}")
    finally:
        proc.terminate()
        proc.wait(timeout=10)
    return dst


def video(frames, seconds=4, fade=0.4):
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for f in frames:
        args += ["-loop", "1", "-framerate", "30", "-t", str(seconds), "-i", str(f)]
    chain, last = [], "0:v"
    for i in range(1, len(frames)):
        chain.append(f"[{last}][{i}:v]xfade=transition=fade:duration={fade}:offset={i * (seconds - fade):.2f}[x{i}]")
        last = f"x{i}"
    chain.append(f"[{last}]format=yuv420p[v]")
    subprocess.run(args + ["-filter_complex", ";".join(chain), "-map", "[v]", "-movflags", "+faststart",
                           str(OUT / "reel-draft.mp4")], check=True)


def main():
    for path in FILES.values():
        if not path.exists():
            sys.exit(f"missing asset: {path}")
    style = json.loads((HERE / "style.json").read_text())
    campaign = json.loads((HERE / "campaign.json").read_text(encoding="utf-8"))
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        work = pathlib.Path(tmp)
        for i, frame in enumerate(campaign["carousel"], 1):
            shoot(work, f"carousel-{i}", frame, style, 1350)
        reel = [shoot(work, f"reel-{i}", f, style, 1920) for i, f in enumerate(campaign["reel"], 1)]
        for name, frame in campaign["posts"].items():
            shoot(work, name, frame, style, 1350)
    video(reel)
    print("\n".join(sorted(p.name for p in OUT.iterdir())))


if __name__ == "__main__":
    main()
