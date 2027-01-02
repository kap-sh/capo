"""Generated from Smithy shape ``com.amazonaws.pcaconnectorscep#ConnectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pca_connector_scep.types.connector_summary

ConnectorList: TypeAlias = list[
    "capo_pca_connector_scep.types.connector_summary.ConnectorSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorList:
    import capo_pca_connector_scep.types.connector_summary

    out: ConnectorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pca_connector_scep.types.connector_summary._deserialize_json(item)
        )
    return out
