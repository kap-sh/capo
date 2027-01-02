"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateLinkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.link


class UpdateLinkResponse(TypedDict, closed=True):
    link: NotRequired["capo_networkmanager.types.link.Link"]
    """<p>Information about the link.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateLinkResponse:
    out: UpdateLinkResponse = {}  # type: ignore[typeddict-item]
    if data.get("Link") is not None:
        import capo_networkmanager.types.link

        out["link"] = capo_networkmanager.types.link._deserialize_json(data["Link"])
    return out
