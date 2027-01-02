"""Generated from Smithy shape ``com.amazonaws.glue#DeleteSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class DeleteSessionResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Returns the ID of the deleted session.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteSessionResponse:
    out: DeleteSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
