import sys, time, random
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QLabel, QMenu
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap
from pynput import mouse

# ---------------- SETTINGS ----------------
IDLE_TIME = 30
MESSAGES = [
    "aha! I see you!👀",
    "Come back 🥺",
    "🫗drink wottoorr🫗",
    "hi there!😆😊",
    "take a break 😵‍",
    "Focus!"
]
# ------------------------------------------

class PixelPet(QLabel):
    def __init__(self):
        super().__init__()

        asset_dir = Path(__file__).resolve().parent / "images"

        self.last_move = time.time()
        self.awake = True
        self.frame = 0

        # Load images
        self.awake_images = [str(asset_dir / f"Awake{i}.PNG") for i in range(1, 4)]
        self.sleep_images = [str(asset_dir / f"Sleep{i}.PNG") for i in range(1, 4)]
        
        # Custom awake animation sequence (1→3→1→2→3→1...)
        self.awake_sequence = [0, 2, 0, 1, 2]  # Indices: 0=awake1, 1=awake2, 2=awake3

        self.setPixmap(QPixmap(self.awake_images[0]))
        self.setScaledContents(True)
        self.setFixedSize(100, 100)

        # Window settings
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)

        self.move(100, 100)
        self.show()

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_state)
        self.timer.start(500)  # Update every 500ms for animation
        
        # Message timer (every 1 minute)
        self.msg_timer = QTimer()
        self.msg_timer.timeout.connect(self.test_message)
        self.msg_timer.start(60000)  # 1 minute in milliseconds

    # -------- PET STATE --------
    def update_state(self):
        # Cycle through images for animation
        if self.awake:
            frame_index = self.awake_sequence[self.frame % len(self.awake_sequence)]
            self.setPixmap(QPixmap(self.awake_images[frame_index]))
        else:
            self.frame = (self.frame + 1) % len(self.sleep_images)
            self.setPixmap(QPixmap(self.sleep_images[self.frame]))
        
        self.frame += 1
        
        if time.time() - self.last_move > IDLE_TIME:
            self.sleep()
        else:
            self.wake()

    def sleep(self):
        if self.awake:
            self.awake = False
            self.frame = 0

    def wake(self):
        if not self.awake:
            self.awake = True
            self.frame = 0
            self.show_message(random.choice(MESSAGES))

    # -------- SPEECH BUBBLE --------
    def show_message(self, text):
        self.current_bubble = QLabel(self)  # Setting 'self' as parent helps style inheritance
        self.current_bubble.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.current_bubble.setAttribute(Qt.WA_TranslucentBackground)

        # Use HTML styling for the text
        styled_html = f"""
        <div style='color: black;
                    font-family: Arial;
                    font-weight: bold;
                    text-align: center;'>
            {text}
        </div>
        """
        self.current_bubble.setText(styled_html)
        self.current_bubble.setAlignment(Qt.AlignCenter)

        # Strict CSS formatting
        self.current_bubble.setStyleSheet("""
            QLabel {
                background-color: #FFD700;
                border: 2px solid #000000;
                border-radius: 10px;
                padding: 5px;
                color: white; 
            }
        """)

        self.current_bubble.adjustSize()

        # Position it
        pet_pos = self.frameGeometry().topLeft()
        self.current_bubble.move(
            pet_pos.x() + 5,
            pet_pos.y() - self.current_bubble.height() - 5
        )

        self.current_bubble.show()
        QTimer.singleShot(3000, self.current_bubble.hide)

    def test_message(self):
        if self.awake:
            self.show_message(random.choice(MESSAGES))

    # -------- DRAGGING --------
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
        elif event.button() == Qt.RightButton:
            # Show context menu on right-click
            self.show_context_menu(event.globalPos())
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_pos)
            event.accept()

    # -------- CONTEXT MENU --------
    def show_context_menu(self, pos):
        menu = QMenu(self)
        exit_action = menu.addAction("Exit Pet")
        exit_action.triggered.connect(self.exit_pet)
        menu.exec_(pos)

    def exit_pet(self):
        QApplication.quit()


# -------- TRACK MOUSE --------
def on_move(x, y):
    global pet
    if pet is not None:
        pet.last_move = time.time()

# -------- MAIN --------
if __name__ == '__main__':
    app = QApplication(sys.argv)
    pet = PixelPet()
    listener = mouse.Listener(on_move=on_move)
    listener.start()
    sys.exit(app.exec_())
