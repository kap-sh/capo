"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#GetModelTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string


class GetModelTemplateResponse(TypedDict, closed=True):
    value: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The template value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetModelTemplateResponse:
    out: GetModelTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
