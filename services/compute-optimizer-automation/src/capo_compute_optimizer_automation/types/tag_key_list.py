"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#TagKeyList``."""

from typing import TypeAlias

TagKeyList: TypeAlias = list["str"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagKeyList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyList) -> list:
    return list(value)
