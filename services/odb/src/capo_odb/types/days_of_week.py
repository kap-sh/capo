"""Generated from Smithy shape ``com.amazonaws.odb#DaysOfWeek``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.day_of_week

DaysOfWeek: TypeAlias = list["capo_odb.types.day_of_week.DayOfWeek"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DaysOfWeek) -> list:
    import capo_odb.types.day_of_week

    out: list = []
    for item in value:
        out.append(capo_odb.types.day_of_week._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> DaysOfWeek:
    import capo_odb.types.day_of_week

    out: DaysOfWeek = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.day_of_week._deserialize_aws_json_1_0(item))
    return out
