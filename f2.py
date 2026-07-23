import os
from PIL import Image

# 設定資料夾路徑
current_dir = os.path.dirname(os.path.abspath(__file__))
logo_path = os.path.join(current_dir, 'logo.png')
logo = Image.open(logo_path).convert("RGBA") # 確保 Logo 有透明度處理

# 1. 把 Logo 縮小一點，免得蓋滿整張圖
logo = logo.resize((100, 50)) 

# 2. 遍歷資料夾內的所有檔案
for filename in os.listdir(current_dir):
    # 只處理以 'asset_' 開頭的 jpg 檔案
    if filename.startswith('asset_') and filename.endswith('.jpg'):
        print(f"正在處理: {filename}")
        
        # 開啟底圖
        base_img = Image.open(os.path.join(current_dir, filename)).convert("RGBA")
        
        # 3. 貼上 Logo (放在右下角)
        # 計算位置：寬度-logo寬度-邊距，高度-logo高度-邊距
        x = base_img.width - logo.width - 10
        y = base_img.height - logo.height - 10
        
        base_img.paste(logo, (x, y), logo)
        
        # 4. 存檔 (你可以蓋掉舊的，或者存成新的)
        base_img.convert("RGB").save(os.path.join(current_dir, f"marked_{filename}"))

print("大功告成！所有方塊都已經蓋上你的貓頭鷹印記了。")