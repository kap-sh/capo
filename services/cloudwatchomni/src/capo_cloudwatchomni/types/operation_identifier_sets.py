"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#OperationIdentifierSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.operation_identifier_set

OperationIdentifierSets: TypeAlias = list[
    "capo_cloudwatchomni.types.operation_identifier_set.OperationIdentifierSet"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OperationIdentifierSets:
    import capo_cloudwatchomni.types.operation_identifier_set

    out: OperationIdentifierSets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.operation_identifier_set._deserialize_cbor(item)
        )
    return out
