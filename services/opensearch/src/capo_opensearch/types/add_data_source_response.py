"""Generated from Smithy shape ``com.amazonaws.opensearch#AddDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.string


class AddDataSourceResponse(TypedDict, closed=True):
    message: NotRequired["capo_opensearch.types.string.String"]
    """<p>A message associated with creation of the data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AddDataSourceResponse:
    out: AddDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
