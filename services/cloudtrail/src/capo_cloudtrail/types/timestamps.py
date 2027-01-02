"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Timestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.date

Timestamps: TypeAlias = list["capo_cloudtrail.types.date.Date"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Timestamps:
    import capo_cloudtrail.types.date

    out: Timestamps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.date._deserialize_aws_json_1_1(item))
    return out
