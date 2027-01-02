"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateDomainNameRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.domain_name_configurations
    import capo_apigatewayv2.types.mutual_tls_authentication_input
    import capo_apigatewayv2.types.routing_mode


class UpdateDomainNameRequest(TypedDict, closed=True):
    domain_name: "capo_apigatewayv2.types.__string.__string"
    """<p>The domain name.</p>"""
    domain_name_configurations: NotRequired[
        "capo_apigatewayv2.types.domain_name_configurations.DomainNameConfigurations"
    ]
    """<p>The domain name configurations.</p>"""
    mutual_tls_authentication: NotRequired[
        "capo_apigatewayv2.types.mutual_tls_authentication_input.MutualTlsAuthenticationInput"
    ]
    """<p>The mutual TLS authentication configuration for a custom domain name.</p>"""
    routing_mode: NotRequired["capo_apigatewayv2.types.routing_mode.RoutingMode"]
    """<p>The routing mode.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateDomainNameRequest) -> dict:
    out: dict = {}
    if "domain_name_configurations" in value:
        import capo_apigatewayv2.types.domain_name_configurations

        out["domainNameConfigurations"] = (
            capo_apigatewayv2.types.domain_name_configurations._serialize_json(
                value["domain_name_configurations"]
            )
        )
    if "mutual_tls_authentication" in value:
        import capo_apigatewayv2.types.mutual_tls_authentication_input

        out["mutualTlsAuthentication"] = (
            capo_apigatewayv2.types.mutual_tls_authentication_input._serialize_json(
                value["mutual_tls_authentication"]
            )
        )
    if "routing_mode" in value:
        import capo_apigatewayv2.types.routing_mode

        out["routingMode"] = capo_apigatewayv2.types.routing_mode._serialize_json(
            value["routing_mode"]
        )
    return out
