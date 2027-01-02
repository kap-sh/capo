"""Generated from Smithy shape ``com.amazonaws.freetier#FilterActivityStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_freetier.types.activity_status

FilterActivityStatuses: TypeAlias = list[
    "capo_freetier.types.activity_status.ActivityStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterActivityStatuses) -> list:
    import capo_freetier.types.activity_status

    out: list = []
    for item in value:
        out.append(capo_freetier.types.activity_status._serialize_aws_json_1_0(item))
    return out
