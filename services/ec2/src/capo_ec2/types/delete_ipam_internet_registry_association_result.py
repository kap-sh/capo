"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteIpamInternetRegistryAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_internet_registry_association


class DeleteIpamInternetRegistryAssociationResult(TypedDict, closed=True):
    ipam_internet_registry_association: NotRequired[
        "capo_ec2.types.ipam_internet_registry_association.IpamInternetRegistryAssociation"
    ]
    """<p>Information about the deleted internet registry association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteIpamInternetRegistryAssociationResult:
    out: DeleteIpamInternetRegistryAssociationResult = {}  # type: ignore[typeddict-item]
    child_ipam_internet_registry_association = el.find(
        "ipamInternetRegistryAssociation"
    )
    if child_ipam_internet_registry_association is not None:
        import capo_ec2.types.ipam_internet_registry_association

        out["ipam_internet_registry_association"] = (
            capo_ec2.types.ipam_internet_registry_association._deserialize_ec2_query(
                child_ipam_internet_registry_association
            )
        )
    return out
