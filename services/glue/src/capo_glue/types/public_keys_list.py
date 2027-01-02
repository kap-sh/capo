"""Generated from Smithy shape ``com.amazonaws.glue#PublicKeysList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.generic_string

PublicKeysList: TypeAlias = list["capo_glue.types.generic_string.GenericString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublicKeysList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PublicKeysList:
    return [item for item in data if item is not None]
