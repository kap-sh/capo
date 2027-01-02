"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreateDomainNameRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.domain_name_configurations
    import capo_apigatewayv2.types.mutual_tls_authentication_input
    import capo_apigatewayv2.types.routing_mode
    import capo_apigatewayv2.types.string_with_length_between1_and512
    import capo_apigatewayv2.types.tags


class CreateDomainNameRequest(TypedDict, closed=True):
    domain_name: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and512.StringWithLengthBetween1And512"
    ]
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
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags associated with a domain name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDomainNameRequest) -> dict:
    out: dict = {}
    if "domain_name" in value:
        out["domainName"] = value["domain_name"]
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
    if "tags" in value:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._serialize_json(value["tags"])
    return out
