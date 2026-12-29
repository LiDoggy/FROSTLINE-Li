#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FROSTLINE Ice vs Fire Curling — Windows / macOS / Linux 一键自动准备脚本
自动完成：
  1. 若 screenshots/ 已有 >= 3 张达标截图，直接跳过 Playwright / Pillow 检查与安装
  2. 检查 Node.js 22+ 并运行 main.ts 校验生成 _out/dossier.json
  3. 初始化本地 Git 仓库并完成首次提交（受 .gitignore 保护，绝不提交私钥）
"""

from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
IMAGE_EXTS = {".jpg", ".jpeg", ".png"}


def run_cmd(cmd, env=None, capture=False):
    return subprocess.run(
        cmd,
        cwd=str(ROOT),
        env=env,
        text=True,
        capture_output=capture,
    )


def list_screenshots():
    shots_dir = ROOT / "screenshots"
    if not shots_dir.exists():
        return []
    return sorted(
        p for p in shots_dir.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS and p.stat().st_size > 1024
    )


def ensure_screenshots():
    existing = list_screenshots()
    if len(existing) >= 3:
        print(f"[1/3] 检测到 screenshots/ 已有 {len(existing)} 张真实截图，跳过 Playwright / Pillow 检查与安装。")
        return

    print("[1/3] 正在检查自动截图依赖 (playwright / pillow)...")
    try:
        import playwright  # noqa: F401
        import PIL  # noqa: F401
    except ImportError:
        print("      首次运行，正在自动安装 playwright 和 pillow，请稍候...")
        res = run_cmd([sys.executable, "-m", "pip", "install", "--quiet", "playwright", "pillow"])
        if res.returncode != 0:
            print("[警告] 安装依赖失败，你可以手动打开 game/index.html 截 3-4 张图放进 screenshots/。")
            return
        print("      正在下载 Chromium 浏览器内核（仅首次需要）...")
        res = run_cmd([sys.executable, "-m", "playwright", "install", "chromium"])
        if res.returncode != 0:
            print("[警告] Chromium 下载失败，你可以手动打开 game/index.html 截 3-4 张图放进 screenshots/。")
            return

    print("      正在启动无头浏览器自动试玩并截取 4 张真实高清图...")
    res = run_cmd([sys.executable, str(ROOT / "capture_screenshots.py")])
    if res.returncode == 0 and len(list_screenshots()) >= 3:
        print("[完成] 达标截图已保存到 screenshots/ 目录！")
    else:
        print("[警告] 自动截图未完全成功，请手动用 Chrome 打开 game/index.html 截 3-4 张图放进 screenshots/。")


def check_main_ts():
    print("\n[2/3] 正在检查 Node.js 并校验 main.ts 打包...")
    node = shutil.which("node")
    if not node:
        print("[提示] 未检测到 Node.js，请先安装 Node.js 22.18+ 后再运行 main.ts 校验。")
        return

    out_dir = ROOT / "_out"
    out_dir.mkdir(exist_ok=True)
    env = os.environ.copy()
    env["MAKEFUN_OUTPUT_DIR"] = str(out_dir)

    res = run_cmd([node, "main.ts"], env=env)
    dossier = out_dir / "dossier.json"
    if res.returncode == 0 and dossier.exists():
        size_kb = dossier.stat().st_size / 1024
        print(f"[完成] main.ts 校验通过，已生成 _out/dossier.json ({size_kb:.1f} KiB)！")
    else:
        print("[提示] main.ts 未通过校验，请确认 Node.js 版本 >= 22.18 后重试。")


def prepare_git():
    print("\n[3/3] 正在初始化本地 Git 仓库并提交（已通过 .gitignore 保护私钥与临时文件）...")
    git = shutil.which("git")
    if not git:
        print("[提示] 未检测到 Git，请先安装 Git for Windows 后再推送到 GitHub。")
        return

    if not (ROOT / ".git").exists():
        run_cmd([git, "init"])
    run_cmd([git, "branch", "-M", "main"])
    run_cmd([git, "add", "."])

    diff = run_cmd([git, "diff", "--cached", "--quiet"])
    if diff.returncode != 0:
        res = run_cmd([git, "commit", "-m", "FROSTLINE Ice vs Fire curling game"])
        if res.returncode == 0:
            print("[完成] 本地 Git 首次提交成功！")
        else:
            print("[提示] Git 提交需要配置用户名和邮箱（例如 git config user.name / user.email）。")
    else:
        print("[完成] 本地仓库已是最新提交状态。")


def main():
    print("=" * 56)
    print("  FROSTLINE Ice vs Fire Curling - 一键自动准备工具")
    print("=" * 56)
    print()

    try:
        ensure_screenshots()
        check_main_ts()
        prepare_git()
    except Exception as exc:
        print(f"\n[错误] 执行过程中遇到异常: {exc}")

    print("\n" + "=" * 56)
    print("全部本地准备工作已结束！你只剩最后 2 步：")
    print("  1. 在 GitHub (lidoggy) 新建公开仓库，推送当前文件夹。")
    print("  2. 打开 make.fun 赛事页填入仓库链接，用 Solana 钱包签名提交。")
    print("=" * 56)


if __name__ == "__main__":
    main()
    try:
        input("\n按回车键退出...")
    except EOFError:
        pass
