"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.resource_id
    import capo_cloudhsm_v2.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_id: "capo_cloudhsm_v2.types.resource_id.ResourceId"
    """<p>The cluster identifier (ID) for the cluster that you are tagging. To find the cluster ID, use <a>DescribeClusters</a>.</p>"""
    tag_list: "capo_cloudhsm_v2.types.tag_list.TagList"
    """<p>A list of one or more tags.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_cloudhsm_v2.types.tag_list

    out["TagList"] = capo_cloudhsm_v2.types.tag_list._serialize_aws_json_1_1(
        value["tag_list"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_cloudhsm_v2.types.tag_list

    out["TagList"] = capo_cloudhsm_v2.types.tag_list._serialize_cbor(value["tag_list"])
    return out
