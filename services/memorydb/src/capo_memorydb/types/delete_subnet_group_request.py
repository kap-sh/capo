"""Generated from Smithy shape ``com.amazonaws.memorydb#DeleteSubnetGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.string


class DeleteSubnetGroupRequest(TypedDict, closed=True):
    subnet_group_name: "capo_memorydb.types.string.String"
    """<p>The name of the subnet group to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSubnetGroupRequest) -> dict:
    out: dict = {}
    out["SubnetGroupName"] = value["subnet_group_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteSubnetGroupRequest) -> dict:
    out: dict = {}
    out["SubnetGroupName"] = value["subnet_group_name"]
    return out
