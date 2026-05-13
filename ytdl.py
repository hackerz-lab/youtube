import os
import yt_dlp
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = f'''
{Fore.RED}
██╗   ██╗ ██████╗ ██╗   ██╗████████╗██╗   ██╗██████╗ ███████╗
╚██╗ ██╔╝██╔═══██╗██║   ██║╚══██╔══╝██║   ██║██╔══██╗██╔════╝
 ╚████╔╝ ██║   ██║██║   ██║   ██║   ██║   ██║██████╔╝█████╗
  ╚██╔╝  ██║   ██║██║   ██║   ██║   ██║   ██║██╔══██╗██╔══╝
   ██║   ╚██████╔╝╚██████╔╝   ██║   ╚██████╔╝██████╔╝███████╗
   ╚═╝    ╚═════╝  ╚═════╝    ╚═╝    ╚═════╝ ╚═════╝ ╚══════╝

{Fore.CYAN}Created By Martin
{Style.RESET_ALL}
'''


def clear():
    os.system('clear')


def get_formats(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info


def show_video_formats(formats):
    print(f"\n{Fore.YELLOW}Available Video Qualities:{Style.RESET_ALL}\n")

    seen = set()

    for f in formats:
        height = f.get('height')
        fps = f.get('fps')
        ext = f.get('ext')
        format_id = f.get('format_id')

        if height and ext == 'mp4':
            label = f"{height}p"

            if fps and fps >= 50:
                label += " 60FPS"

            key = (height, fps)

            if key not in seen:
                seen.add(key)
                print(f"[{format_id}] {label}")


def download_video(url, format_id):
    ydl_opts = {
        'format': f'{format_id}+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': '%(title)s.%(ext)s',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def download_mp3(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def main():
    clear()
    print(BANNER)

