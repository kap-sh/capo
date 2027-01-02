"""Generated from Smithy shape ``com.amazonaws.apiportal#DisplayContent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.page_body
    import capo_apiportal.types.page_title


class DisplayContent(TypedDict, closed=True):
    title: "capo_apiportal.types.page_title.PageTitle"
    """The page title, from 1 to 255 characters."""
    body: "capo_apiportal.types.page_body.PageBody"
    """The Markdown body of the page, from 1 to 32,768 characters."""


# --- restJson1 ser/de ---
def _serialize_json(value: DisplayContent) -> dict:
    out: dict = {}
    out["title"] = value["title"]
    out["body"] = value["body"]
    return out


def _deserialize_json(data: dict) -> DisplayContent:
    out: DisplayContent = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("body") is not None:
        out["body"] = data["body"]
    else:
        out["body"] = ""
    return out
