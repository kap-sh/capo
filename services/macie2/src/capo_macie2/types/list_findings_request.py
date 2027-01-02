"""Generated from Smithy shape ``com.amazonaws.macie2#ListFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__integer
    import capo_macie2.types.__string
    import capo_macie2.types.finding_criteria
    import capo_macie2.types.sort_criteria


class ListFindingsRequest(TypedDict, closed=True):
    finding_criteria: NotRequired["capo_macie2.types.finding_criteria.FindingCriteria"]
    """<p>The criteria to use to filter the results.</p>"""
    max_results: NotRequired["capo_macie2.types.__integer.__integer"]
    """<p>The maximum number of items to include in each page of the response.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The nextToken string that specifies which page of results to return in a paginated response.</p>"""
    sort_criteria: NotRequired["capo_macie2.types.sort_criteria.SortCriteria"]
    """<p>The criteria to use to sort the results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListFindingsRequest) -> dict:
    out: dict = {}
    if "finding_criteria" in value:
        import capo_macie2.types.finding_criteria

        out["findingCriteria"] = capo_macie2.types.finding_criteria._serialize_json(
            value["finding_criteria"]
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "sort_criteria" in value:
        import capo_macie2.types.sort_criteria

        out["sortCriteria"] = capo_macie2.types.sort_criteria._serialize_json(
            value["sort_criteria"]
        )
    return out
