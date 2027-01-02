"""Generated from Smithy shape ``com.amazonaws.appsync#DisassociateSourceGraphqlApiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.source_api_association_status


class DisassociateSourceGraphqlApiResponse(TypedDict, closed=True):
    source_api_association_status: NotRequired[
        "capo_appsync.types.source_api_association_status.SourceApiAssociationStatus"
    ]
    """<p>The state of the source API association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateSourceGraphqlApiResponse:
    out: DisassociateSourceGraphqlApiResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceApiAssociationStatus") is not None:
        import capo_appsync.types.source_api_association_status

        out["source_api_association_status"] = (
            capo_appsync.types.source_api_association_status._deserialize_json(
                data["sourceApiAssociationStatus"]
            )
        )
    return out
