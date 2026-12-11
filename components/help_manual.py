from pathlib import Path
import streamlit as st

from utils.i18n import t

@st.dialog("📖 Manuale Utente", width="large")
def show_user_manual(lang: str):

    manual_path = Path(
        f"docs/user_manual_{lang}.md"
    )

    if manual_path.exists():

        content = manual_path.read_text(
            encoding="utf-8"
        )

        st.download_button(
            label="⬇️ Download",
            data=content,
            file_name=f"user_manual_{lang}.md",
            mime="text/markdown",
            width="stretch",
        )

        st.markdown(content)

    else:

        st.warning(
            t("help_manual_not_found")
        )
