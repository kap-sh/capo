"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.tag_key

TagKeyList: TypeAlias = list["capo_partnercentral_account.types.tag_key.TagKey"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagKeyList) -> list:
    return list(value)
