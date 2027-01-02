"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#SubjectDetailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.subject_detail


class SubjectDetailResponse(TypedDict, closed=True):
    subject: NotRequired["capo_rolesanywhere.types.subject_detail.SubjectDetail"]
    """<p>The state of the subject after a read or write operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubjectDetailResponse:
    out: SubjectDetailResponse = {}  # type: ignore[typeddict-item]
    if data.get("subject") is not None:
        import capo_rolesanywhere.types.subject_detail

        out["subject"] = capo_rolesanywhere.types.subject_detail._deserialize_json(
            data["subject"]
        )
    return out
