"""Generated from Smithy shape ``com.amazonaws.servicediscovery#DeleteServiceAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.arn
    import capo_servicediscovery.types.service_attribute_key_list


class DeleteServiceAttributesRequest(TypedDict, closed=True):
    service_id: "capo_servicediscovery.types.arn.Arn"
    """<p>The ID or Amazon Resource Name (ARN) of the service from which the attributes will be deleted. For services created in a namespace shared with your Amazon Web Services account, specify the service ARN. For more information about shared namespaces, see <a href="https://docs.aws.amazon.com/cloud-map/latest/dg/sharing-namespaces.html">Cross-account Cloud Map namespace sharing</a> in the <i>Cloud Map Developer Guide</i>.</p>"""
    attributes: (
        "capo_servicediscovery.types.service_attribute_key_list.ServiceAttributeKeyList"
    )
    """<p>A list of keys corresponding to each attribute that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteServiceAttributesRequest) -> dict:
    out: dict = {}
    out["ServiceId"] = value["service_id"]
    import capo_servicediscovery.types.service_attribute_key_list

    out["Attributes"] = (
        capo_servicediscovery.types.service_attribute_key_list._serialize_aws_json_1_1(
            value["attributes"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteServiceAttributesRequest) -> dict:
    out: dict = {}
    out["ServiceId"] = value["service_id"]
    import capo_servicediscovery.types.service_attribute_key_list

    out["Attributes"] = (
        capo_servicediscovery.types.service_attribute_key_list._serialize_cbor(
            value["attributes"]
        )
    )
    return out
