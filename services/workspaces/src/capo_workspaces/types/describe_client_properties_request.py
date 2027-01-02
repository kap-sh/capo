"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeClientPropertiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.resource_id_list


class DescribeClientPropertiesRequest(TypedDict, closed=True):
    resource_ids: "capo_workspaces.types.resource_id_list.ResourceIdList"
    """<p>The resource identifier, in the form of directory IDs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeClientPropertiesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.resource_id_list

    out["ResourceIds"] = capo_workspaces.types.resource_id_list._serialize_aws_json_1_1(
        value["resource_ids"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeClientPropertiesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.resource_id_list

    out["ResourceIds"] = capo_workspaces.types.resource_id_list._serialize_cbor(
        value["resource_ids"]
    )
    return out
