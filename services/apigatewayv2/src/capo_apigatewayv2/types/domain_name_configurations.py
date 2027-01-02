"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#DomainNameConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apigatewayv2.types.domain_name_configuration

DomainNameConfigurations: TypeAlias = list[
    "capo_apigatewayv2.types.domain_name_configuration.DomainNameConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DomainNameConfigurations) -> list:
    import capo_apigatewayv2.types.domain_name_configuration

    out: list = []
    for item in value:
        out.append(
            capo_apigatewayv2.types.domain_name_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> DomainNameConfigurations:
    import capo_apigatewayv2.types.domain_name_configuration

    out: DomainNameConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apigatewayv2.types.domain_name_configuration._deserialize_json(item)
        )
    return out
