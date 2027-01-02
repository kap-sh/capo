"""Generated from Smithy shape ``com.amazonaws.finspacedata#ResourcePermission``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.string_value_length1to250


class ResourcePermission(TypedDict, closed=True):
    permission: NotRequired[
        "capo_finspace_data.types.string_value_length1to250.StringValueLength1to250"
    ]
    """<p>Permission for a resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcePermission) -> dict:
    out: dict = {}
    if "permission" in value:
        out["permission"] = value["permission"]
    return out
