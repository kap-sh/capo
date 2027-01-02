"""Generated from Smithy shape ``com.amazonaws.glue#StopSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class StopSessionResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Returns the Id of the stopped session.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StopSessionResponse:
    out: StopSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
