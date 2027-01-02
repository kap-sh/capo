"""Generated from Smithy shape ``com.amazonaws.ram#CreateResourceShareResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ram.types.resource_share
    import capo_ram.types.string


class CreateResourceShareResponse(TypedDict, closed=True):
    resource_share: NotRequired["capo_ram.types.resource_share.ResourceShare"]
    """<p>An object with information about the new resource share.</p>"""
    client_token: NotRequired["capo_ram.types.string.String"]
    """<p>The idempotency identifier associated with this request. If you want to repeat the same operation in an idempotent manner then you must include this value in the <code>clientToken</code> request parameter of that later call. All other parameters must also have the same values that you used in the first call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateResourceShareResponse:
    out: CreateResourceShareResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceShare") is not None:
        import capo_ram.types.resource_share

        out["resource_share"] = capo_ram.types.resource_share._deserialize_json(
            data["resourceShare"]
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
