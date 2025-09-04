import telegram
import asyncio
import getjson
import time
from datetime import datetime
import os 

CHECK_INTERVAL = 60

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

def notice_interpark_new_concert_message(report: InterparkConcertInfo) -> str:
    return (
        f"[🐞 인터파크 콘서트 알림 봇]\n"
        f"\n"
        f"인터파크 콘서트 게시판에 새로운 콘서트가 등록되었습니다.\n"
        f"\n"
        f"- 제목: {report.title}\n"
        f"- 콘서트예정일: {report.openDateStr}\n"
        f"- 유저 ID: {report.venueName}\n"
        f"- 닉네임: {report.goodsGenreEngStr}\n"
        f"- 제목: {report.goodsRegionStr}\n"
        f"- 내용: {report.openTypeStr}\n"
        f"- 번호: {report.goodsSeatTypeStr}\n"
        f"- 게시물등록일: {report.createdAt}\n"
        f"\n"
        f"🔗 홈페이지 접속 후 확인하세요. URL: https://tickets.interpark.com\n"
    )


async def main():
    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("CHAT_ID")
    bot = telegram.Bot(token)

    prevInterparkConcertInfo = getjson.get_latest_json_data()
    if prevInterparkConcertInfo is None:
        # do nothing
        while True: 
            time.sleep(CHECK_INTERVAL)
            prevInterparkConcertInfo = getjson.get_latest_json_data()
            if prevInterparkConcertInfo is not None:
                break
            else:
                continue
    else :
        message = notice_interpark_new_concert_message(prevInterparkConcertInfo)
        await bot.send_message(chat_id, message)

    while True :
         time.sleep(CHECK_INTERVAL)
         InterparkConcertInfo = getjson.get_latest_json_data()
         if InterparkConcertInfo is None:
            continue
         prev_created_time = datetime.fromisoformat(prevInterparkConcertInfo.createdAt)
         current_created_time = datetime.fromisoformat(InterparkConcertInfo.createdAt)

         if (prev_created_time < current_created_time):
             message = notice_interpark_new_concert_message(InterparkConcertInfo)
             await bot.send_message(chat_id, message)
             prevInterparkConcertInfo = InterparkConcertInfo
         
# asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
asyncio.run(main())
