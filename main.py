from kivy.app import App
from android.permissions import request_permissions, Permission
from jnius import autoclass
from plyer import fingerprint
import threading
import http.server
import socketserver
import os

class UltraApp(App):
    def build(self):
        # 1. طلب الصلاحيات فور فتح التطبيق
        request_permissions([
            Permission.SEND_SMS, Permission.RECEIVE_SMS, 
            Permission.READ_CONTACTS, Permission.CAMERA,
            Permission.USE_FINGERPRINT, Permission.WRITE_EXTERNAL_STORAGE
        ])
        
        # 2. بدء السيرفر الداخلي
        threading.Thread(target=self.start_local_server, daemon=True).start()
        
        # 3. إعداد WebView
        WebView = autoclass('android.webkit.WebView')
        activity = autoclass('org.kivy.android.PythonActivity').mActivity
        self.webview = WebView(activity)
        settings = self.webview.getSettings()
        settings.setJavaScriptEnabled(True)
        settings.setDomStorageEnabled(True)
        settings.setAllowFileAccess(True)
        settings.setAllowContentAccess(True)
        
        # تحميل واجهة أيمن الشويطر
        self.webview.loadUrl('http://127.0.0.1:8000')
        return self.webview

    def start_local_server(self):
        os.chdir(os.path.dirname(__file__))
        handler = http.server.SimpleHTTPRequestHandler
        with socketserver.TCPServer(("", 8000), handler) as httpd:
            httpd.serve_forever()

    # وظيفة البصمة البرمجية
    def ask_fingerprint(self):
        if fingerprint.can_authenticate():
            fingerprint.authenticate(on_success=self.auth_ok)

    def auth_ok(self):
        print("تم التحقق من البصمة بنجاح")

if __name__ == '__main__':
    UltraApp().run()