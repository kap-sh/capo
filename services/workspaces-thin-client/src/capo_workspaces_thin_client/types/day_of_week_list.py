"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#DayOfWeekList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.day_of_week

DayOfWeekList: TypeAlias = list[
    "capo_workspaces_thin_client.types.day_of_week.DayOfWeek"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DayOfWeekList) -> list:
    import capo_workspaces_thin_client.types.day_of_week

    out: list = []
    for item in value:
        out.append(capo_workspaces_thin_client.types.day_of_week._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DayOfWeekList:
    import capo_workspaces_thin_client.types.day_of_week

    out: DayOfWeekList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_thin_client.types.day_of_week._deserialize_json(item)
        )
    return out
