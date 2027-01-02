"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateLinkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.link_association


class DisassociateLinkResponse(TypedDict, closed=True):
    link_association: NotRequired[
        "capo_networkmanager.types.link_association.LinkAssociation"
    ]
    """<p>Information about the link association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateLinkResponse:
    out: DisassociateLinkResponse = {}  # type: ignore[typeddict-item]
    if data.get("LinkAssociation") is not None:
        import capo_networkmanager.types.link_association

        out["link_association"] = (
            capo_networkmanager.types.link_association._deserialize_json(
                data["LinkAssociation"]
            )
        )
    return out
