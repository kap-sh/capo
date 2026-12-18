"""Generated from Smithy shape ``com.amazonaws.macie2#ListSensitivityInspectionTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.max_results


class ListSensitivityInspectionTemplatesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_macie2.types.max_results.MaxResults"]
    """<p>The maximum number of items to include in each page of a paginated response.</p>"""
    next_token: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The nextToken string that specifies which page of results to return in a paginated response.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSensitivityInspectionTemplatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSensitivityInspectionTemplatesRequest:
    out: ListSensitivityInspectionTemplatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
