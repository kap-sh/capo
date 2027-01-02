"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#RouteParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.parameter_constraints

RouteParameters: TypeAlias = dict[
    "capo_apigatewayv2.types.__string.__string",
    "capo_apigatewayv2.types.parameter_constraints.ParameterConstraints",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RouteParameters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_apigatewayv2.types.parameter_constraints

        out[key] = capo_apigatewayv2.types.parameter_constraints._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> RouteParameters:
    out: RouteParameters = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_apigatewayv2.types.parameter_constraints

        out[key] = capo_apigatewayv2.types.parameter_constraints._deserialize_json(
            value
        )
    return out
