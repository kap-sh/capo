"""Generated from Smithy shape ``com.amazonaws.lambdacore#NetworkConnectorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_core.types.network_connector_summary

NetworkConnectorsList: TypeAlias = list[
    "capo_lambda_core.types.network_connector_summary.NetworkConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkConnectorsList:
    import capo_lambda_core.types.network_connector_summary

    out: NetworkConnectorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda_core.types.network_connector_summary._deserialize_json(item)
        )
    return out
