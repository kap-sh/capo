"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessControlSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_control_summary

AccessControlSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.access_control_summary.AccessControlSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: AccessControlSummaryList) -> list:
    import capo_amplifygen3.types.access_control_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.access_control_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> AccessControlSummaryList:
    import capo_amplifygen3.types.access_control_summary

    out: AccessControlSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.access_control_summary.deserialize_json(item))
    return out
