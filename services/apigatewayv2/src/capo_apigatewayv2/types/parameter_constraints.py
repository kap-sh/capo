"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#ParameterConstraints``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean


class ParameterConstraints(TypedDict, closed=True):
    required: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Whether or not the parameter is required.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterConstraints) -> dict:
    out: dict = {}
    if "required" in value:
        out["required"] = value["required"]
    return out


def _deserialize_json(data: dict) -> ParameterConstraints:
    out: ParameterConstraints = {}  # type: ignore[typeddict-item]
    if data.get("required") is not None:
        out["required"] = data["required"]
    return out
