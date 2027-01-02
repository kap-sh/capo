"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIpamInternetRegistryAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_internet_registry_association_set
    import capo_ec2.types.next_token


class DescribeIpamInternetRegistryAssociationsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results.</p>"""
    ipam_internet_registry_associations: NotRequired[
        "capo_ec2.types.ipam_internet_registry_association_set.IpamInternetRegistryAssociationSet"
    ]
    """<p>The internet registry associations.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeIpamInternetRegistryAssociationsResult:
    out: DescribeIpamInternetRegistryAssociationsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_ipam_internet_registry_associations = el.find(
        "ipamInternetRegistryAssociationSet"
    )
    if child_ipam_internet_registry_associations is not None:
        import capo_ec2.types.ipam_internet_registry_association_set

        out["ipam_internet_registry_associations"] = (
            capo_ec2.types.ipam_internet_registry_association_set._deserialize_ec2_query(
                child_ipam_internet_registry_associations
            )
        )
    return out
