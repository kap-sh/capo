"""Generated from Smithy shape ``com.amazonaws.amplifygen3#NetworkConnectorSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.network_connector_summary

NetworkConnectorSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.network_connector_summary.NetworkConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkConnectorSummaryList:
    import capo_amplifygen3.types.network_connector_summary

    out: NetworkConnectorSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.network_connector_summary._deserialize_json(item)
        )
    return out
