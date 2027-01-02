"""Generated from Smithy shape ``com.amazonaws.artifact#ListReportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.next_token_attribute
    import capo_artifact.types.reports_list


class ListReportsResponse(TypedDict, closed=True):
    reports: NotRequired["capo_artifact.types.reports_list.ReportsList"]
    """<p>List of report resources.</p>"""
    next_token: NotRequired[
        "capo_artifact.types.next_token_attribute.NextTokenAttribute"
    ]
    """<p>Pagination token to request the next page of resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReportsResponse:
    out: ListReportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("reports") is not None:
        import capo_artifact.types.reports_list

        out["reports"] = capo_artifact.types.reports_list._deserialize_json(
            data["reports"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
