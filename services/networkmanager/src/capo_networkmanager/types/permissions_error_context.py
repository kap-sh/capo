"""Generated from Smithy shape ``com.amazonaws.networkmanager#PermissionsErrorContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.server_side_string


class PermissionsErrorContext(TypedDict, closed=True):
    missing_permission: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The missing permissions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PermissionsErrorContext:
    out: PermissionsErrorContext = {}  # type: ignore[typeddict-item]
    if data.get("MissingPermission") is not None:
        out["missing_permission"] = data["MissingPermission"]
    return out
