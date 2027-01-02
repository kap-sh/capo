"""Generated from Smithy shape ``com.amazonaws.networkmanager#AssociateContextStoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.context_store_association


class AssociateContextStoreResponse(TypedDict, closed=True):
    context_store_association: NotRequired[
        "capo_networkmanager.types.context_store_association.ContextStoreAssociation"
    ]
    """<p>Information about the context store association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateContextStoreResponse:
    out: AssociateContextStoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContextStoreAssociation") is not None:
        import capo_networkmanager.types.context_store_association

        out["context_store_association"] = (
            capo_networkmanager.types.context_store_association._deserialize_json(
                data["ContextStoreAssociation"]
            )
        )
    return out
