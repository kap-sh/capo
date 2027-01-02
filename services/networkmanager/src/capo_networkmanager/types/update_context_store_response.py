"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateContextStoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.context_store


class UpdateContextStoreResponse(TypedDict, closed=True):
    context_store: NotRequired["capo_networkmanager.types.context_store.ContextStore"]
    """<p>Information about the context store.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateContextStoreResponse:
    out: UpdateContextStoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContextStore") is not None:
        import capo_networkmanager.types.context_store

        out["context_store"] = (
            capo_networkmanager.types.context_store._deserialize_json(
                data["ContextStore"]
            )
        )
    return out
