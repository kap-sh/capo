"""Generated from Smithy shape ``com.amazonaws.appsync#AssociateSourceGraphqlApiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.source_api_association


class AssociateSourceGraphqlApiResponse(TypedDict, closed=True):
    source_api_association: NotRequired[
        "capo_appsync.types.source_api_association.SourceApiAssociation"
    ]
    """<p>The <code>SourceApiAssociation</code> object data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateSourceGraphqlApiResponse:
    out: AssociateSourceGraphqlApiResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceApiAssociation") is not None:
        import capo_appsync.types.source_api_association

        out["source_api_association"] = (
            capo_appsync.types.source_api_association._deserialize_json(
                data["sourceApiAssociation"]
            )
        )
    return out
