"""Generated from Smithy shape ``com.amazonaws.keyspaces#RestoreTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.arn


class RestoreTableResponse(TypedDict, closed=True):
    restored_table_arn: "capo_keyspaces.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the restored table.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RestoreTableResponse:
    out: RestoreTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("restoredTableARN") is not None:
        out["restored_table_arn"] = data["restoredTableARN"]
    else:
        out["restored_table_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RestoreTableResponse:
    out: RestoreTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("restoredTableARN") is not None:
        out["restored_table_arn"] = data["restoredTableARN"]
    else:
        out["restored_table_arn"] = ""
    return out
