from playwright.sync_api import sync_playwright
import os

def before_all(context):
    context.playwright = sync_playwright().start()
    # headless=False เพื่อให้เราเห็น Browser เด้งขึ้นมา (เปลี่ยนเป็น True ถ้าไม่อยากเห็น)
    context.browser = context.playwright.chromium.launch(headless=False, slow_mo=500)
    
    # Create screenshots directory if it doesn't exist
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")
    
    context.screenshot_counter = 0

def after_all(context):
    context.browser.close()
    context.playwright.stop()

def before_scenario(context, scenario):
    # เปิด Tab ใหม่ทุกครั้งที่เริ่ม Scenario เพื่อความสะอาด (Isolation)
    context.page = context.browser.new_page()

def after_scenario(context, scenario):
    # Take screenshot after each scenario (for evidence)
    if hasattr(context, 'page') and context.page:
        context.screenshot_counter += 1
        filename = f"screenshots/scenario_{context.screenshot_counter}_{scenario.name.replace(' ', '_')}.png"
        context.page.screenshot(path=filename, full_page=True)
    
    context.page.close()