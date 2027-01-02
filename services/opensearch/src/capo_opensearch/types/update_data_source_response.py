"""Generated from Smithy shape ``com.amazonaws.opensearch#UpdateDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.string


class UpdateDataSourceResponse(TypedDict, closed=True):
    message: NotRequired["capo_opensearch.types.string.String"]
    """<p>A message associated with the updated data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDataSourceResponse:
    out: UpdateDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
