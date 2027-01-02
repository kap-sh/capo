"""Generated from Smithy shape ``com.amazonaws.dax#ClusterNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.string

ClusterNameList: TypeAlias = list["capo_dax.types.string.String"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterNameList) -> list:
    return list(value)
