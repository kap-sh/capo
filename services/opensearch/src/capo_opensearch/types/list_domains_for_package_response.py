"""Generated from Smithy shape ``com.amazonaws.opensearch#ListDomainsForPackageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_package_details_list
    import capo_opensearch.types.string


class ListDomainsForPackageResponse(TypedDict, closed=True):
    domain_package_details_list: NotRequired[
        "capo_opensearch.types.domain_package_details_list.DomainPackageDetailsList"
    ]
    """<p>Information about all domains associated with a package.</p>"""
    next_token: NotRequired["capo_opensearch.types.string.String"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDomainsForPackageResponse:
    out: ListDomainsForPackageResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainPackageDetailsList") is not None:
        import capo_opensearch.types.domain_package_details_list

        out["domain_package_details_list"] = (
            capo_opensearch.types.domain_package_details_list._deserialize_json(
                data["DomainPackageDetailsList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
