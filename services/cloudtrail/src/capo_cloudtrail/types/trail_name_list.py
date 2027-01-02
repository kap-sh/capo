"""Generated from Smithy shape ``com.amazonaws.cloudtrail#TrailNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.string

TrailNameList: TypeAlias = list["capo_cloudtrail.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrailNameList) -> list:
    return list(value)
