"""Generated from Smithy shape ``com.amazonaws.quicksight#SheetImageStaticFileSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.short_restrictive_resource_id


class SheetImageStaticFileSource(TypedDict, closed=True):
    static_file_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the static file that contains the image.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SheetImageStaticFileSource) -> dict:
    out: dict = {}
    out["StaticFileId"] = value["static_file_id"]
    return out


def _deserialize_json(data: dict) -> SheetImageStaticFileSource:
    out: SheetImageStaticFileSource = {}  # type: ignore[typeddict-item]
    if data.get("StaticFileId") is not None:
        out["static_file_id"] = data["StaticFileId"]
    else:
        out["static_file_id"] = ""
    return out
