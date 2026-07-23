import os
import time
from PIL import Image
import random

# 設定儲存路徑
current_dir = os.path.dirname(os.path.abspath(__file__))

def random_color():
    return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

print("生產線啟動中...按 Ctrl+C 可以隨時關閉它。")

try:
    # 這是一個無限迴圈，它會一直幫你生產大便色圖片
    while True:
        # 1. 產生檔名（加上時間確保唯一）
        filename = f"asset_{int(time.time())}.jpg"
        save_path = os.path.join(current_dir, filename)
        
        # 2. 畫圖並儲存
        img = Image.new('RGB', (200, 200), color=random_color())
        img.save(save_path)
        
        print(f"又產出一張新顏色: {filename}")
        
        # 3. 強制冷卻 2 秒，這就是你的保護機制
        time.sleep(2)

except KeyboardInterrupt:
    print("\n生產線已安全關閉。")