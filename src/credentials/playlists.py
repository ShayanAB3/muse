from googleapiclient.discovery import build

class Playlists:
    def __init__(self, creds) -> None:
        self.youtube = build("youtube", "v3", credentials=creds)

    def getMyPlaylists(self, part="snippet,contentDetails", mine=True, maxResults=50) -> list[dict]:
        request = self.youtube.playlists().list(
            part=part,
            mine=mine,
            maxResults=maxResults
        )   
        return request.execute()
    
    def getPlaylistId(self, id:str):
        pass