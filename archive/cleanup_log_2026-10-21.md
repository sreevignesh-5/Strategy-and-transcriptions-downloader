# Cleanup log, 21 Oct 2026

The user asked for one deep check before deleting anything, then: "don't delete the audios, don't delete the vocals; other than that, you can delete everything".

**Before deleting**, a fresh clone of GitHub (commit `0009317`, 274 files) was compared with every file below:
- 58 files were exact copies or the same text.
- 8 files differ on purpose:
  - the playbook has repo paths instead of laptop paths;
  - song lyrics were removed from the Jana Nayagan transcripts;
  - the pipeline scripts were moved to `tools/tanglish_whisper/`;
  - dashes were replaced in the decode notes.
- 2 files were improved versions: the runbook and the Tanglish instructions. Every old line is still there, reworded.
- The old chat-1 scratchpad had nothing missing. The only files not copied were:
  - a third-party tool clone (public at github.com/roundyyy/yt-bulk-subtitles-downloader);
  - empty task files;
  - test transcripts whose names were too long for Windows. The same videos are in `thinkschool/ThinkSchool_Transcripts_199.md`.

**How it was deleted:**
- Software and caches that rebuild themselves were deleted permanently: the Python environments, the AI models and the pip cache.
- Project data files went to the **Windows Recycle Bin**, so they can be restored. Empty the Recycle Bin only when you are happy that GitHub has everything.

| Result | Path | Size |
|---|---|---|
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\Desktop\Transcription download\.venv | 2358.8 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\Desktop\Transcription download\.venv-demucs | 4432.6 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\Desktop\Transcription download\tanglish_pipeline\__pycache__ | 0 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\Desktop\Transcription download\err.log | 0 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\.cache\huggingface\hub\models--Systran--faster-whisper-large-v3 | 2947.7 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\.cache\huggingface\hub\models--Systran--faster-whisper-medium | 1459.7 MB |
| deleted (permanent, rebuildable) | C:\Users\sreev_91fm3um\.cache\huggingface\hub\models--adefossez--HTDemucs | 80.1 MB |
| emptied (permanent, re-downloads) | C:\Users\sreev_91fm3um\AppData\Local\pip\cache | 4892.9 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\ThinkSchool | 4.7 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\analysis | 0.2 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\raw | 0.3 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\tanglish | 0.1 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\tanglish_pipeline | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\YouTube_Transcript_Runbook.md | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\yt_transcripts.py | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Desktop\Transcription download\nukeit_all.tsv | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\ThinkSchool_199_CLAUDE_40K.md | 0.1 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\ThinkSchool_Analysis_and_Findings.md | 0.5 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\ThinkSchool_Transcripts_199.md | 3.7 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\ThinkSchool_Transcripts_199_context_optimized.md | 1.4 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\session-export-1792588424103.zip | 28.6 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\Anirudh Hukum Script.pdf | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\Nuke It Reels Topics.html | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\NukeIt Long Videos Topic.html | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\nuke.it._ - ALL 68 reels by views Tanglish.pdf | 0.1 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\nuke.it._ - first 18 reels Tanglish.pdf | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\nuke.it._ - top 20 reels by views Tanglish.pdf | 0 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\Downloads\Nuke assets\Insta saved html | 38.4 MB |
| moved to Recycle Bin | C:\Users\sreev_91fm3um\AppData\Local\Temp\claude\C--Sree-New-folder-Code-New-folder\aa4d0edc-e2b1-4609-8e55-32f9036a307b | 41 MB |
| KEPT | C:\Users\sreev_91fm3um\Desktop\Transcription download\audio | 89.8 MB |
| KEPT | C:\Users\sreev_91fm3um\Desktop\Transcription download\vocals | 489.5 MB |
| KEPT | C:\Users\sreev_91fm3um\Downloads\Nuke assets\auidos | 157.3 MB |

Free space on C: was 59.3 GB before and 75.2 GB after, so about 16 GB was freed.

## Kept on purpose (not touched)

- **Audio and vocals**, by the user's decision:
  - `Desktop\Transcription download\audio`
  - `Desktop\Transcription download\vocals`
  - `Downloads\Nuke assets\auidos`
  - every other audio or video file on the laptop
- **Claude's chat folders** in `~/.claude/projects` (chats 1-3 and an unrelated June chat). The app uses them. All 3 project chats are now on GitHub in `archive/chats/` and the `session-export-chat*` zips.
- **Claude's memory folders**, now synced with `docs/claude_memory/`.
- **`~/.cache/torch`** (178 MB of face-detection models). It belongs to another project.
- Everything else in Downloads, Desktop and `Temp\claude` (other projects and personal files).

## To restore something

1. Open the Recycle Bin.
2. Right-click the item and choose **Restore**.

Or download it again from GitHub (see `docs/MASTER_GUIDE.md`). To rebuild the tools, run `tools/setup_windows.ps1`.
