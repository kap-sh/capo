"""Generated from Smithy shape ``com.amazonaws.grafana#ServiceAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.service_account_summary

ServiceAccountList: TypeAlias = list[
    "capo_grafana.types.service_account_summary.ServiceAccountSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceAccountList:
    import capo_grafana.types.service_account_summary

    out: ServiceAccountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_grafana.types.service_account_summary._deserialize_json(item))
    return out
