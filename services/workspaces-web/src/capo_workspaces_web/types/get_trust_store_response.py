"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetTrustStoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.trust_store


class GetTrustStoreResponse(TypedDict, closed=True):
    trust_store: NotRequired["capo_workspaces_web.types.trust_store.TrustStore"]
    """<p>The trust store.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTrustStoreResponse:
    out: GetTrustStoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("trustStore") is not None:
        import capo_workspaces_web.types.trust_store

        out["trust_store"] = capo_workspaces_web.types.trust_store._deserialize_json(
            data["trustStore"]
        )
    return out
