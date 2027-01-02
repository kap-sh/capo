"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DataAccessAuditContext``."""

from typing import TypeAlias

DataAccessAuditContext: TypeAlias = dict["str", "str"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: DataAccessAuditContext) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
