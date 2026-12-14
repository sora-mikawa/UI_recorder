import sys, os, threading
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QDialog, QScrollArea
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt
import recorder, player
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SAVE_DIR = str(BASE_DIR)

class ImageViewer(QDialog):
    """スクリーンショットビューア（原寸表示＋スクロール＋ホイールズーム）"""
    def __init__(self, image_path):
        super().__init__()
        self.setWindowTitle("スクリーンショット表示.")
        self.resize(800, 600)

        # スクロールエリアを準備.
        self.scroll = QScrollArea(self)
        self.scroll.setWidgetResizable(True)

        # 画像ラベル
        self.label = QLabel()
        self.pixmap = QPixmap(image_path)
        self.label.setPixmap(self.pixmap)
        self.label.setAlignment(Qt.AlignCenter)

        self.scroll.setWidget(self.label)

        layout = QVBoxLayout(self)
        layout.addWidget(self.scroll)

        # 拡大率
        self.scale_factor = 1.0

    def wheelEvent(self, event):
        """ホイールでズーム"""
        if event.angleDelta().y() > 0:
            self.scale_factor *= 1.2  # 拡大
        else:
            self.scale_factor /= 1.2  # 縮小

        self.update_image()

    def update_image(self):
        if not self.pixmap.isNull():
            new_size = self.pixmap.size() * self.scale_factor
            scaled = self.pixmap.scaled(
                new_size,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
            self.label.setPixmap(scaled)



class RecorderApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("UI Recorder")

        # 画面右上に配置（幅300, 高さ380）
        screen = QApplication.primaryScreen().availableGeometry()
        self.setGeometry(screen.width()-340, 50, 320, 380)

        # スタイルシート
        self.setStyleSheet("""
            QWidget {
                background-color: #f0f0f0;
                font-family: 'Segoe UI';
                font-size: 11pt;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border-radius: 8px;
                padding: 8px 12px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QLabel#statusLabel {
                color: #333333;
                font-weight: bold;
            }
            QLabel#thumbLabel {
                border: 2px solid #aaa;
                border-radius: 6px;
                background-color: white;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(15, 15, 15, 15)

        # サムネイル表示
        self.thumb_label = QLabel("サムネイルなし")
        self.thumb_label.setAlignment(Qt.AlignCenter)
        self.thumb_label.setObjectName("thumbLabel")
        self.thumb_label.setFixedSize(260, 180)
        self.thumb_label.mousePressEvent = self.show_full_image
        self.screenshot_path = os.path.join(SAVE_DIR, "screenshot_start.png")
        self.update_thumbnail()
        layout.addWidget(self.thumb_label)

        # ステータスラベル
        self.label = QLabel("操作記録・再生ツール")
        self.label.setObjectName("statusLabel")
        layout.addWidget(self.label)

        # 記録ボタン
        rec_btn = QPushButton("🎥 記録開始")
        rec_btn.clicked.connect(self.start_recording)
        layout.addWidget(rec_btn)

        # 再生ボタン
        play_btn = QPushButton("▶ 再生開始")
        play_btn.clicked.connect(self.start_playback)
        layout.addWidget(play_btn)

        # ループ再生ボタン
        loop_btn = QPushButton("▶∞ 無限再生")
        loop_btn.setStyleSheet("""
            background-color: #4CAF50;  /* 背景色は緑のまま */
            color: #FFFF00;            /* 文字色を赤色に */
            border-radius: 8px;
            padding: 8px 12px;
        """)
        loop_btn.clicked.connect(lambda: self.start_playback(loop=True))
        layout.addWidget(loop_btn)

        self.setLayout(layout)


    def update_thumbnail(self):
        """サムネイル更新"""
        if os.path.exists(self.screenshot_path):
            pixmap = QPixmap(self.screenshot_path).scaled(
                250, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation
            )
            self.thumb_label.setPixmap(pixmap)
        else:
            self.thumb_label.setText("サムネイルなし")

    def show_full_image(self, event):
        """サムネイルクリックでフルサイズ表示"""
        if os.path.exists(self.screenshot_path):
            viewer = ImageViewer(self.screenshot_path)
            viewer.exec()

    def start_recording(self):
        self.label.setText("記録中…ESCで終了")

        def run(): 
            path = recorder.record(SAVE_DIR)
            self.label.setText(f"✅ 記録完了: {path}")
            self.update_thumbnail()

        threading.Thread(target=run, daemon=True).start()

    def start_playback(self,loop=False):
        self.label.setText("再生中…")

        def run():
            path = os.path.join(SAVE_DIR, "events.json")
            try:
                if loop:
                    while True:
                        player.play(path)
                else:
                    player.play(path)
            except Exception as e:  # 全例外をキャッチ（FailSafe も含む）
                print(f"🛑 再生停止: {e}")
            finally:
                self.label.setText("✅ 再生完了")

        threading.Thread(target=run, daemon=True).start()


if __name__=="__main__":
    app = QApplication(sys.argv)
    win = RecorderApp()
    win.show()
    sys.exit(app.exec())
