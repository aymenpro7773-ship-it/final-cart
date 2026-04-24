from time import sleep
from jnius import autoclass

# ضمان بقاء الخدمة تعمل في الخلفية
PythonService = autoclass('org.kivy.android.PythonService')
if PythonService.mService:
    PythonService.mService.setAutoRestartService(True)

def auto_reply_engine():
    while True:
        # هنا يوضع كود مراقبة الرسائل القادمة والرد عليها
        print("رادار الأتمتة نشط...")
        sleep(5)

if __name__ == '__main__':
    auto_reply_engine()