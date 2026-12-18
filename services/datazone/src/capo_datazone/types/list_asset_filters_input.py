"""Generated from Smithy shape ``com.amazonaws.datazone#ListAssetFiltersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.domain_id
    import capo_datazone.types.filter_status
    import capo_datazone.types.max_results
    import capo_datazone.types.pagination_token


class ListAssetFiltersInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where you want to list asset filters.</p>"""
    asset_identifier: "capo_datazone.types.asset_id.AssetId"
    """<p>The ID of the data asset.</p>"""
    status: NotRequired["capo_datazone.types.filter_status.FilterStatus"]
    """<p>The status of the asset filter.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of asset filters is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of asset filters, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListAssetFilters</code> to list the next set of asset filters.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of asset filters to return in a single call to <code>ListAssetFilters</code>. When the number of asset filters to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>ListAssetFilters</code> to list the next set of asset filters.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssetFiltersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssetFiltersInput:
    out: ListAssetFiltersInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("assetIdentifier") is not None:
        out["asset_identifier"] = data["assetIdentifier"]
    else:
        out["asset_identifier"] = ""
    if data.get("status") is not None:
        import capo_datazone.types.filter_status

        out["status"] = capo_datazone.types.filter_status.deserialize_json(
            data["status"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
