import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

app = FastAPI()

# 오디오 파일이 저장된 경로
AUDIO_DIR = "./audios"
audio_list = ['JK-intro-callingYH!','JK-GoStraight','JK-DontStopKeepGoing','JK-Continue','JK-OpenLeftDoor','JK-NotThere','JK-QR']
@app.get("/audio/{file_id}")
async def get_audio(file_id: int):
    # 1, 2, 3, 4 값만 허용
    if file_id not in [0, 1, 2, 3, 4, 5, 6]:
        raise HTTPException(status_code=404, detail="오디오 파일을 찾을 수 없습니다. (1~4 사이의 값을 입력하세요)")

    # 파일 확장자는 실제 파일에 맞춰 수정하세요 (예: .mp3, .wav)
    file_path = os.path.join(AUDIO_DIR, f"{audio_list[file_id]}.wav")

    # 파일이 실제로 존재하는지 확인
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="서버에 해당 파일이 존재하지 않습니다.")

    # 파일 반환 (media_type은 브라우저에서 바로 재생 가능하도록 설정)
    return FileResponse(path=file_path, media_type="audio/mpeg", filename=f"{audio_list[file_id]}.wav")