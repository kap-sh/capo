"""Generated from Smithy shape ``com.amazonaws.acm#ExtendedKeyUsageNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.extended_key_usage_name

ExtendedKeyUsageNames: TypeAlias = list[
    "capo_acm.types.extended_key_usage_name.ExtendedKeyUsageName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExtendedKeyUsageNames:
    import capo_acm.types.extended_key_usage_name

    out: ExtendedKeyUsageNames = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.extended_key_usage_name._deserialize_aws_json_1_1(item)
        )
    return out
