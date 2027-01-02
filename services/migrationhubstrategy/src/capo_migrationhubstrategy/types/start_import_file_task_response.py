"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#StartImportFileTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string


class StartImportFileTaskResponse(TypedDict, closed=True):
    id: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The ID for a specific import task. The ID is unique within an AWS account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartImportFileTaskResponse:
    out: StartImportFileTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
