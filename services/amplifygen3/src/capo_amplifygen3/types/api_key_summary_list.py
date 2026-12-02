"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ApiKeySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_summary

ApiKeySummaryList: TypeAlias = list[
    "capo_amplifygen3.types.api_key_summary.ApiKeySummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiKeySummaryList) -> list:
    import capo_amplifygen3.types.api_key_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.api_key_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ApiKeySummaryList:
    import capo_amplifygen3.types.api_key_summary

    out: ApiKeySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.api_key_summary.deserialize_json(item))
    return out
