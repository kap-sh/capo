"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#Audiences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.audience

Audiences: TypeAlias = list["capo_verifiedpermissions.types.audience.Audience"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Audiences) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> Audiences:
    return [item for item in data if item is not None]
