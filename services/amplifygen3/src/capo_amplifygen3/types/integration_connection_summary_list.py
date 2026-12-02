"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_connection_summary

IntegrationConnectionSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.integration_connection_summary.IntegrationConnectionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationConnectionSummaryList) -> list:
    import capo_amplifygen3.types.integration_connection_summary

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.integration_connection_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> IntegrationConnectionSummaryList:
    import capo_amplifygen3.types.integration_connection_summary

    out: IntegrationConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.integration_connection_summary.deserialize_json(item)
        )
    return out
