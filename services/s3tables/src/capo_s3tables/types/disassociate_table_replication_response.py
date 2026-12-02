"""Generated from Smithy shape ``com.amazonaws.s3tables#DisassociateTableReplicationResponse``."""

from typing_extensions import TypedDict


class DisassociateTableReplicationResponse(TypedDict, closed=True):
    pass


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateTableReplicationResponse) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateTableReplicationResponse:
    out: DisassociateTableReplicationResponse = {}  # type: ignore[typeddict-item]
    return out
