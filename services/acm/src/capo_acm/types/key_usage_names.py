"""Generated from Smithy shape ``com.amazonaws.acm#KeyUsageNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.key_usage_name

KeyUsageNames: TypeAlias = list["capo_acm.types.key_usage_name.KeyUsageName"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KeyUsageNames:
    import capo_acm.types.key_usage_name

    out: KeyUsageNames = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.key_usage_name._deserialize_aws_json_1_1(item))
    return out
