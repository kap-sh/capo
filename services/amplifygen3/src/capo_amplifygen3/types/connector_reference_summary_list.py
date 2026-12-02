"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ConnectorReferenceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.connector_reference_summary

ConnectorReferenceSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.connector_reference_summary.ConnectorReferenceSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ConnectorReferenceSummaryList) -> list:
    import capo_amplifygen3.types.connector_reference_summary

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.connector_reference_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ConnectorReferenceSummaryList:
    import capo_amplifygen3.types.connector_reference_summary

    out: ConnectorReferenceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.connector_reference_summary.deserialize_json(item)
        )
    return out
