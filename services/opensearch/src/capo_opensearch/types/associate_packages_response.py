"""Generated from Smithy shape ``com.amazonaws.opensearch#AssociatePackagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_package_details_list


class AssociatePackagesResponse(TypedDict, closed=True):
    domain_package_details_list: NotRequired[
        "capo_opensearch.types.domain_package_details_list.DomainPackageDetailsList"
    ]
    """<p>List of information about packages that are associated with a domain. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatePackagesResponse:
    out: AssociatePackagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainPackageDetailsList") is not None:
        import capo_opensearch.types.domain_package_details_list

        out["domain_package_details_list"] = (
            capo_opensearch.types.domain_package_details_list._deserialize_json(
                data["DomainPackageDetailsList"]
            )
        )
    return out
