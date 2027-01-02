"""Generated from Smithy shape ``com.amazonaws.servicediscovery#CreatePrivateDnsNamespaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.namespace_name_private
    import capo_servicediscovery.types.private_dns_namespace_properties
    import capo_servicediscovery.types.resource_description
    import capo_servicediscovery.types.resource_id
    import capo_servicediscovery.types.tag_list


class CreatePrivateDnsNamespaceRequest(TypedDict, closed=True):
    name: "capo_servicediscovery.types.namespace_name_private.NamespaceNamePrivate"
    """<p>The name that you want to assign to this namespace. When you create a private DNS namespace, Cloud Map automatically creates an Amazon Route 53 private hosted zone that has the same name as the namespace.</p>"""
    creator_request_id: NotRequired[
        "capo_servicediscovery.types.resource_id.ResourceId"
    ]
    """<p>A unique string that identifies the request and that allows failed <code>CreatePrivateDnsNamespace</code> requests to be retried without the risk of running the operation twice. <code>CreatorRequestId</code> can be any unique string (for example, a date/timestamp).</p>"""
    description: NotRequired[
        "capo_servicediscovery.types.resource_description.ResourceDescription"
    ]
    """<p>A description for the namespace.</p>"""
    vpc: "capo_servicediscovery.types.resource_id.ResourceId"
    """<p>The ID of the Amazon VPC that you want to associate the namespace with.</p>"""
    tags: NotRequired["capo_servicediscovery.types.tag_list.TagList"]
    """<p>The tags to add to the namespace. Each tag consists of a key and an optional value that you define. Tags keys can be up to 128 characters in length, and tag values can be up to 256 characters in length.</p>"""
    properties: NotRequired[
        "capo_servicediscovery.types.private_dns_namespace_properties.PrivateDnsNamespaceProperties"
    ]
    """<p>Properties for the private DNS namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreatePrivateDnsNamespaceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "creator_request_id" in value:
        out["CreatorRequestId"] = value["creator_request_id"]
    if "description" in value:
        out["Description"] = value["description"]
    out["Vpc"] = value["vpc"]
    if "tags" in value:
        import capo_servicediscovery.types.tag_list

        out["Tags"] = capo_servicediscovery.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    if "properties" in value:
        import capo_servicediscovery.types.private_dns_namespace_properties

        out["Properties"] = (
            capo_servicediscovery.types.private_dns_namespace_properties._serialize_aws_json_1_1(
                value["properties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreatePrivateDnsNamespaceRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "creator_request_id" in value:
        out["CreatorRequestId"] = value["creator_request_id"]
    if "description" in value:
        out["Description"] = value["description"]
    out["Vpc"] = value["vpc"]
    if "tags" in value:
        import capo_servicediscovery.types.tag_list

        out["Tags"] = capo_servicediscovery.types.tag_list._serialize_cbor(
            value["tags"]
        )
    if "properties" in value:
        import capo_servicediscovery.types.private_dns_namespace_properties

        out["Properties"] = (
            capo_servicediscovery.types.private_dns_namespace_properties._serialize_cbor(
                value["properties"]
            )
        )
    return out
