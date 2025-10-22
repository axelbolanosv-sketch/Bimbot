import os
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QMovie, QAction
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QHBoxLayout, QLineEdit, QPushButton,
                               QTextEdit, QFrame, QFileDialog, QSplitter, QMenuBar, QMessageBox)

from .chat import ask_openai
from .whisper import transcribe_audio
from .key_manager import get_api_key, set_api_key, delete_api_key
from .app_extras import prompt_api_key

class ChatWorker(QThread):
    finished = Signal(str)
    error = Signal(str)
    def __init__(self, text:str): super().__init__(); self.text=text
    def run(self):
        try:
            self.finished.emit(ask_openai(self.text))
        except Exception as e:
            self.error.emit(str(e))

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.dark=False; self.setProperty("dark", False)
        self.setWindowTitle("NowenBot"); self.setMinimumSize(1000,650)

        # Styles
        qss = os.path.join(os.path.dirname(__file__), "assets", "styles.qss")
        with open(qss, "r", encoding="utf-8") as f: self.setStyleSheet(f.read())

        # Menu bar
        self.menuBar = QMenuBar()
        ayudaMenu = self.menuBar.addMenu("Ayuda")
        setKeyAct = QAction("Configurar API key…", self); setKeyAct.triggered.connect(lambda: prompt_api_key(self)); ayudaMenu.addAction(setKeyAct)
        delKeyAct = QAction("Borrar API key", self); delKeyAct.triggered.connect(self.clear_key); ayudaMenu.addAction(delKeyAct)
        aboutAct = QAction("Acerca de", self); aboutAct.triggered.connect(lambda: QMessageBox.information(self,"Nowenbot","Asistente Nowen — Python Desktop")); ayudaMenu.addAction(aboutAct)

        title=QLabel("NowenBot"); title.setStyleSheet("font-size:38px;font-weight:800;color:#2a46d4;")
        subtitle=QLabel("Tu asistente inteligente con estilo 💫"); subtitle.setStyleSheet("color:#6b738f;margin-bottom:8px;")
        top=QVBoxLayout(); top.addWidget(self.menuBar); top.addWidget(title,0,Qt.AlignHCenter); top.addWidget(subtitle,0,Qt.AlignHCenter)

        self.themeBtn=QPushButton("🌙 Oscuro"); self.themeBtn.clicked.connect(self.toggle_theme)
        themeWrap=QHBoxLayout(); themeWrap.addStretch(1); themeWrap.addWidget(self.themeBtn)

        chatFrame=QFrame(objectName="Glass"); chatLay=QVBoxLayout(chatFrame)
        self.history=QTextEdit(); self.history.setReadOnly(True)
        self.entry=QLineEdit(); self.entry.setPlaceholderText("Escribe tu mensaje…")
        sendBtn=QPushButton("Enviar ➤"); sendBtn.clicked.connect(self.handle_send)
        bar=QHBoxLayout(); bar.addWidget(self.entry,1); bar.addWidget(sendBtn)
        chatLay.addWidget(self.history,1); chatLay.addLayout(bar)

        rightFrame=QFrame(objectName="Glass"); rightLay=QVBoxLayout(rightFrame)
        avatar=QLabel(alignment=Qt.AlignCenter)
        movie=QMovie(os.path.join(os.path.dirname(__file__),"assets","avatar.gif")); avatar.setMovie(movie); movie.start()
        rightLay.addWidget(avatar,1)
        pickAudio=QPushButton("🎙️ Transcribir audio (Whisper)"); pickAudio.clicked.connect(self.pick_audio); rightLay.addWidget(pickAudio)

        split=QSplitter(Qt.Horizontal); split.addWidget(chatFrame); split.addWidget(rightFrame); split.setSizes([700,300])

        root=QVBoxLayout(self); root.addLayout(top); root.addLayout(themeWrap); root.addWidget(split,1)

        if not get_api_key():
            prompt_api_key(self)

    def append_msg(self, role:str, content:str):
        who="Tú" if role=="user" else "Nowenbot"
        self.history.append(f"<p><b>{who}:</b> {content}</p>")

    def handle_send(self):
        text=self.entry.text().strip()
        if not text: return
        self.entry.clear(); self.append_msg("user", text)
        self.worker=ChatWorker(text)
        self.worker.finished.connect(lambda r:self.append_msg("assistant", r))
        self.worker.error.connect(lambda e:self.append_msg("assistant", f"Error: {e}"))
        self.worker.start()

    def toggle_theme(self):
        self.dark=not self.dark; self.setProperty("dark", self.dark); self.style().unpolish(self); self.style().polish(self)
        self.themeBtn.setText("☀️ Claro" if self.dark else "🌙 Oscuro")

    def pick_audio(self):
        path,_=QFileDialog.getOpenFileName(self,"Selecciona audio","","Audio Files (*.wav *.mp3 *.webm)")
        if not path: return
        text=transcribe_audio(path); self.append_msg("assistant", f"[Whisper] {text}")

    def clear_key(self):
        delete_api_key()
        QMessageBox.information(self, "Hecho", "API key eliminada. Configúrala de nuevo cuando gustes.")
