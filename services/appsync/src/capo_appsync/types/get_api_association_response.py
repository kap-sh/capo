"""Generated from Smithy shape ``com.amazonaws.appsync#GetApiAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.api_association


class GetApiAssociationResponse(TypedDict, closed=True):
    api_association: NotRequired["capo_appsync.types.api_association.ApiAssociation"]
    """<p>The <code>ApiAssociation</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApiAssociationResponse:
    out: GetApiAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiAssociation") is not None:
        import capo_appsync.types.api_association

        out["api_association"] = capo_appsync.types.api_association._deserialize_json(
            data["apiAssociation"]
        )
    return out
