from datetime import datetime

def get_current_time():
    # 現在時刻を取得して返す
    now = datetime.now()
    return {
        "hour" : now.hour,
        "minute" : now.minute
    }

def line_position():
    # 現在時刻から合計分数を返し、ラインの位置を描画
    
    now = datetime.now()
    return now.hour * 60 + now.minute
