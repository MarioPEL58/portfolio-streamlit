import pandas as pd
import streamlit as st
from utils.i18n import t

def reset_portfolio_filters():

    for key in [
        "only_active",
        "selected_brokers",
        "selected_types",
        "selected_operations",
    ]:
        st.session_state.pop(key, None)

    for key in list(st.session_state.keys()):

        if key.startswith(
            "operation_checkbox_"
        ):
            del st.session_state[key]
    
def render_filters(ops, dividends):
    st.markdown(t("filters_title"))
    
    st.toggle(
        t("filter_active_only"),
        key="only_active"
    )
    # -------------------------
    # liste disponibili
    # -------------------------
    all_brokers = sorted(
        ops["Intermediario"].dropna().astype(str).str.strip().unique().tolist()
    )
    all_accounts = sorted(
        ops["Conto"].dropna().astype(str).str.strip().unique().tolist()
    )
    all_types = sorted(
        ops["Tipo"].dropna().astype(str).str.strip().unique().tolist()
    )
    
    selected_types = st.session_state.get("selected_types", all_types)
    
    ops["OperationLabel"] = (
        ops["ID"].astype(str).str.replace(".0", "", regex=False)
        + " - "
        + ops["Nome"].fillna("").astype(str).str.strip()
        + " - "
        + ops["Ticker"].fillna("").astype(str).str.strip()
    )
    
    ops_for_operations = ops.copy()
    
    if st.session_state.only_active:
    
        active_ids = (
            ops.assign(
                Quantita=pd.to_numeric(
                    ops["Quantita"],
                    errors="coerce"
                ).fillna(0)
            )
            .groupby("ID")["Quantita"]
            .sum()
            .loc[lambda s: s != 0]
            .index
        )

        ops_for_operations = ops_for_operations[
            ops_for_operations["ID"].isin(active_ids)
        ]
    
    if selected_types and len(selected_types) < len(all_types):
        ops_for_operations = ops_for_operations[
            ops_for_operations["Tipo"]
            .astype(str)
            .str.strip()
            .isin(selected_types)
        ]
        
    selected_accounts = st.session_state.get(
        "selected_accounts",
        all_accounts
    )
    
    if (len(all_accounts) > 1 and selected_accounts and len(selected_accounts) < len(all_accounts)):
        ops_for_operations = ops_for_operations[
            ops_for_operations["Conto"]
            .astype(str)
            .str.strip()
            .isin(selected_accounts)
        ]
        
    all_operations = sorted(
        ops_for_operations["OperationLabel"]
        .dropna()
        .unique()
        .tolist()
    )
    # -------------------------
    # init state (safe)
    # -------------------------
    if "selected_brokers" not in st.session_state:
        st.session_state.selected_brokers = all_brokers

    if "selected_accounts" not in st.session_state:
        st.session_state.selected_accounts = all_accounts
        
    if "selected_types" not in st.session_state:
        st.session_state.selected_types = all_types

    if "selected_operations" not in st.session_state:
        st.session_state.selected_operations = all_operations
        
    if "only_active" not in st.session_state:
        st.session_state.only_active = False

    # ✅ FIX: tieni solo valori ancora validi
    st.session_state.selected_brokers = [
        b for b in st.session_state.selected_brokers if b in all_brokers
    ]
    st.session_state.selected_accounts = [
        a for a in st.session_state.selected_accounts if a in all_accounts
    ]
    st.session_state.selected_types = [
        t_ for t_ in st.session_state.selected_types if t_ in all_types
    ]

    st.session_state.selected_operations = [
        op for op in st.session_state.selected_operations if op in all_operations
    ]
    # Se il portfolio è cambiato e non resta nulla
    # seleziona automaticamente tutte le operazioni
    
    if (
        not st.session_state.selected_operations
        and all_operations
    ):
        st.session_state.selected_operations = (all_operations.copy())
    # -------------------------
    # widgets
    # -------------------------
    show_accounts = len(all_accounts) > 1
    
    if show_accounts:
        col1, col2, col3, col4 = st.columns(4)
    else:
        col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"**{t('filter_brokers')}**"
        )
    
        if show_accounts:
        
            with col2:
                st.markdown("**Conto**")
        
            with col3:
                st.markdown(f"**{t('filter_types')}**")
        
            with col4:
                st.markdown(f"**{t('filter_operations')}**")
        
        else:
        
            with col2:
                st.markdown(f"**{t('filter_types')}**")
        
            with col3:
                st.markdown(f"**{t('filter_operations')}**")
        
    if show_accounts:
        col1, col2, col3, col4 = st.columns(4)
    else:
        col1, col2, col3 = st.columns(3)

    with col1:
        st.multiselect(
            t("filter_brokers"),
            options=all_brokers,
            # default=st.session_state.selected_brokers,
            key="selected_brokers",
            label_visibility="collapsed",
        )
    
    if show_accounts:

        with col2:
            st.multiselect(
                "Conto",
                options=all_accounts,
                key="selected_accounts",
                label_visibility="collapsed",
            )
    
        type_column = col3
        operations_column = col4
    
    else:
    
        type_column = col2
        operations_column = col3
        
    with type_column:
        st.multiselect(
            t("filter_types"),
            options=all_types,
            # default=st.session_state.selected_types,
            key="selected_types",
            label_visibility="collapsed",
        )

    # with col3:
    #     st.multiselect(
    #         t("filter_operations"),
    #         options=all_operations,
    #         #  default=st.session_state.selected_operations,
    #         key="selected_operations",
    #         select_all=True,
    #         width="stretch",
    #     )

    # =========================================================
    # Filtro operazioni con checkbox
    # =========================================================
    
    with operations_column:
        
        with st.expander(" ",expanded=False,
        ):
    
            # -------------------------------------------------
            # Seleziona / Deseleziona tutto
            # -------------------------------------------------
    
            button_col1, button_col2 = st.columns(2)
    
            select_all_clicked = button_col1.button(
                t("filter_select_all"),
                key="filter_operations_select_all",
                width="stretch",
            )
    
            deselect_all_clicked = button_col2.button(
                t("filter_deselect_all"),
                key="filter_operations_deselect_all",
                width="stretch",
            )
    
            if select_all_clicked:
    
                st.session_state.selected_operations = (
                    all_operations.copy()
                )
    
                for i, operation in enumerate(
                    all_operations
                ):
                    st.session_state[
                        f"operation_checkbox_{i}"
                    ] = True
    
                st.rerun()
    
            if deselect_all_clicked:
    
                st.session_state.selected_operations = []
    
                for i, operation in enumerate(
                    all_operations
                ):
                    st.session_state[
                        f"operation_checkbox_{i}"
                    ] = False
    
                st.rerun()
    
            # -------------------------------------------------
            # Checkbox operazioni
            # -------------------------------------------------
    
            selected_operations = []
    
            current_selection = set(
                st.session_state.selected_operations
            )
    
            for i, operation in enumerate(
                all_operations
            ):
    
                checkbox_key = (
                    f"operation_checkbox_{i}"
                )
    
                is_selected = (
                    operation in current_selection
                )
    
                # Inizializzazione solo se la checkbox
                # non esiste ancora
                if checkbox_key not in st.session_state:
                    st.session_state[
                        checkbox_key
                    ] = is_selected
    
                checked = st.checkbox(
                    operation,
                    key=checkbox_key,
                )
    
                if checked:
                    selected_operations.append(
                        operation
                    )
    
            st.session_state.selected_operations = (
                selected_operations
            )  
    # =========================================================
    # Protezione: almeno una operazione selezionata
    # =========================================================
    
    if not st.session_state.selected_operations:
        
        st.warning(t("filter_at_least_one_operation"))
        st.stop()
        
    # =========================
    # FILTER OPS
    # =========================
    ops_filtered = ops.copy()

    if st.session_state.selected_brokers:
        ops_filtered = ops_filtered[
            ops_filtered["Intermediario"].astype(str).str.strip().isin(
                st.session_state.selected_brokers
            )
        ]
        
    if show_accounts and st.session_state.selected_accounts:
    
        ops_filtered = ops_filtered[
            ops_filtered["Conto"].astype(str).str.strip().isin(
                st.session_state.selected_accounts
            )
        ]
        st.write("CONTI FILTRATI",ops_filtered["Conto"].unique())
        
    if st.session_state.selected_types:
        ops_filtered = ops_filtered[
            ops_filtered["Tipo"].astype(str).str.strip().isin(
                st.session_state.selected_types
            )
        ]

    # if st.session_state.selected_operations:
    ops_filtered = ops_filtered[
        ops_filtered["OperationLabel"].isin(
            st.session_state.selected_operations
        )
    ]
    if st.session_state.only_active:
        
        active_ids = (
            ops.assign(
                Quantita=pd.to_numeric(
                    ops["Quantita"],
                    errors="coerce"
                ).fillna(0)
            )
            .groupby("ID")["Quantita"]
            .sum()
            .loc[lambda s: s != 0]
            .index
        )
    
        ops_filtered = ops_filtered[
            ops_filtered["ID"].isin(active_ids)
        ]
        
    ops_filtered = ops_filtered.copy()

    # =========================
    # ✅ FEEDBACK FILTRI (fix quote bug)
    # =========================
    active_filters = []

    if set(st.session_state.selected_brokers) != set(all_brokers):
        active_filters.append(
            f"{t('filter_brokers')} ({', '.join(st.session_state.selected_brokers)})"
        )
    if (show_accounts and set(st.session_state.selected_accounts) != set(all_accounts)):
        active_filters.append(
            f"Conto ({', '.join(st.session_state.selected_accounts)})"
        )
    if set(st.session_state.selected_types) != set(all_types):
        active_filters.append(
            f"{t('filter_types')} ({', '.join(st.session_state.selected_types)})"
        )
    
    if (st.session_state.selected_operations and set(st.session_state.selected_operations) != set(all_operations)):
        active_filters.append(
            f"{t('filter_operations')} "
            f"({len(st.session_state.selected_operations)}/{len(all_operations)})"
        )
    
    if st.session_state.only_active:
        active_filters.append(
            t("filter_active_only")
        )
        
    if active_filters:
        st.caption(f"{t('active_filters')}: {', '.join(active_filters)}")

    # =========================
    # FILTER DIVIDENDS
    # =========================
    if dividends is not None and not dividends.empty:
        ops_ids = (
            ops_filtered["ID"]
            .dropna()
            .astype(str)
            .str.strip()
            .str.replace(".0", "", regex=False)
        )

        dividends_filtered = dividends.copy()
        dividends_filtered["ID"] = (
            dividends_filtered["ID"]
            .astype(str)
            .str.strip()
            .str.replace(".0", "", regex=False)
        )

        dividends_filtered = dividends_filtered[
            dividends_filtered["ID"].isin(ops_ids)
        ].copy()
    else:
        dividends_filtered = dividends

    if dividends is not None and not dividends.empty:
        if dividends_filtered is not None and dividends_filtered.empty:
            st.caption(t("no_dividends_filtered"))

    # =========================
    # CONTEXT ✅
    # =========================
    filter_context = {
        "ops": ops_filtered,
        "dividends": dividends_filtered,
        "tickers": sorted(ops_filtered["Ticker"].dropna().unique().tolist()),
        "brokers": st.session_state.selected_brokers,
        "accounts": (
            st.session_state.selected_accounts
            if show_accounts
            else []
        ),
        "types": st.session_state.selected_types,
        "operations": st.session_state.selected_operations,
        "only_active": st.session_state.only_active,
    }

    return filter_context
