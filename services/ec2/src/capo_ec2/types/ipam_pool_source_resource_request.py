"""Generated from Smithy shape ``com.amazonaws.ec2#IpamPoolSourceResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.ipam_pool_source_resource_type
    import capo_ec2.types.string


class IpamPoolSourceResourceRequest(TypedDict, closed=True):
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
def _serialize_ec2_query(
    value: IpamPoolSourceResourceRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_id" in value:
        pairs.append((f"{key_prefix}ResourceId", str(value["resource_id"])))
    if "resource_type" in value:
        import capo_ec2.types.ipam_pool_source_resource_type

        capo_ec2.types.ipam_pool_source_resource_type._serialize_ec2_query(
            value["resource_type"], pairs, f"{key_prefix}ResourceType"
        )
    if "resource_region" in value:
        pairs.append((f"{key_prefix}ResourceRegion", str(value["resource_region"])))
    if "resource_owner" in value:
        pairs.append((f"{key_prefix}ResourceOwner", str(value["resource_owner"])))
