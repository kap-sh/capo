"""Generated from Smithy shape ``com.amazonaws.acm#KeyUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.key_usage

KeyUsageList: TypeAlias = list["capo_acm.types.key_usage.KeyUsage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KeyUsageList:
    import capo_acm.types.key_usage

    out: KeyUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.key_usage._deserialize_aws_json_1_1(item))
    return out
