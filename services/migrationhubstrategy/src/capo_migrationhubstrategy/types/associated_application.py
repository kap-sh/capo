"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AssociatedApplication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string


class AssociatedApplication(TypedDict, closed=True):
    name: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> Name of the application as defined in Application Discovery Service. </p>"""
    id: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> ID of the application as defined in Application Discovery Service. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedApplication:
    out: AssociatedApplication = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
