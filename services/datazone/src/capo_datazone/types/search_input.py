"""Generated from Smithy shape ``com.amazonaws.datazone#SearchInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.filter_clause
    import capo_datazone.types.inventory_search_scope
    import capo_datazone.types.max_results
    import capo_datazone.types.pagination_token
    import capo_datazone.types.project_id
    import capo_datazone.types.search_in_list
    import capo_datazone.types.search_output_additional_attributes
    import capo_datazone.types.search_sort
    import capo_datazone.types.search_text


class SearchInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain.</p>"""
    owning_project_identifier: NotRequired["capo_datazone.types.project_id.ProjectId"]
    """<p>The identifier of the owning project specified for the search.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call to <code>Search</code>. When the number of results to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>Search</code> to list the next set of results.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of results is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of results, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>Search</code> to list the next set of results.</p>"""
    search_scope: "capo_datazone.types.inventory_search_scope.InventorySearchScope"
    """<p>The scope of the search.</p>"""
    search_text: NotRequired["capo_datazone.types.search_text.SearchText"]
    """<p>Specifies the text for which to search.</p>"""
    search_in: NotRequired["capo_datazone.types.search_in_list.SearchInList"]
    """<p>The details of the search.</p>"""
    filters: NotRequired["capo_datazone.types.filter_clause.FilterClause"]
    """<p>Specifies the search filters.</p>"""
    sort: NotRequired["capo_datazone.types.search_sort.SearchSort"]
    """<p>Specifies the way in which the search results are to be sorted.</p>"""
    additional_attributes: NotRequired[
        "capo_datazone.types.search_output_additional_attributes.SearchOutputAdditionalAttributes"
    ]
    """<p>Specifies additional attributes for the <code>Search</code> action.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchInput) -> dict:
    out: dict = {}
    if "owning_project_identifier" in value:
        out["owningProjectIdentifier"] = value["owning_project_identifier"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_datazone.types.inventory_search_scope

    out["searchScope"] = capo_datazone.types.inventory_search_scope._serialize_json(
        value["search_scope"]
    )
    if "search_text" in value:
        out["searchText"] = value["search_text"]
    if "search_in" in value:
        import capo_datazone.types.search_in_list

        out["searchIn"] = capo_datazone.types.search_in_list._serialize_json(
            value["search_in"]
        )
    if "filters" in value:
        import capo_datazone.types.filter_clause

        out["filters"] = capo_datazone.types.filter_clause._serialize_json(
            value["filters"]
        )
    if "sort" in value:
        import capo_datazone.types.search_sort

        out["sort"] = capo_datazone.types.search_sort._serialize_json(value["sort"])
    if "additional_attributes" in value:
        import capo_datazone.types.search_output_additional_attributes

        out["additionalAttributes"] = (
            capo_datazone.types.search_output_additional_attributes._serialize_json(
                value["additional_attributes"]
            )
        )
    return out
