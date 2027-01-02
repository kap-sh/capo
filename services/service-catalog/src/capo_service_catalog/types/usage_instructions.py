"""Generated from Smithy shape ``com.amazonaws.servicecatalog#UsageInstructions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.usage_instruction

UsageInstructions: TypeAlias = list[
    "capo_service_catalog.types.usage_instruction.UsageInstruction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UsageInstructions:
    import capo_service_catalog.types.usage_instruction

    out: UsageInstructions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.usage_instruction._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UsageInstructions:
    import capo_service_catalog.types.usage_instruction

    out: UsageInstructions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.usage_instruction._deserialize_cbor(item))
    return out
