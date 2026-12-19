import subprocess

with open("list.txt", "w", encoding="utf-8") as f:
    for num in range(800, 836):
        # 直接格式化 4位：800 → 0800
        fname = f"wl{num:04d}.mp3"
        f.write(f"file '{fname}'\n")

cmd = [
    "ffmpeg",
    "-f", "concat",
    "-safe", "0",
    "-i", "list.txt",
    "-c:a", "libmp3lame",
    "-b:a", "192k",
    "all_wl.mp3"
]

subprocess.run(cmd, check=True)
print("合并完成：all_wl.mp3")
