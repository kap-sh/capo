"""Generated from Smithy shape ``com.amazonaws.storagegateway#errorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.string

errorDetails: TypeAlias = dict[
    "capo_storage_gateway.types.string.string",
    "capo_storage_gateway.types.string.string",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> errorDetails:
    out: errorDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
