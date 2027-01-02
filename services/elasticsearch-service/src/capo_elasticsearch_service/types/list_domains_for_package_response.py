"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#ListDomainsForPackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_package_details_list
    import capo_elasticsearch_service.types.string


class ListDomainsForPackageResponse(TypedDict, closed=True):
    domain_package_details_list: NotRequired[
        "capo_elasticsearch_service.types.domain_package_details_list.DomainPackageDetailsList"
    ]
    """<p>List of <code>DomainPackageDetails</code> objects.</p>"""
    next_token: NotRequired["capo_elasticsearch_service.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainsForPackageResponse:
    out: ListDomainsForPackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainPackageDetailsList") is not None:
        import capo_elasticsearch_service.types.domain_package_details_list

        out["domain_package_details_list"] = (
            capo_elasticsearch_service.types.domain_package_details_list._deserialize_json(
                data["DomainPackageDetailsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
