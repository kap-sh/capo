"""Generated from Smithy shape ``com.amazonaws.transfer#Protocols``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.protocol

Protocols: TypeAlias = list["capo_transfer.types.protocol.Protocol"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Protocols) -> list:
    import capo_transfer.types.protocol

    out: list = []
    for item in value:
        out.append(capo_transfer.types.protocol._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Protocols:
    import capo_transfer.types.protocol

    out: Protocols = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.protocol._deserialize_aws_json_1_1(item))
    return out
