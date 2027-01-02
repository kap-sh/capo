"""Generated from Smithy shape ``com.amazonaws.acm#KeyUsageFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.key_usage_name

KeyUsageFilterList: TypeAlias = list["capo_acm.types.key_usage_name.KeyUsageName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: KeyUsageFilterList) -> list:
    import capo_acm.types.key_usage_name

    out: list = []
    for item in value:
        out.append(capo_acm.types.key_usage_name._serialize_aws_json_1_1(item))
    return out
