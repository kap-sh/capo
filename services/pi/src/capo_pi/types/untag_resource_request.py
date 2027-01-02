"""Generated from Smithy shape ``com.amazonaws.pi#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pi.types.amazon_resource_name
    import capo_pi.types.service_type
    import capo_pi.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    service_type: "capo_pi.types.service_type.ServiceType"
    """<p>List the tags for the Amazon Web Services service for which Performance Insights returns metrics. Valid value is <code>RDS</code>.</p>"""
    resource_arn: "capo_pi.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon RDS Performance Insights resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see <a href="https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_Tagging.ARN.html#USER_Tagging.ARN.Constructing"> Constructing an RDS Amazon Resource Name (ARN)</a>.</p>"""
    tag_keys: "capo_pi.types.tag_key_list.TagKeyList"
    """<p>The metadata assigned to an Amazon RDS Performance Insights resource consisting of a key-value pair.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_aws_json_1_1(
        value["service_type"]
    )
    out["ResourceARN"] = value["resource_arn"]
    import capo_pi.types.tag_key_list

    out["TagKeys"] = capo_pi.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    import capo_pi.types.service_type

    out["ServiceType"] = capo_pi.types.service_type._serialize_cbor(
        value["service_type"]
    )
    out["ResourceARN"] = value["resource_arn"]
    import capo_pi.types.tag_key_list

    out["TagKeys"] = capo_pi.types.tag_key_list._serialize_cbor(value["tag_keys"])
    return out
