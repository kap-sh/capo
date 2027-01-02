"""Generated from Smithy shape ``com.amazonaws.transfer#As2Transports``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.as2_transport

As2Transports: TypeAlias = list["capo_transfer.types.as2_transport.As2Transport"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: As2Transports) -> list:
    import capo_transfer.types.as2_transport

    out: list = []
    for item in value:
        out.append(capo_transfer.types.as2_transport._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> As2Transports:
    import capo_transfer.types.as2_transport

    out: As2Transports = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.as2_transport._deserialize_aws_json_1_1(item))
    return out
