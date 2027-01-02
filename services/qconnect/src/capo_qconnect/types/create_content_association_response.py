"""Generated from Smithy shape ``com.amazonaws.qconnect#CreateContentAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.content_association_data


class CreateContentAssociationResponse(TypedDict, closed=True):
    content_association: NotRequired[
        "capo_qconnect.types.content_association_data.ContentAssociationData"
    ]
    """<p>The association between Amazon Q in Connect content and another resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContentAssociationResponse:
    out: CreateContentAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("contentAssociation") is not None:
        import capo_qconnect.types.content_association_data

        out["content_association"] = (
            capo_qconnect.types.content_association_data._deserialize_json(
                data["contentAssociation"]
            )
        )
    return out
