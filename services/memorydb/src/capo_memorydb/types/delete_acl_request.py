"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteACLRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class DeleteACLRequest(TypedDict, closed=True):
    acl_name: "capo_memorydb.types.string.String"
    """<p>The name of the Access Control List to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteACLRequest) -> dict:
    out: dict = {}
    out["ACLName"] = value["acl_name"]
    return out
