"""Generated from Smithy shape ``com.amazonaws.acm#ExtendedKeyUsageFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.extended_key_usage_name

ExtendedKeyUsageFilterList: TypeAlias = list[
    "capo_acm.types.extended_key_usage_name.ExtendedKeyUsageName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtendedKeyUsageFilterList) -> list:
    import capo_acm.types.extended_key_usage_name

    out: list = []
    for item in value:
        out.append(capo_acm.types.extended_key_usage_name._serialize_aws_json_1_1(item))
    return out
