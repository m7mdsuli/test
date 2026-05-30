#!/usr/bin/env python3
"""
Arabic Video Script Agent — وكيل السكريبتات العربية
Powered by aiXplain + Google Drive

Usage:
  python main.py                        # fetch news → write 1 script (short + long)
  python main.py --type short           # Reels/Shorts only
  python main.py --type long            # YouTube/LinkedIn only
  python main.py --topic "موضوع محدد"  # skip news fetch, write on this topic
  python main.py --count 3              # generate 3 scripts from fetched news
"""

import argparse
import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agent.news_fetcher import fetch_trending_topics
from agent.script_writer import write_script, extract_title
from agent.drive_manager import DriveManager
import config

console = Console()

PLATFORM_LABELS = {
    "short": "Instagram / YouTube Shorts",
    "long": "YouTube / LinkedIn",
    "both": "Instagram + YouTube + LinkedIn",
}


def check_config():
    missing = []
    if not config.AIXPLAIN_API_KEY:
        missing.append("AIXPLAIN_API_KEY")
    if not config.MOHAMMADMHSULIMAN_SKILL_ID:
        missing.append("MOHAMMADMHSULIMAN_SKILL_ID")
    if missing:
        console.print(f"[red]❌ Missing env vars: {', '.join(missing)}[/red]")
        console.print("[dim]Copy .env.example → .env and fill in the values.[/dim]")
        sys.exit(1)


def parse_args():
    p = argparse.ArgumentParser(description="Arabic Video Script Agent")
    p.add_argument("--type", choices=["short", "long", "both"], default="both")
    p.add_argument("--topic", type=str, help="Skip news fetch; write about this topic")
    p.add_argument("--count", type=int, default=1, help="Number of scripts to generate")
    return p.parse_args()


def main():
    args = parse_args()
    check_config()

    console.print(Panel(
        "[bold blue]🎬 وكيل السكريبتات العربية[/bold blue]\n"
        "[dim]aiXplain × mohammadmhsuliman × Google Drive[/dim]",
        border_style="blue",
        expand=False,
    ))

    # ── Google Drive setup ────────────────────────────────────────────────────
    console.print("\n[yellow]⚙️  Connecting to Google Drive...[/yellow]")
    drive = DriveManager()
    existing_topics = drive.get_existing_topics()
    console.print(
        f"[green]✅ Google Drive ready[/green]  "
        f"[dim]({len(existing_topics)} topics already covered)[/dim]"
    )

    # ── Topic selection ───────────────────────────────────────────────────────
    if args.topic:
        topic_contexts = [args.topic]
        console.print(f"\n[cyan]📌 Using provided topic: {args.topic}[/cyan]")
    else:
        console.print("\n[yellow]🔍 Fetching latest AI + tech news...[/yellow]")
        raw_news = fetch_trending_topics()
        console.print("[green]✅ News fetched[/green]")
        console.print(Panel(raw_news, title="📰 أخبار وترندات", border_style="green"))
        # Feed the entire research blob as context — the script agent picks the best angle
        topic_contexts = [raw_news] * args.count

    # ── Script generation loop ────────────────────────────────────────────────
    results = []
    for i, topic_ctx in enumerate(topic_contexts[:args.count], 1):
        console.print(
            f"\n[yellow]✍️  Writing script {i}/{min(args.count, len(topic_contexts))}...[/yellow]"
        )

        scripts = write_script(
            topic=topic_ctx,
            script_type=args.type,
            existing_topics=existing_topics,
        )

        # Extract title from whichever script was generated
        raw_title_source = scripts.get("short") or scripts.get("long") or ""
        title = extract_title(raw_title_source)

        console.print(f"[dim]   Title: {title}[/dim]")
        console.print("[yellow]📄 Creating Google Doc...[/yellow]")

        doc_url = drive.create_script_doc(
            title=title,
            short_script=scripts.get("short"),
            long_script=scripts.get("long"),
        )

        platform = PLATFORM_LABELS.get(args.type, "الكل")
        drive.log_script(title, args.type, platform, doc_url)

        # Track locally so same run doesn't repeat
        existing_topics.append(title)
        results.append({"title": title, "type": args.type, "url": doc_url})

        console.print(f"[green]✅ Saved → {doc_url}[/green]")

    # ── Summary ───────────────────────────────────────────────────────────────
    table = Table(title="📊 Scripts Generated", show_header=True, header_style="bold blue")
    table.add_column("العنوان", style="cyan", max_width=55)
    table.add_column("النوع", style="green", max_width=15)
    table.add_column("الرابط", style="blue")

    for r in results:
        table.add_row(r["title"], r["type"], r["url"])

    console.print("\n", table)
    console.print(
        f"\n[bold green]🎉 Done! {len(results)} script(s) saved to Google Drive.[/bold green]"
    )


if __name__ == "__main__":
    main()
