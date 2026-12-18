"""Generated from Smithy shape ``com.amazonaws.s3tables#DisassociateTableReplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.table_arn


class DisassociateTableReplicationRequest(TypedDict, closed=True):
    table_arn: "capo_s3tables.types.table_arn.TableARN"
    """<p>The Amazon Resource Name (ARN) of the replica table to disassociate from replication.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateTableReplicationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateTableReplicationRequest:
    out: DisassociateTableReplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableArn") is not None:
        out["table_arn"] = data["tableArn"]
    else:
        out["table_arn"] = ""
    return out
