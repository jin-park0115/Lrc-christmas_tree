import time
from music_player import MusicPlayer
from visuals import Visuals

def run():
    p = MusicPlayer()
    v = Visuals()

    p.load_music("christmas_song.mp3")
    p.load_lrc("christmas_song.lrc")

    frame_count = 0

    try:
        while True:
            v.clear()

            if frame_count % 2 == 0:
                snow = v.update_snow()
            else:
                snow = v.snow_layers # 이전 눈 상태 유지

            for s in snow:
                print(f"    {s}")

            # 트리와 가사 가져오기
            tree = v.get_decorated_tree()
            lyric = p.get_current_lyric()

            # 트리 출력 및 가사 배치
            for i, line in enumerate(tree):
                # 트리의 중간 지점(5번째 줄) 옆에 가사 표시
                if i == 5:
                    print(f"  {line}    {lyric}")
                else:
                    print(f"  {line}")

            time.sleep(0.3)
            frame_count += 1

    except KeyboardInterrupt:
        p.stop()
        print("\n메리 크리스마스! 프로그램을 종료합니다. 🎅")

if __name__ == "__main__":
    run()