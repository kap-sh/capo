"""Generated from Smithy shape ``com.amazonaws.route53resolver#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.tag_key

TagKeyList: TypeAlias = list["capo_route53resolver.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyList) -> list:
    return list(value)
