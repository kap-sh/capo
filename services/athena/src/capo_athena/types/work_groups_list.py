"""Generated from Smithy shape ``com.amazonaws.athena#WorkGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.work_group_summary

WorkGroupsList: TypeAlias = list[
    "capo_athena.types.work_group_summary.WorkGroupSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: WorkGroupsList) -> list:
    import capo_athena.types.work_group_summary

    out: list = []
    for item in value:
        out.append(capo_athena.types.work_group_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> WorkGroupsList:
    import capo_athena.types.work_group_summary

    out: WorkGroupsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.work_group_summary.deserialize_json(item))
    return out
