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
def serialize_json(value: UpdateDomainNameRequest) -> dict:
    out: dict = {}
    if "domain_name_configurations" in value:
        import capo_apigatewayv2.types.domain_name_configurations

        out["domainNameConfigurations"] = (
            capo_apigatewayv2.types.domain_name_configurations.serialize_json(
                value["domain_name_configurations"]
            )
        )
    if "mutual_tls_authentication" in value:
        import capo_apigatewayv2.types.mutual_tls_authentication_input

        out["mutualTlsAuthentication"] = (
            capo_apigatewayv2.types.mutual_tls_authentication_input.serialize_json(
                value["mutual_tls_authentication"]
            )
        )
    if "routing_mode" in value:
        import capo_apigatewayv2.types.routing_mode

        out["routingMode"] = capo_apigatewayv2.types.routing_mode.serialize_json(
            value["routing_mode"]
        )
    return out


def deserialize_json(data: dict) -> UpdateDomainNameRequest:
    out: UpdateDomainNameRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("domainNameConfigurations") is not None:
        import capo_apigatewayv2.types.domain_name_configurations

        out["domain_name_configurations"] = (
            capo_apigatewayv2.types.domain_name_configurations.deserialize_json(
                data["domainNameConfigurations"]
            )
        )
    if data.get("mutualTlsAuthentication") is not None:
        import capo_apigatewayv2.types.mutual_tls_authentication_input

        out["mutual_tls_authentication"] = (
            capo_apigatewayv2.types.mutual_tls_authentication_input.deserialize_json(
                data["mutualTlsAuthentication"]
            )
        )
    if data.get("routingMode") is not None:
        import capo_apigatewayv2.types.routing_mode

        out["routing_mode"] = capo_apigatewayv2.types.routing_mode.deserialize_json(
            data["routingMode"]
        )
    return out
