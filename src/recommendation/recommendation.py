import random
from src.models.music import Music

class Recommendation:
    def __init__(self, listMusic:list[Music]):
        self.listMusic = listMusic
    
    def getRecommendationMusic(self, count = 20) -> list[Music]:
        count = min(count, len(self.listMusic))
        return random.sample(self.listMusic, count)

    def getTopMusicListenMusic(self):
        
        return []