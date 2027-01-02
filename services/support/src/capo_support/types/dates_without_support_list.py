"""Generated from Smithy shape ``com.amazonaws.support#DatesWithoutSupportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.date_interval

DatesWithoutSupportList: TypeAlias = list[
    "capo_support.types.date_interval.DateInterval"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatesWithoutSupportList:
    import capo_support.types.date_interval

    out: DatesWithoutSupportList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_support.types.date_interval._deserialize_aws_json_1_1(item))
    return out
