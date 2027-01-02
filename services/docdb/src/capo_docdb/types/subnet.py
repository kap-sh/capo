"""Generated from Smithy shape ``com.amazonaws.docdb#Subnet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.availability_zone
    import capo_docdb.types.string


class Subnet(TypedDict, closed=True):
    subnet_identifier: NotRequired["capo_docdb.types.string.String"]
    """<p>Specifies the identifier of the subnet.</p>"""
    subnet_availability_zone: NotRequired[
        "capo_docdb.types.availability_zone.AvailabilityZone"
    ]
    """<p>Specifies the Availability Zone for the subnet.</p>"""
    subnet_status: NotRequired["capo_docdb.types.string.String"]
    """<p>Specifies the status of the subnet.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Subnet:
    out: Subnet = {}  # type: ignore[typeddict-item]
    child_subnet_identifier = el.find("SubnetIdentifier")
    if child_subnet_identifier is not None:
        out["subnet_identifier"] = str(child_subnet_identifier.text or "")
    child_subnet_availability_zone = el.find("SubnetAvailabilityZone")
    if child_subnet_availability_zone is not None:
        import capo_docdb.types.availability_zone

        out["subnet_availability_zone"] = (
            capo_docdb.types.availability_zone._deserialize_query(
                child_subnet_availability_zone
            )
        )
    child_subnet_status = el.find("SubnetStatus")
    if child_subnet_status is not None:
        out["subnet_status"] = str(child_subnet_status.text or "")
    return out
