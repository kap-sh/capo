"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DisplayContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max255
    import capo_apigatewayv2.types.__string_min1_max32768


class DisplayContent(TypedDict, closed=True):
    body: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max32768.__stringMin1Max32768"
    ]
    """<p>The body.</p>"""
    title: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max255.__stringMin1Max255"
    ]
    """<p>The title.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisplayContent) -> dict:
    out: dict = {}
    if "body" in value:
        out["body"] = value["body"]
    if "title" in value:
        out["title"] = value["title"]
    return out


def _deserialize_json(data: dict) -> DisplayContent:
    out: DisplayContent = {}  # type: ignore[typeddict-item]
    if data.get("body") is not None:
        out["body"] = data["body"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    return out
