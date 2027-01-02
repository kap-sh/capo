"""Generated from Smithy shape ``com.amazonaws.networkfirewall#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_network_firewall.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: "capo_network_firewall.types.tag_key_list.TagKeyList"
    """<p></p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_network_firewall.types.tag_key_list

    out["TagKeys"] = capo_network_firewall.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_network_firewall.types.tag_key_list

    out["TagKeys"] = capo_network_firewall.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
