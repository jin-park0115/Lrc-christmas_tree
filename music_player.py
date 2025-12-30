import pygame
import re
import sys

class MusicPlayer:
    def __init__(self):
        pygame.mixer.init()
        self.lyrics = []

    def load_music(self, file_name):
        try:
            pygame.mixer.music.load(file_name)
            pygame.mixer.music.play(-1)
            return True
        except:
            return False

    def load_lrc(self, lrc_file):
        try:
            with open(lrc_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()
        except:
            return []

        parsed = []
        for line in lines:
            match = re.match(r'\[(\d+):(\d+)(\.\d+)?\](.*)', line)
            if match:
                ms = (int(match.group(1)) * 60 * 1000) + (int(match.group(2)) * 1000)
                if match.group(3): ms += int(float(match.group(3)) * 1000)
                parsed.append({'time': ms, 'text': match.group(4).strip()})
        parsed.sort(key=lambda x: x['time'])
        self.lyrics = parsed
        return self.lyrics

    def get_current_lyric(self):
        if not self.lyrics: return "🎵 Merry Christmas! 🎵"
        curr_ms = pygame.mixer.music.get_pos()
        text = ""
        for l in self.lyrics:
            if l['time'] <= curr_ms: text = l['text']
            else: break
        return text