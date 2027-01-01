import logging
import os

import streamlit as st
from supabase import create_client

from utils.auth import get_user_id, is_logged


logger = logging.getLogger(__name__)


def track_event(event_name: str) -> bool:
    """
    Registra un evento nella tabella app_events.

    - Supporta utenti anonimi e autenticati.
    - Registra eventi analytics solo in PROD.
    - Non interrompe l'app in caso di errore.
    """
    # Esclude DEV e gli ambienti diversi da PROD
    if os.getenv("ENV", "DEV").upper() != "PROD":
        return False
    
    try:
        # Client indipendente dall'autenticazione
        client = create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_KEY"],
        )

        # Identificativo utente, se autenticato
        user_id = get_user_id() if is_logged() else None

        payload = {
            "event_name": event_name,
            "user_id": user_id,
        }

        client.table("app_events").insert(
            payload,
            returning="minimal",
        ).execute()

        return True

    except Exception:
        logger.exception("Errore registrazione evento analytics")
        return False