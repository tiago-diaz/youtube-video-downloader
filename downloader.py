from yt_dlp import YoutubeDL

def select_quality(url):
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
        except:
            return ''
        
        print(f'Video: {info["title"]}\n')

        resolutions = set()

        for fmt in info['formats']:
            if fmt.get('ext') != 'mp4':
                continue

            res = fmt.get('height')
            if res:
                resolutions.add(res)

        resolutions = sorted(resolutions)

        print('Available resolutions:')
        for i, res in enumerate(resolutions, 0):
            print(f'{i}. {res}p - mp4')

        while True:
            choice = input('\nSelect video quality [q to quit]: ')

            if choice.lower() == 'q':
                return ''

            if not choice.isdigit():
                print('Option must be a non-negative number. Please try again.')
                continue

            choice = int(choice)
            if choice >= len(resolutions):
                print('Invalid choice. Please try again.')
            else:
                return resolutions[choice]

def confirm_download(quality):
    while True:
        choice = input(f'Download video in {quality}p? [y/n]: ')

        if choice.lower() == 'n':
            return False
        elif choice.lower() in ['y', '']:
            return True
        
        print('Please enter a valid choice.')

def download_video(url, quality):
    ydl_opts = {
        'format': f'bestvideo[height<={quality}]+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': '%(title)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def main():
    print('--- Youtube Video Downloader ---\n')
    while True:
        url = input('Enter video URL [q to quit]: ')
        if url.lower() == 'q': break

        quality = select_quality(url)

        if not quality:
            print('Download cancelled.')
            continue

        if not confirm_download(quality):
            print('Download cancelled.')
            continue

        download_video(url, quality)

        print('Download completed successfully!')

if __name__ == '__main__':
    main()