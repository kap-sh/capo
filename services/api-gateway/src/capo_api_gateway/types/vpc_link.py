"""Generated from Smithy shape ``com.amazonaws.apigateway#VpcLink``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_api_gateway.types.list_of_string
    import capo_api_gateway.types.map_of_string_to_string
    import capo_api_gateway.types.string
    import capo_api_gateway.types.vpc_link_status


class VpcLink(TypedDict, closed=True):
    id: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The identifier of the VpcLink. It is used in an Integration to reference this VpcLink.</p>"""
    name: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The name used to label and identify the VPC link.</p>"""
    description: NotRequired["capo_api_gateway.types.string.String"]
    """<p>The description of the VPC link.</p>"""
    target_arns: NotRequired["capo_api_gateway.types.list_of_string.ListOfString"]
    """<p>The ARN of the network load balancer of the VPC targeted by the VPC link. The network load balancer must be owned by the same Amazon Web Services account of the API owner.</p>"""
    status: NotRequired["capo_api_gateway.types.vpc_link_status.VpcLinkStatus"]
    """<p>The status of the VPC link. The valid values are <code>AVAILABLE</code>, <code>PENDING</code>, <code>DELETING</code>, or <code>FAILED</code>. Deploying an API will wait if the status is <code>PENDING</code> and will fail if the status is <code>DELETING</code>. </p>"""
    status_message: NotRequired["capo_api_gateway.types.string.String"]
    """<p>A description about the VPC link status.</p>"""
    tags: NotRequired[
        "capo_api_gateway.types.map_of_string_to_string.MapOfStringToString"
    ]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcLink:
    out: VpcLink = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("targetArns") is not None:
        import capo_api_gateway.types.list_of_string

        out["target_arns"] = capo_api_gateway.types.list_of_string._deserialize_json(
            data["targetArns"]
        )
    if data.get("status") is not None:
        import capo_api_gateway.types.vpc_link_status

        out["status"] = capo_api_gateway.types.vpc_link_status._deserialize_json(
            data["status"]
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("tags") is not None:
        import capo_api_gateway.types.map_of_string_to_string

        out["tags"] = capo_api_gateway.types.map_of_string_to_string._deserialize_json(
            data["tags"]
        )
    return out
