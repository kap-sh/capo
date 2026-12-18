"""Generated from Smithy shape ``com.amazonaws.macie2#DeleteFindingsFilterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class DeleteFindingsFilterRequest(TypedDict, closed=True):
    id: "capo_macie2.types.__string.__string"
    """<p>The unique identifier for the Amazon Macie resource that the request applies to.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteFindingsFilterRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteFindingsFilterRequest:
    out: DeleteFindingsFilterRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
