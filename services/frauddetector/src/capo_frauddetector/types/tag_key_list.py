"""Generated from Smithy shape ``com.amazonaws.frauddetector#tagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.tag_key

tagKeyList: TypeAlias = list["capo_frauddetector.types.tag_key.tagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: tagKeyList) -> list:
    return list(value)
