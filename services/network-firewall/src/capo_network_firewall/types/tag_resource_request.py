"""Generated from Smithy shape ``com.amazonaws.networkfirewall#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.resource_arn
    import capo_network_firewall.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_network_firewall.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_network_firewall.types.tag_list.TagList"
    """<p></p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_network_firewall.types.tag_list

    out["Tags"] = capo_network_firewall.types.tag_list._serialize_aws_json_1_0(
        value["tags"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_network_firewall.types.tag_list

    out["Tags"] = capo_network_firewall.types.tag_list._serialize_cbor(value["tags"])
    return out
