"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#IdentifierParts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max20
    import capo_apigatewayv2.types.__string_min1_max50
    import capo_apigatewayv2.types.__string_min1_max128
    import capo_apigatewayv2.types.__string_min1_max4096


class IdentifierParts(TypedDict, closed=True):
    method: NotRequired["capo_apigatewayv2.types.__string_min1_max20.__stringMin1Max20"]
    """<p>The method of the product REST endpoint.</p>"""
    path: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max4096.__stringMin1Max4096"
    ]
    """<p>The path of the product REST endpoint.</p>"""
    rest_api_id: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max50.__stringMin1Max50"
    ]
    """<p>The REST API ID of the product REST endpoint.</p>"""
    stage: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max128.__stringMin1Max128"
    ]
    """<p>The stage of the product REST endpoint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IdentifierParts) -> dict:
    out: dict = {}
    if "method" in value:
        out["method"] = value["method"]
    if "path" in value:
        out["path"] = value["path"]
    if "rest_api_id" in value:
        out["restApiId"] = value["rest_api_id"]
    if "stage" in value:
        out["stage"] = value["stage"]
    return out


def _deserialize_json(data: dict) -> IdentifierParts:
    out: IdentifierParts = {}  # type: ignore[typeddict-item]
    if data.get("method") is not None:
        out["method"] = data["method"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("restApiId") is not None:
        out["rest_api_id"] = data["restApiId"]
    if data.get("stage") is not None:
        out["stage"] = data["stage"]
    return out
