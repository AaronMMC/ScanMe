"""
First-run wizard shown when no API keys are configured.

Guides the user through:
1. Accepting the Privacy Policy and Terms & Conditions
2. Setting up an AI backend: Ollama (local), Groq (cloud), or Gemini (cloud).
"""
import threading
import webbrowser

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QGroupBox, QFrame, QCheckBox, QTextBrowser, QScrollArea
)
from PyQt6.QtCore import Qt, QTimer

from core.backends.ollama_backend import (
    is_ollama_running, check_model_available,
    pull_model, OLLAMA_MODEL
)
from ui.animated_widgets import WaveHeaderWidget


class FirstRunWizard(QDialog):
    def __init__(self, parent=None, terms_already_accepted=False):
        super().__init__(parent)
        self.setWindowTitle("Welcome to GridLens")
        self.setMinimumSize(520, 580)
        self._groq_key   = ""
        self._gemini_key = ""
        self._proceed    = False
        self._open_settings = False
        self._terms_already_accepted = terms_already_accepted
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(WaveHeaderWidget(
            "Welcome to GridLens",
            "Set up an AI backend to get started"
        ))

        content = QFrame()
        content.setStyleSheet("background: transparent;")
        cl = QVBoxLayout(content)
        cl.setContentsMargins(20, 16, 20, 16)
        cl.setSpacing(14)

        # ── Terms & Privacy acceptance (only on first launch) ────────────────
        if not self._terms_already_accepted:
            terms_grp = QGroupBox("Privacy Policy & Terms and Conditions")
            terms_lay = QVBoxLayout(terms_grp)
            terms_lay.setSpacing(8)

            terms_intro = QLabel(
                "Before using GridLens, you must review and accept our "
                "Privacy Policy and Terms and Conditions."
            )
            terms_intro.setWordWrap(True)
            terms_intro.setProperty("role", "muted")
            terms_lay.addWidget(terms_intro)

            # Scrollable terms display
            terms_text = QScrollArea()
            terms_text.setWidgetResizable(True)
            terms_text.setMaximumHeight(160)
            terms_text.setStyleSheet("""
                QScrollArea {
                    border: 1px solid #2A2060;
                    border-radius: 6px;
                    background: #08081A;
                }
            """)

            terms_browser = QTextBrowser()
            terms_browser.setOpenExternalLinks(True)
            terms_browser.setStyleSheet("""
                QTextBrowser {
                    background: #08081A;
                    color: #C0C0D0;
                    border: none;
                    padding: 8px;
                    font-size: 12px;
                    line-height: 1.4;
                }
                a { color: #7B68EE; }
            """)
            terms_browser.setHtml(self._get_terms_html())
            terms_text.setWidget(terms_browser)
            terms_lay.addWidget(terms_text)

            # Read More links
            links_row = QHBoxLayout()
            privacy_link = QPushButton("Read full Privacy Policy")
            privacy_link.setProperty("variant", "link")
            privacy_link.setCursor(Qt.CursorShape.PointingHandCursor)
            privacy_link.clicked.connect(
                lambda: webbrowser.open("https://github.com/AaronMMC/GridLens/blob/main/PRIVACY.md"))
            links_row.addWidget(privacy_link)

            terms_link = QPushButton("Read full Terms & Conditions")
            terms_link.setProperty("variant", "link")
            terms_link.setCursor(Qt.CursorShape.PointingHandCursor)
            terms_link.clicked.connect(
                lambda: webbrowser.open("https://github.com/AaronMMC/GridLens/blob/main/TERMS.md"))
            links_row.addWidget(terms_link)
            links_row.addStretch()
            terms_lay.addLayout(links_row)

            # Acceptance checkboxes
            self._privacy_cb = QCheckBox("I have read and accept the Privacy Policy")
            self._privacy_cb.setStyleSheet("font-size: 13px; spacing: 8px;")
            self._privacy_cb.stateChanged.connect(self._on_acceptance_changed)
            terms_lay.addWidget(self._privacy_cb)

            self._terms_cb = QCheckBox("I have read and accept the Terms and Conditions")
            self._terms_cb.setStyleSheet("font-size: 13px; spacing: 8px;")
            self._terms_cb.stateChanged.connect(self._on_acceptance_changed)
            terms_lay.addWidget(self._terms_cb)

            cl.addWidget(terms_grp)

        # ── Backend setup ───────────────────────────────────────────────────
        sub = QLabel(
            "The app needs at least one AI backend to extract data from images. "
            "Both options below are free."
        )
        sub.setWordWrap(True)
        sub.setProperty("role", "muted")
        cl.addWidget(sub)

        # Option 1: Ollama
        ol_running = is_ollama_running()
        model_ok   = check_model_available()

        ol_grp = QGroupBox("Option 1 — Ollama  (free, runs locally, no internet needed)")
        ol_lay = QVBoxLayout(ol_grp); ol_lay.setSpacing(8)

        if ol_running and model_ok:
            ol_lay.addWidget(QLabel("Ollama is running and the model is ready."))
        elif ol_running and not model_ok:
            ol_lay.addWidget(QLabel(
                f"Ollama is running but '{OLLAMA_MODEL}' is not downloaded yet (~5 GB)."))
            pull_btn = QPushButton(f"Download model  ({OLLAMA_MODEL})")
            pull_btn.clicked.connect(self._on_pull)
            ol_lay.addWidget(pull_btn)
            skip_btn = QPushButton("Skip — download later from Settings")
            skip_btn.setProperty("variant", "link")
            skip_btn.clicked.connect(self._on_skip_pull)
            ol_lay.addWidget(skip_btn)
            self._ol_status = QLabel("")
            ol_lay.addWidget(self._ol_status)
        else:
            ol_lay.addWidget(QLabel("Ollama was not detected on this machine."))
            inst_btn = QPushButton("Download Ollama  ->  ollama.com")
            inst_btn.setProperty("variant", "link")
            inst_btn.clicked.connect(lambda: webbrowser.open("https://ollama.com"))
            ol_lay.addWidget(inst_btn)
            self._ol_status = QLabel("")
            ol_lay.addWidget(self._ol_status)

        cl.addWidget(ol_grp)

        # Option 2: Groq
        gr_grp = QGroupBox("Option 2 — Groq API key  (free cloud tier, faster)")
        gr_lay = QVBoxLayout(gr_grp); gr_lay.setSpacing(8)
        gr_lay.addWidget(QLabel("Sign up for a free Groq key — no credit card required."))

        key_row = QHBoxLayout()
        self._groq_input = QLineEdit()
        self._groq_input.setPlaceholderText("gsk_...")
        key_row.addWidget(self._groq_input)
        get_btn = QPushButton("Get free key")
        get_btn.clicked.connect(lambda: webbrowser.open("https://console.groq.com"))
        key_row.addWidget(get_btn)
        gr_lay.addLayout(key_row)
        cl.addWidget(gr_grp)

        # Option 3: Gemini (Recommended)
        gm_grp = QGroupBox("Option 3 — Google Gemini API  (Recommended, best free vision tier)")
        gm_lay = QVBoxLayout(gm_grp); gm_lay.setSpacing(8)
        gm_lay.addWidget(QLabel("Sign up for a free Gemini key — highly accurate table extraction."))

        gm_key_row = QHBoxLayout()
        self._gemini_input = QLineEdit()
        self._gemini_input.setPlaceholderText("AIzaSy...")
        gm_key_row.addWidget(self._gemini_input)
        gm_get_btn = QPushButton("Get free key")
        gm_get_btn.clicked.connect(lambda: webbrowser.open("https://aistudio.google.com/app/apikey"))
        gm_key_row.addWidget(gm_get_btn)
        gm_lay.addLayout(gm_key_row)
        cl.addWidget(gm_grp)

        # ── Buttons ─────────────────────────────────────────────────────────
        btn_row = QHBoxLayout()
        cancel_btn = QPushButton("Cancel"); cancel_btn.clicked.connect(self.reject)
        settings_btn = QPushButton("Open Full Settings"); settings_btn.clicked.connect(self._on_settings)
        self._start_btn = QPushButton("Start Scanning")
        self._start_btn.setProperty("variant", "primary"); self._start_btn.clicked.connect(self._on_start)
        btn_row.addWidget(cancel_btn); btn_row.addStretch()
        btn_row.addWidget(settings_btn); btn_row.addWidget(self._start_btn)
        cl.addStretch(); cl.addLayout(btn_row)

        root.addWidget(content)

        # Set initial button state based on terms acceptance
        self._on_acceptance_changed()

    def _on_acceptance_changed(self):
        """Enable/disable action buttons based on checkbox state."""
        if self._terms_already_accepted:
            self._start_btn.setEnabled(True)
            return
        both_checked = (
            self._privacy_cb.isChecked() and self._terms_cb.isChecked()
        )
        self._start_btn.setEnabled(both_checked)

    def _get_terms_html(self) -> str:
        """Return a concise summary of the Privacy Policy and Terms for the wizard."""
        return """
        <b>Privacy Policy Summary</b><br>
        GridLens processes images you load through AI backends you configure
        (Claude, Gemini, Groq, or local Ollama). Your images are sent to the
        AI provider you choose and are not stored by GridLens. API keys are
        stored locally on your device only. No personal data is collected by
        the developer.<br><br>

        <b>Terms & Conditions Summary</b><br>
        GridLens is provided "as is" without warranties. AI-generated extractions
        may contain errors — you must verify all output. You are responsible for
        API costs incurred through third-party providers. The developer is not
        liable for decisions made based on extracted data.<br><br>

        <i>By checking the boxes below, you confirm you have read and agree to
        the full Privacy Policy and Terms & Conditions.</i>
        """

    def _on_pull(self):
        self._ol_status.setText("Downloading... (may take several minutes)")
        self._ol_status.setProperty("role", "warning")
        self._ol_status.style().unpolish(self._ol_status); self._ol_status.style().polish(self._ol_status)
        def pull():
            try:
                pull_model()
                QTimer.singleShot(0, lambda: self._set_dl_status("Downloaded successfully!", "success"))
            except Exception as e:
                QTimer.singleShot(0, lambda e=e: self._set_dl_status(f"Download failed: {e}", "danger"))
        threading.Thread(target=pull, daemon=True).start()

    def _set_dl_status(self, text, role):
        self._ol_status.setText(text)
        self._ol_status.setProperty("role", role)
        self._ol_status.style().unpolish(self._ol_status); self._ol_status.style().polish(self._ol_status)

    def _on_skip_pull(self):
        self._ol_status.setText("Skipped — pull the model later from Settings.")
        self._ol_status.setProperty("role", "muted")
        self._ol_status.style().unpolish(self._ol_status); self._ol_status.style().polish(self._ol_status)

    def _on_start(self):
        self._groq_key = self._groq_input.text().strip()
        self._gemini_key = self._gemini_input.text().strip()
        self._proceed  = True; self.accept()

    def _on_settings(self):
        self._groq_key      = self._groq_input.text().strip()
        self._gemini_key    = self._gemini_input.text().strip()
        self._proceed       = True
        self._open_settings = True; self.accept()

    @property
    def groq_key(self)          -> str:  return self._groq_key
    @property
    def gemini_key(self)        -> str:  return self._gemini_key
    @property
    def should_proceed(self)    -> bool: return self._proceed
    @property
    def should_open_settings(self) -> bool: return self._open_settings