"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateConnectClientAddInResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.amazon_uuid


class CreateConnectClientAddInResult(TypedDict, closed=True):
    add_in_id: NotRequired["capo_workspaces.types.amazon_uuid.AmazonUuid"]
    """<p>The client add-in identifier.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateConnectClientAddInResult:
    out: CreateConnectClientAddInResult = {}  # type: ignore[typeddict-item]
    if data.get("AddInId") is not None:
        out["add_in_id"] = data["AddInId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateConnectClientAddInResult:
    out: CreateConnectClientAddInResult = {}  # type: ignore[typeddict-item]
    if data.get("AddInId") is not None:
        out["add_in_id"] = data["AddInId"]
    return out
