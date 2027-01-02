"""Generated from Smithy shape ``com.amazonaws.storagegateway#Tapes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.tape

Tapes: TypeAlias = list["capo_storage_gateway.types.tape.Tape"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Tapes:
    import capo_storage_gateway.types.tape

    out: Tapes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_storage_gateway.types.tape._deserialize_aws_json_1_1(item))
    return out
