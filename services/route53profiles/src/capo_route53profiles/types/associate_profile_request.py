"""Generated from Smithy shape ``com.amazonaws.route53profiles#AssociateProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53profiles.types.name
    import capo_route53profiles.types.priority
    import capo_route53profiles.types.resource_id
    import capo_route53profiles.types.tag_list


class AssociateProfileRequest(TypedDict, closed=True):
    profile_id: "capo_route53profiles.types.resource_id.ResourceId"
    """<p> ID of the Profile. </p>"""
    resource_id: "capo_route53profiles.types.resource_id.ResourceId"
    """<p> The ID of the VPC. </p>"""
    name: "capo_route53profiles.types.name.Name"
    """<p> A name for the association. </p>"""
    tags: NotRequired["capo_route53profiles.types.tag_list.TagList"]
    """<p> A list of the tag keys and values that you want to identify the Profile association. </p>"""
    priority: NotRequired["capo_route53profiles.types.priority.Priority"]
    """<p> The priority of the Profile association. Route 53 VPC Resolver evaluates the Profile associations for a VPC in priority order, starting with the lowest value. </p> <p> When the VPC already has a Profile association, you must specify a priority that no other Profile association for the VPC uses. If you omit the priority for the first association with a VPC, the association gets priority 100. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateProfileRequest) -> dict:
    out: dict = {}
    out["ProfileId"] = value["profile_id"]
    out["ResourceId"] = value["resource_id"]
    out["Name"] = value["name"]
    if "tags" in value:
        import capo_route53profiles.types.tag_list

        out["Tags"] = capo_route53profiles.types.tag_list._serialize_json(value["tags"])
    if "priority" in value:
        out["Priority"] = value["priority"]
    return out
