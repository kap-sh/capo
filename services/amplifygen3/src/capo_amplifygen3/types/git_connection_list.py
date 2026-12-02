"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GitConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_connection_summary

GitConnectionList: TypeAlias = list[
    "capo_amplifygen3.types.git_connection_summary.GitConnectionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: GitConnectionList) -> list:
    import capo_amplifygen3.types.git_connection_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.git_connection_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> GitConnectionList:
    import capo_amplifygen3.types.git_connection_summary

    out: GitConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.git_connection_summary.deserialize_json(item))
    return out
