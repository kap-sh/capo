"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ListSubjectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.subject_summaries


class ListSubjectsResponse(TypedDict, closed=True):
    subjects: NotRequired["capo_rolesanywhere.types.subject_summaries.SubjectSummaries"]
    """<p>A list of subjects.</p>"""
    next_token: NotRequired["str"]
    """<p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSubjectsResponse:
    out: ListSubjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("subjects") is not None:
        import capo_rolesanywhere.types.subject_summaries

        out["subjects"] = capo_rolesanywhere.types.subject_summaries._deserialize_json(
            data["subjects"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
