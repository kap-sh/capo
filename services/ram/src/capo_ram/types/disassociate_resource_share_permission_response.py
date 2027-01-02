"""Generated from Smithy shape ``com.amazonaws.ram#DisassociateResourceSharePermissionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.boolean
    import capo_ram.types.string


class DisassociateResourceSharePermissionResponse(TypedDict, closed=True):
    return_value: NotRequired["capo_ram.types.boolean.Boolean"]
    """<p>A return value of <code>true</code> indicates that the request succeeded. A value of <code>false</code> indicates that the request failed.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateResourceSharePermissionResponse:
    out: DisassociateResourceSharePermissionResponse = {}  # type: ignore[typeddict-item]
    if data.get("returnValue") is not None:
        out["return_value"] = data["returnValue"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
