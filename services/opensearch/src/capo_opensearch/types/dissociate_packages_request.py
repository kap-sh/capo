"""Generated from Smithy shape ``com.amazonaws.opensearch#DissociatePackagesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.package_id_list


class DissociatePackagesRequest(TypedDict, closed=True):
    package_list: "capo_opensearch.types.package_id_list.PackageIDList"
    """<p>A list of package IDs to be dissociated from a domain.</p>"""
    domain_name: "capo_opensearch.types.domain_name.DomainName"


# --- restJson1 ser/de ---
def _serialize_json(value: DissociatePackagesRequest) -> dict:
    out: dict = {}
    import capo_opensearch.types.package_id_list

    out["PackageList"] = capo_opensearch.types.package_id_list._serialize_json(
        value["package_list"]
    )
    out["DomainName"] = value["domain_name"]
    return out
