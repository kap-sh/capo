"""Generated from Smithy shape ``com.amazonaws.route53profiles#UpdateProfileResourceAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.name
    import capo_route53profiles.types.resource_id
    import capo_route53profiles.types.resource_properties


class UpdateProfileResourceAssociationRequest(TypedDict, closed=True):
    profile_resource_association_id: "capo_route53profiles.types.resource_id.ResourceId"
    """<p> ID of the resource association. </p>"""
    name: NotRequired["capo_route53profiles.types.name.Name"]
    """<p> Name of the resource association. </p>"""
    resource_properties: NotRequired[
        "capo_route53profiles.types.resource_properties.ResourceProperties"
    ]
    """<p> If you are adding a DNS Firewall rule group, include also a priority. The priority indicates the processing order for the rule groups, starting with the priority assinged the lowest value. </p> <p>The allowed values for priority are between 100 and 9900.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateProfileResourceAssociationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "resource_properties" in value:
        out["ResourceProperties"] = value["resource_properties"]
    return out


def deserialize_json(data: dict) -> UpdateProfileResourceAssociationRequest:
    out: UpdateProfileResourceAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ProfileResourceAssociationId") is not None:
        out["profile_resource_association_id"] = data["ProfileResourceAssociationId"]
    else:
        out["profile_resource_association_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ResourceProperties") is not None:
        out["resource_properties"] = data["ResourceProperties"]
    return out
