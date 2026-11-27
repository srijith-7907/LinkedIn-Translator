"""
Graphical User Interface (GUI) for the LinkedIn Translator application.
Constructed using CustomTkinter for a clean, modern, and responsive desktop experience.
Implements a side-by-side two-column layout with real-time feedback, clipboard support,
and custom theme controls.
"""

import tkinter as tk
from typing import Optional
import customtkinter as ctk

import config
from translator import LocalTemplateTranslator
from utils import calculate_metrics, copy_to_clipboard, validate_input


class LinkedInTranslatorGUI(ctk.CTk):
    """
    Main application window and controller for LinkedIn Translator.
    Encapsulates all UI widgets, layout definitions, event listeners,
    and interaction with the translation engine.
    """

    def __init__(self):
        super().__init__()

        # Initialize translation engine
        self.translator = LocalTemplateTranslator()

        # State tracking
        self._copy_timer_id: Optional[str] = None
        self._last_input_text: str = ""

        # Window configuration
        self.title(f"{config.APP_NAME} v{config.APP_VERSION}")
        self.geometry(f"{config.WINDOW_WIDTH}x{config.WINDOW_HEIGHT}")
        self.minsize(config.MIN_WINDOW_WIDTH, config.MIN_WINDOW_HEIGHT)

        # Set default CustomTkinter appearance
        ctk.set_appearance_mode("System")  # Inherits Windows Light/Dark mode
        ctk.set_default_color_theme("blue")

        # Configure root grid layout (Header, Content Body, Footer)
        self.grid_rowconfigure(0, weight=0)  # Header
        self.grid_rowconfigure(1, weight=1)  # Two-column main area
        self.grid_rowconfigure(2, weight=0)  # Footer
        self.grid_columnconfigure(0, weight=1)

        # Build UI components
        self._create_header()
        self._create_main_content()
        self._create_footer()

        # Keyboard shortcuts
        self.input_textbox.bind("<Control-Return>", lambda event: self._on_translate())

    # ========================================================================
    # UI CONSTRUCTION METHODS
    # ========================================================================

    def _create_header(self):
        """Constructs the top branding bar with title, subtitle, and theme toggle."""
        header_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=24, pady=(16, 8))
        header_frame.grid_columnconfigure(0, weight=1)
        header_frame.grid_columnconfigure(1, weight=0)

        # Title & Subtitle container
        title_box = ctk.CTkFrame(header_frame, fg_color="transparent")
        title_box.grid(row=0, column=0, sticky="w")

        title_label = ctk.CTkLabel(
            title_box,
            text=f"🚀 {config.APP_NAME}",
            font=ctk.CTkFont(family="Segoe UI", size=26, weight="bold"),
            text_color=config.COLOR_PRIMARY_BLUE
        )
        title_label.pack(anchor="w")

        subtitle_label = ctk.CTkLabel(
            title_box,
            text=config.APP_SUBTITLE,
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=("gray40", "gray70")
        )
        subtitle_label.pack(anchor="w", pady=(2, 0))

        # Theme Switcher Control
        theme_box = ctk.CTkFrame(header_frame, fg_color="transparent")
        theme_box.grid(row=0, column=1, sticky="e")

        theme_label = ctk.CTkLabel(
            theme_box,
            text="Theme:",
            font=ctk.CTkFont(family="Segoe UI", size=12)
        )
        theme_label.pack(side="left", padx=(0, 6))

        self.theme_menu = ctk.CTkOptionMenu(
            theme_box,
            values=["System", "Dark", "Light"],
            command=self._on_theme_change,
            width=100,
            height=28,
            font=ctk.CTkFont(family="Segoe UI", size=12)
        )
        self.theme_menu.set("System")
        self.theme_menu.pack(side="left")

    def _create_main_content(self):
        """Constructs the two-column side-by-side interactive area."""
        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=8)

        # Equal 50/50 horizontal split
        content_frame.grid_columnconfigure(0, weight=1, uniform="equal_cols")
        content_frame.grid_columnconfigure(1, weight=1, uniform="equal_cols")
        content_frame.grid_rowconfigure(0, weight=1)

        # Build Left and Right cards
        self._create_left_panel(content_frame)
        self._create_right_panel(content_frame)

    def _create_left_panel(self, parent: ctk.CTkFrame):
        """Left panel: Input area, presets, mode dropdown, and action controls."""
        left_card = ctk.CTkFrame(
            parent,
            corner_radius=12,
            border_width=1,
            border_color=("gray80", "#2D333B")
        )
        left_card.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=0)
        left_card.grid_rowconfigure(3, weight=1)  # Textbox expands
        left_card.grid_columnconfigure(0, weight=1)

        # Card Title
        left_title = ctk.CTkLabel(
            left_card,
            text="What actually happened? 📝",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold")
        )
        left_title.grid(row=0, column=0, sticky="w", padx=18, pady=(16, 4))

        # Instructions / Prompt
        instructions = ctk.CTkLabel(
            left_card,
            text="Enter any ordinary everyday statement, incident, or experience:",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=("gray40", "gray70")
        )
        instructions.grid(row=1, column=0, sticky="w", padx=18, pady=(0, 8))

        # Quick Example Selector Bar
        preset_frame = ctk.CTkFrame(left_card, fg_color="transparent")
        preset_frame.grid(row=2, column=0, sticky="ew", padx=18, pady=(0, 10))

        preset_label = ctk.CTkLabel(
            preset_frame,
            text="💡 Try an example:",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold")
        )
        preset_label.pack(side="left", padx=(0, 8))

        self.preset_menu = ctk.CTkOptionMenu(
            preset_frame,
            values=["Choose an example..."] + config.SAMPLE_INPUTS,
            command=self._on_preset_selected,
            height=28,
            font=ctk.CTkFont(family="Segoe UI", size=12),
            fg_color=("gray75", "#2C313A"),
            button_color=("gray65", "#3A404D"),
            text_color=("black", "white")
        )
        self.preset_menu.pack(side="left", fill="x", expand=True)

        # Large Input Textbox
        self.input_textbox = ctk.CTkTextbox(
            left_card,
            corner_radius=8,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            wrap="word",
            border_width=1,
            border_color=("gray75", "#30363D")
        )
        self.input_textbox.grid(row=3, column=0, sticky="nsew", padx=18, pady=4)
        # Prepopulate with placeholder example
        self.input_textbox.insert("1.0", config.DEFAULT_INPUT_PLACEHOLDER)

        # Mode Selection & Controls Section
        control_frame = ctk.CTkFrame(left_card, fg_color="transparent")
        control_frame.grid(row=4, column=0, sticky="ew", padx=18, pady=(10, 6))
        control_frame.grid_columnconfigure(1, weight=1)

        mode_label = ctk.CTkLabel(
            control_frame,
            text="Translation Mode:",
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold")
        )
        mode_label.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=4)

        self.mode_menu = ctk.CTkOptionMenu(
            control_frame,
            values=config.AVAILABLE_MODES,
            height=32,
            font=ctk.CTkFont(family="Segoe UI", size=13)
        )
        self.mode_menu.set(config.DEFAULT_MODE)
        self.mode_menu.grid(row=0, column=1, sticky="ew", pady=4)

        # Error / Feedback banner
        self.feedback_label = ctk.CTkLabel(
            left_card,
            text="",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color="#CF222E"  # GitHub/Clean alert red
        )
        self.feedback_label.grid(row=5, column=0, sticky="w", padx=18, pady=(2, 4))

        # Bottom Button Row (Translate & Clear)
        button_row = ctk.CTkFrame(left_card, fg_color="transparent")
        button_row.grid(row=6, column=0, sticky="ew", padx=18, pady=(4, 16))
        button_row.grid_columnconfigure(0, weight=3)
        button_row.grid_columnconfigure(1, weight=1)

        self.translate_button = ctk.CTkButton(
            button_row,
            text="Translate to LinkedIn 🚀",
            command=self._on_translate,
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            fg_color=config.COLOR_PRIMARY_BLUE,
            hover_color=config.COLOR_PRIMARY_HOVER
        )
        self.translate_button.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        self.clear_button = ctk.CTkButton(
            button_row,
            text="Clear",
            command=self._on_clear,
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=13),
            fg_color="transparent",
            border_width=1,
            border_color=("gray70", "gray40"),
            text_color=("gray20", "gray90"),
            hover_color=("gray90", "#2C313A")
        )
        self.clear_button.grid(row=0, column=1, sticky="ew")

    def _create_right_panel(self, parent: ctk.CTkFrame):
        """Right panel: Output text display, copy button, regenerate, and stats."""
        right_card = ctk.CTkFrame(
            parent,
            corner_radius=12,
            border_width=1,
            border_color=("gray80", "#2D333B")
        )
        right_card.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=0)
        right_card.grid_rowconfigure(2, weight=1)  # Textbox expands
        right_card.grid_columnconfigure(0, weight=1)

        # Header bar for right card
        header_bar = ctk.CTkFrame(right_card, fg_color="transparent")
        header_bar.grid(row=0, column=0, sticky="ew", padx=18, pady=(16, 4))
        header_bar.grid_columnconfigure(0, weight=1)
        header_bar.grid_columnconfigure(1, weight=0)

        right_title = ctk.CTkLabel(
            header_bar,
            text="What LinkedIn thinks happened 👔",
            font=ctk.CTkFont(family="Segoe UI", size=18, weight="bold")
        )
        right_title.grid(row=0, column=0, sticky="w")

        # Active Mode / Metric Badge
        self.metrics_label = ctk.CTkLabel(
            header_bar,
            text="Ready to translate",
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color=("gray40", "gray65")
        )
        self.metrics_label.grid(row=0, column=1, sticky="e")

        # Subtext instruction
        subtext = ctk.CTkLabel(
            right_card,
            text="Your professional corporate milestone announcement appears below:",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=("gray40", "gray70")
        )
        subtext.grid(row=1, column=0, sticky="w", padx=18, pady=(0, 8))

        # Output Text Area
        self.output_textbox = ctk.CTkTextbox(
            right_card,
            corner_radius=8,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            wrap="word",
            border_width=1,
            border_color=("gray75", "#30363D")
        )
        self.output_textbox.grid(row=2, column=0, sticky="nsew", padx=18, pady=4)

        # Pre-populate with welcome teaser
        initial_teaser = (
            "✨ Click 'Translate to LinkedIn 🚀' or choose an example from the left to watch "
            "ordinary moments transform into extraordinary professional milestones!\n\n"
            "Try clicking Translate now to see what happens with 'I ate food today.' 😉"
        )
        self.output_textbox.insert("1.0", initial_teaser)

        # Action Buttons Row (Copy to Clipboard & Regenerate)
        action_row = ctk.CTkFrame(right_card, fg_color="transparent")
        action_row.grid(row=3, column=0, sticky="ew", padx=18, pady=(12, 16))
        action_row.grid_columnconfigure(0, weight=2)
        action_row.grid_columnconfigure(1, weight=2)

        self.copy_button = ctk.CTkButton(
            action_row,
            text="Copy to Clipboard 📋",
            command=self._on_copy_to_clipboard,
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=config.COLOR_SUCCESS_GREEN,
            hover_color=config.COLOR_SUCCESS_HOVER
        )
        self.copy_button.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        self.regenerate_button = ctk.CTkButton(
            action_row,
            text="Regenerate 🔄",
            command=self._on_regenerate,
            height=40,
            font=ctk.CTkFont(family="Segoe UI", size=13, weight="bold"),
            fg_color=("gray75", "#2C313A"),
            hover_color=("gray65", "#3A404D"),
            text_color=("black", "white")
        )
        self.regenerate_button.grid(row=0, column=1, sticky="ew")

    def _create_footer(self):
        """Constructs the bottom humorous tagline footer."""
        footer_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        footer_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(4, 12))

        footer_label = ctk.CTkLabel(
            footer_frame,
            text=config.APP_TAGLINE,
            font=ctk.CTkFont(family="Segoe UI", size=12, slant="italic"),
            text_color=("gray45", "gray60")
        )
        footer_label.pack(side="bottom")

    # ========================================================================
    # EVENT HANDLERS & CALLBACKS
    # ========================================================================

    def _on_translate(self):
        """Validates input, runs the translation engine, and displays the result."""
        raw_text = self.input_textbox.get("1.0", "end-1c")
        selected_mode = self.mode_menu.get()

        is_valid, validation_msg = validate_input(raw_text, config.MAX_INPUT_LENGTH)
        if not is_valid:
            self._show_feedback(validation_msg, is_error=True)
            return

        # Clear error feedback if valid
        self._clear_feedback()

        try:
            # Generate translated post
            translated_post = self.translator.translate(raw_text, selected_mode)
            self._last_input_text = raw_text

            # Update output textbox
            self.output_textbox.delete("1.0", "end")
            self.output_textbox.insert("1.0", translated_post)

            # Update metrics
            words, chars = calculate_metrics(translated_post)
            self.metrics_label.configure(
                text=f"Mode: {selected_mode} | {words} words | {chars} chars"
            )

        except Exception as exc:
            self._show_feedback(f"Translation Error: {str(exc)}", is_error=True)

    def _on_regenerate(self):
        """Regenerates a fresh version of the post for the current input."""
        current_text = self.input_textbox.get("1.0", "end-1c").strip()
        if not current_text:
            self._show_feedback("Please enter or retain an input statement before regenerating!", is_error=True)
            return

        self._on_translate()

    def _on_copy_to_clipboard(self):
        """Copies the generated post to the clipboard and provides visual feedback."""
        content = self.output_textbox.get("1.0", "end-1c").strip()
        if not content:
            self._show_feedback("No generated text to copy yet!", is_error=True)
            return

        success = copy_to_clipboard(content, root_widget=self)
        if success:
            # Cancel any existing reset timer to prevent race conditions
            if self._copy_timer_id is not None:
                self.after_cancel(self._copy_timer_id)

            # Visual feedback on the button
            self.copy_button.configure(
                text="Copied to Clipboard! ✅",
                fg_color="#1F883D"
            )
            # Revert button text and color after 2.5 seconds
            self._copy_timer_id = self.after(2500, self._reset_copy_button)
        else:
            self._show_feedback("Failed to access system clipboard.", is_error=True)

    def _reset_copy_button(self):
        """Reverts the copy button back to its standard idle appearance."""
        self.copy_button.configure(
            text="Copy to Clipboard 📋",
            fg_color=config.COLOR_SUCCESS_GREEN
        )
        self._copy_timer_id = None

    def _on_preset_selected(self, choice: str):
        """Populates the input textbox when an example preset is selected from dropdown."""
        if choice and choice != "Choose an example...":
            self.input_textbox.delete("1.0", "end")
            self.input_textbox.insert("1.0", choice)
            self._clear_feedback()
            # Automatically trigger translation for instant user delight
            self._on_translate()
            # Reset dropdown label
            self.preset_menu.set("Choose an example...")

    def _on_clear(self):
        """Clears the input box and resets status feedback."""
        self.input_textbox.delete("1.0", "end")
        self._clear_feedback()
        self.input_textbox.focus()

    def _on_theme_change(self, mode: str):
        """Switches the CustomTkinter appearance mode."""
        ctk.set_appearance_mode(mode)

    def _show_feedback(self, message: str, is_error: bool = False):
        """Displays status or validation feedback in the UI."""
        self.feedback_label.configure(
            text=message,
            text_color="#CF222E" if is_error else config.COLOR_SUCCESS_GREEN
        )

    def _clear_feedback(self):
        """Clears the feedback label."""
        self.feedback_label.configure(text="")

