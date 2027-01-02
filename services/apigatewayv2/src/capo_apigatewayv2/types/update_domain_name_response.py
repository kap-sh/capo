"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateDomainNameResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.arn
    import capo_apigatewayv2.types.domain_name_configurations
    import capo_apigatewayv2.types.mutual_tls_authentication
    import capo_apigatewayv2.types.routing_mode
    import capo_apigatewayv2.types.selection_expression
    import capo_apigatewayv2.types.string_with_length_between1_and512
    import capo_apigatewayv2.types.tags


class UpdateDomainNameResponse(TypedDict, closed=True):
    api_mapping_selection_expression: NotRequired[
        "capo_apigatewayv2.types.selection_expression.SelectionExpression"
    ]
    """<p>The API mapping selection expression.</p>"""
    domain_name: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and512.StringWithLengthBetween1And512"
    ]
    """<p>The name of the DomainName resource.</p>"""
    domain_name_arn: NotRequired["capo_apigatewayv2.types.arn.Arn"]
    """<p>The ARN of the DomainName resource.</p>"""
    domain_name_configurations: NotRequired[
        "capo_apigatewayv2.types.domain_name_configurations.DomainNameConfigurations"
    ]
    """<p>The domain name configurations.</p>"""
    mutual_tls_authentication: NotRequired[
        "capo_apigatewayv2.types.mutual_tls_authentication.MutualTlsAuthentication"
    ]
    """<p>The mutual TLS authentication configuration for a custom domain name.</p>"""
    routing_mode: NotRequired["capo_apigatewayv2.types.routing_mode.RoutingMode"]
    """<p>The routing mode.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags associated with a domain name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDomainNameResponse:
    out: UpdateDomainNameResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiMappingSelectionExpression") is not None:
        out["api_mapping_selection_expression"] = data["apiMappingSelectionExpression"]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("domainNameArn") is not None:
        out["domain_name_arn"] = data["domainNameArn"]
    if data.get("domainNameConfigurations") is not None:
        import capo_apigatewayv2.types.domain_name_configurations

        out["domain_name_configurations"] = (
            capo_apigatewayv2.types.domain_name_configurations._deserialize_json(
                data["domainNameConfigurations"]
            )
        )
    if data.get("mutualTlsAuthentication") is not None:
        import capo_apigatewayv2.types.mutual_tls_authentication

        out["mutual_tls_authentication"] = (
            capo_apigatewayv2.types.mutual_tls_authentication._deserialize_json(
                data["mutualTlsAuthentication"]
            )
        )
    if data.get("routingMode") is not None:
        import capo_apigatewayv2.types.routing_mode

        out["routing_mode"] = capo_apigatewayv2.types.routing_mode._deserialize_json(
            data["routingMode"]
        )
    if data.get("tags") is not None:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._deserialize_json(data["tags"])
    return out
