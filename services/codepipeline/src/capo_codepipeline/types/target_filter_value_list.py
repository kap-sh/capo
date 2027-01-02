"""Generated from Smithy shape ``com.amazonaws.codepipeline#TargetFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.target_filter_value

TargetFilterValueList: TypeAlias = list[
    "capo_codepipeline.types.target_filter_value.TargetFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetFilterValueList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetFilterValueList) -> list:
    return list(value)
