from pathlib import Path
import streamlit as st

from utils.i18n import t


def render_user_manual(lang: str):

    manual_path = Path(
        f"docs/user_manual_{lang}.md"
    )

    with st.expander(
        f"📖 {t('help_user_manual')}",
        expanded=False,
    ):

        if manual_path.exists():

            st.markdown(
                manual_path.read_text(
                    encoding="utf-8"
                )
            )

        else:

            st.warning(
                t("help_manual_not_found")
            )
