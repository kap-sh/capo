"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.resource_id
    import capo_cloudhsm_v2.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_id: "capo_cloudhsm_v2.types.resource_id.ResourceId"
    """<p>The cluster identifier (ID) for the cluster whose tags you are removing. To find the cluster ID, use <a>DescribeClusters</a>.</p>"""
    tag_key_list: "capo_cloudhsm_v2.types.tag_key_list.TagKeyList"
    """<p>A list of one or more tag keys for the tags that you are removing. Specify only the tag keys, not the tag values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_cloudhsm_v2.types.tag_key_list

    out["TagKeyList"] = capo_cloudhsm_v2.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_key_list"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    import capo_cloudhsm_v2.types.tag_key_list

    out["TagKeyList"] = capo_cloudhsm_v2.types.tag_key_list._serialize_cbor(
        value["tag_key_list"]
    )
    return out
