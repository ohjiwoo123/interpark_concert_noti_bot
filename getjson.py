import requests
import json 
from datetime import datetime

# 요청 보내기
def get_latest_json_data():
    url = "https://tickets.interpark.com/contents/api/open-notice/notice-list?goodsGenre=CONCERT&goodsRegion=ALL&offset=0&pageSize=25&sorting=CREATED_DESC"
    res = requests.get(url)
    if res.status_code == 200:
        if not res.json():
            return None
        else:
            json_data = res.json()
            latest_post = json_data[0]
    else:
        return None

    title = latest_post["title"]
    openDateStr = latest_post["openDateStr"]
    venueName = latest_post["venueName"]
    goodsGenreEngStr = latest_post["goodsGenreEngStr"]
    goodsRegionStr = latest_post["goodsRegionStr"]
    openTypeStr = latest_post["openTypeStr"]
    goodsSeatTypeStr = latest_post["goodsSeatTypeStr"]
    createdAt = latest_post["createdAt"]



    class InterparkConcertInfo:
        def __init__(self):
            self.title = 0
            self.openDateStr = 0
            self.venueName = 0
            self.goodsGenreEngStr = 0
            self.goodsRegionStr = 0
            self.openTypeStr = 0
            self.goodsSeatTypeStr = 0 
            self.createdAt = 0

    interparkConcertInfo = InterparkConcertInfo()
    interparkConcertInfo.title = title
    interparkConcertInfo.openDateStr = openDateStr
    interparkConcertInfo.venueName = venueName
    interparkConcertInfo.goodsGenreEngStr = goodsGenreEngStr
    interparkConcertInfo.goodsRegionStr = goodsRegionStr
    interparkConcertInfo.openTypeStr = openTypeStr
    interparkConcertInfo.goodsSeatTypeStr = goodsSeatTypeStr
    interparkConcertInfo.createdAt = createdAt

    return interparkConcertInfo

# get_latest_json_data()
