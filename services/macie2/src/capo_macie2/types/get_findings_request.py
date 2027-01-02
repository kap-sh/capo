"""Generated from Smithy shape ``com.amazonaws.macie2#GetFindingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of__string
    import capo_macie2.types.sort_criteria


class GetFindingsRequest(TypedDict, closed=True):
    finding_ids: NotRequired["capo_macie2.types.__list_of__string.__listOf__string"]
    """<p>An array of strings that lists the unique identifiers for the findings to retrieve. You can specify as many as 50 unique identifiers in this array.</p>"""
    sort_criteria: NotRequired["capo_macie2.types.sort_criteria.SortCriteria"]
    """<p>The criteria for sorting the results of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFindingsRequest) -> dict:
    out: dict = {}
    if "finding_ids" in value:
        import capo_macie2.types.__list_of__string

        out["findingIds"] = capo_macie2.types.__list_of__string._serialize_json(
            value["finding_ids"]
        )
    if "sort_criteria" in value:
        import capo_macie2.types.sort_criteria

        out["sortCriteria"] = capo_macie2.types.sort_criteria._serialize_json(
            value["sort_criteria"]
        )
    return out
