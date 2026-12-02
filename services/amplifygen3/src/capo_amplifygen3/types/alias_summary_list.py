"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AliasSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_summary

AliasSummaryList: TypeAlias = list["capo_amplifygen3.types.alias_summary.AliasSummary"]


# --- restJson1 ser/de ---
def serialize_json(value: AliasSummaryList) -> list:
    import capo_amplifygen3.types.alias_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.alias_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> AliasSummaryList:
    import capo_amplifygen3.types.alias_summary

    out: AliasSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.alias_summary.deserialize_json(item))
    return out
