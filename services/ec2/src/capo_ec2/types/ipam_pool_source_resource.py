"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolSourceResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_source_resource_type
    import capo_ec2.types.string


class IpamPoolSourceResource(TypedDict, closed=True):
    resource_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The source resource ID.</p>"""
    resource_type: NotRequired[
        "capo_ec2.types.ipam_pool_source_resource_type.IpamPoolSourceResourceType"
    ]
    """<p>The source resource type.</p>"""
    resource_region: NotRequired["capo_ec2.types.string.String"]
    """<p>The source resource Region.</p>"""
    resource_owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The source resource owner.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> IpamPoolSourceResource:
    out: IpamPoolSourceResource = {}  # type: ignore[typeddict-item]
    child_resource_id = el.find("resourceId")
    if child_resource_id is not None:
        out["resource_id"] = str(child_resource_id.text or "")
    child_resource_type = el.find("resourceType")
    if child_resource_type is not None:
        import capo_ec2.types.ipam_pool_source_resource_type

        out["resource_type"] = (
            capo_ec2.types.ipam_pool_source_resource_type._deserialize_ec2_query(
                child_resource_type
            )
        )
    child_resource_region = el.find("resourceRegion")
    if child_resource_region is not None:
        out["resource_region"] = str(child_resource_region.text or "")
    child_resource_owner = el.find("resourceOwner")
    if child_resource_owner is not None:
        out["resource_owner"] = str(child_resource_owner.text or "")
    return out
