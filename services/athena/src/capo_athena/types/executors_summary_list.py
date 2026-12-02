"""Generated from Smithy shape ``com.amazonaws.athena#ExecutorsSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.executors_summary

ExecutorsSummaryList: TypeAlias = list[
    "capo_athena.types.executors_summary.ExecutorsSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ExecutorsSummaryList) -> list:
    import capo_athena.types.executors_summary

    out: list = []
    for item in value:
        out.append(capo_athena.types.executors_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ExecutorsSummaryList:
    import capo_athena.types.executors_summary

    out: ExecutorsSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.executors_summary.deserialize_json(item))
    return out
