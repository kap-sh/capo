"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#EndpointConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string_min1_max64
    import capo_apigatewayv2.types.__string_min3_max256
    import capo_apigatewayv2.types.__string_min10_max2048


class EndpointConfigurationResponse(TypedDict, closed=True):
    certificate_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max2048.__stringMin10Max2048"
    ]
    """<p>The ARN of the ACM certificate.</p>"""
    domain_name: NotRequired[
        "capo_apigatewayv2.types.__string_min3_max256.__stringMin3Max256"
    ]
    """<p>The domain name.</p>"""
    portal_default_domain_name: NotRequired[
        "capo_apigatewayv2.types.__string_min3_max256.__stringMin3Max256"
    ]
    """<p>The portal default domain name. This domain name is generated and managed by API Gateway.</p>"""
    portal_domain_hosted_zone_id: NotRequired[
        "capo_apigatewayv2.types.__string_min1_max64.__stringMin1Max64"
    ]
    """<p>The portal domain hosted zone identifier.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EndpointConfigurationResponse:
    out: EndpointConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("portalDefaultDomainName") is not None:
        out["portal_default_domain_name"] = data["portalDefaultDomainName"]
    if data.get("portalDomainHostedZoneId") is not None:
        out["portal_domain_hosted_zone_id"] = data["portalDomainHostedZoneId"]
    return out
