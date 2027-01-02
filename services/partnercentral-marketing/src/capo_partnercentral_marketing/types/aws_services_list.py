"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#AwsServicesList``."""

from typing import TypeAlias

AwsServicesList: TypeAlias = list["str"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AwsServicesList:
    return [item for item in data if item is not None]
