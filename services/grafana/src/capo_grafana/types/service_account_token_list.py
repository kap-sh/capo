"""Generated from Smithy shape ``com.amazonaws.grafana#ServiceAccountTokenList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.service_account_token_summary

ServiceAccountTokenList: TypeAlias = list[
    "capo_grafana.types.service_account_token_summary.ServiceAccountTokenSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceAccountTokenList:
    import capo_grafana.types.service_account_token_summary

    out: ServiceAccountTokenList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_grafana.types.service_account_token_summary._deserialize_json(item)
        )
    return out
