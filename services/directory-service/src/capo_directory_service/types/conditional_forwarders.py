"""Generated from Smithy shape ``com.amazonaws.directoryservice#ConditionalForwarders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.conditional_forwarder

ConditionalForwarders: TypeAlias = list[
    "capo_directory_service.types.conditional_forwarder.ConditionalForwarder"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConditionalForwarders:
    import capo_directory_service.types.conditional_forwarder

    out: ConditionalForwarders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.conditional_forwarder._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConditionalForwarders:
    import capo_directory_service.types.conditional_forwarder

    out: ConditionalForwarders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service.types.conditional_forwarder._deserialize_cbor(item)
        )
    return out
