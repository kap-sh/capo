"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UsageLimitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.usage_limit_summary

UsageLimitList: TypeAlias = list[
    "capo_kiro_admin.types.usage_limit_summary.UsageLimitSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> UsageLimitList:
    import capo_kiro_admin.types.usage_limit_summary

    out: UsageLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kiro_admin.types.usage_limit_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UsageLimitList:
    import capo_kiro_admin.types.usage_limit_summary

    out: UsageLimitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.usage_limit_summary._deserialize_cbor(item))
    return out
