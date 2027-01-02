"""Generated from Smithy shape ``com.amazonaws.acm#ExtendedKeyUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.extended_key_usage

ExtendedKeyUsageList: TypeAlias = list[
    "capo_acm.types.extended_key_usage.ExtendedKeyUsage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExtendedKeyUsageList:
    import capo_acm.types.extended_key_usage

    out: ExtendedKeyUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.extended_key_usage._deserialize_aws_json_1_1(item))
    return out
