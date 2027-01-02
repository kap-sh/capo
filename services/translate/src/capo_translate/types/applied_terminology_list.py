"""Generated from Smithy shape ``com.amazonaws.translate#AppliedTerminologyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_translate.types.applied_terminology

AppliedTerminologyList: TypeAlias = list[
    "capo_translate.types.applied_terminology.AppliedTerminology"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppliedTerminologyList:
    import capo_translate.types.applied_terminology

    out: AppliedTerminologyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_translate.types.applied_terminology._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AppliedTerminologyList:
    import capo_translate.types.applied_terminology

    out: AppliedTerminologyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_translate.types.applied_terminology._deserialize_cbor(item))
    return out
