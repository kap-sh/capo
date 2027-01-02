"""Generated from Smithy shape ``com.amazonaws.ram#DeletePermissionVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.boolean
    import capo_ram.types.permission_status
    import capo_ram.types.string


class DeletePermissionVersionResponse(TypedDict, closed=True):
    return_value: NotRequired["capo_ram.types.boolean.Boolean"]
    """<p>A boolean value that indicates whether the operation is successful.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""
    permission_status: NotRequired["capo_ram.types.permission_status.PermissionStatus"]
    """<p>This operation is performed asynchronously, and this response parameter indicates the current status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeletePermissionVersionResponse:
    out: DeletePermissionVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("returnValue") is not None:
        out["return_value"] = data["returnValue"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("permissionStatus") is not None:
        import capo_ram.types.permission_status

        out["permission_status"] = capo_ram.types.permission_status._deserialize_json(
            data["permissionStatus"]
        )
    return out
