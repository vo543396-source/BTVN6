from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox
from PyQt6 import uic #Sử dụng để tải giao diện
from PyQt6 import QtWidgets
from PyQt6.QtCore import QUrl # Lấy đường dẫn
from PyQt6.QtGui import QDesktopServices # Mở trang web
import sys # Mở Terminal

# Tạo biến số global
register_users = {}

# Tạo giao diện Login 
class Login(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./BTVN/UI/Login.ui", self)

       

    

    

       

        



# Gọi giao diện 
if __name__ == "__main__":
    app = QApplication(sys.argv)
    LoginPage = Login()
    LoginPage.show()
    sys.exit(app.exec()) 