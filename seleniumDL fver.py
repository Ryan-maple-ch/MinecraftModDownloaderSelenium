from selenium import webdriver 
import time
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
import os
username = os.getlogin()
download_path = os.path.join("C:\\Users", username, "AppData", "Roaming", ".minecraft", "mods")
chrome_options = Options()
chrome_options.add_experimental_option("prefs", {
    "download.default_directory": download_path,
    "download.prompt_for_download": False,
    "safebrowsing.enabled": True
})
Chrome_driver_path = os.path.join(os.getcwd(), "chromedriver.exe")
Service = Service(Chrome_driver_path) 
driver = webdriver.Chrome(service=Service, options=chrome_options)

driver.get("https://www.curseforge.com/minecraft/mc-mods/minecolonies/download/6419993")
print("已點擊MineColonies下載(つ´ω`)つ")    
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/astikor-carts-redux/download/5574685")
print("已點擊AstikorCarts Redux下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/geckolib/download/6333474")
print("已點擊GeckoLib下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/lets-do-farm-charm/download/6195373")
print("已點擊[Let's Do] Farm & Charm下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/mowzies-mobs/download/6452979")
print("已點擊Mowzie's Mobs下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/medieval-music/download/4612835")
print("已點擊Medieval Music[Forge/Fabric]下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/citadel/download/6002521")
print("已點擊Citadel下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/ice-and-fire-dragons/download/5633453")
print("已點擊Ice and Fire: Dragons下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/terrablender/download/6290448")
print("已點擊TerraBlender (Forge)下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/medieval-buildings/download/6352095")
print("已點擊Medieval Buildings - New Structures!下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/glitchcore/download/5787839")
print("已點擊GlitchCore下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/biomes-o-plenty/download/6364065")
print("已點擊Biomes O' Plenty下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/neoelfeos-medieval-pub-decoration/download/5997205")
print("已點擊Nef's Medieval decoration下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/realm-rpg-quests-rewards/download/5388398")
print("已點擊Realm RPG: Quests & Rewards下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/curios/download/6418456")
print("已點擊Curios API (Forge/NeoForge)下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/realm-rpg-fallen-adventurers/download/6058824")
print("已點擊Realm RPG: Fallen Adventurers下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/architectury-api/download/5137938")
print("已點擊Architectury API下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/lets-do-candlelight-farm-charm-compat/download/6195385")
print("已點擊[Let's Do] Candlelight - Farm&Charm Compat下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/lets-do-bakery-farm-charm-compat/download/6195381")
print("已點擊[Let's Do] Bakery - Farm&Charm Compat下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/lets-do-brewery/download/5427504")
print("已點擊Legacy: [Let's Do] Brewery下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/do-api/download/5468182")
print("已點擊[Let's Do] API下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/domum-ornamentum/download/6335390")
print("已點擊Domum Ornamentum下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/blockui/download/6368392")
print("已點擊BlockUI下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/structurize/download/6442202")
print("已點擊Structurize下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/what-are-they-up-to/download/6315241")
print("已點擊What Are They Up To (Watut)下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/towns-and-towers/download/4923828")
print("已點擊Towns and Towers下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/coroutil/download/5096038")
print("已點擊CoroUtil下載")
time.sleep(10)

driver.get("https://www.curseforge.com/minecraft/mc-mods/cristel-lib/download/5869180")
print("已點擊Cristel Libl下載")
time.sleep(10)

print("已全部下載完成(つ´ω`)つ")

driver.quit()
