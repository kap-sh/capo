"""Generated from Smithy shape ``com.amazonaws.macie2#SensitivityInspectionTemplatesEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class SensitivityInspectionTemplatesEntry(TypedDict, closed=True):
    id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the sensitivity inspection template.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the sensitivity inspection template: automated-sensitive-data-discovery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SensitivityInspectionTemplatesEntry:
    out: SensitivityInspectionTemplatesEntry = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
