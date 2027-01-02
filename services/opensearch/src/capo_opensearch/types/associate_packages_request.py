"""Generated from Smithy shape ``com.amazonaws.opensearch#AssociatePackagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.package_details_for_association_list


class AssociatePackagesRequest(TypedDict, closed=True):
    package_list: "capo_opensearch.types.package_details_for_association_list.PackageDetailsForAssociationList"
    """<p>A list of packages and their prerequisites to be associated with a domain.</p>"""
    domain_name: "capo_opensearch.types.domain_name.DomainName"


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatePackagesRequest) -> dict:
    out: dict = {}
    import capo_opensearch.types.package_details_for_association_list

    out["PackageList"] = (
        capo_opensearch.types.package_details_for_association_list._serialize_json(
            value["package_list"]
        )
    )
    out["DomainName"] = value["domain_name"]
    return out
