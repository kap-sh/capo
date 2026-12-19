"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_authorization_type_list
    import capo_marketplace_discovery.types.api_endpoint_schema_list
    import capo_marketplace_discovery.types.api_endpoint_type
    import capo_marketplace_discovery.types.api_endpoint_url_parameter_list
    import capo_marketplace_discovery.types.api_integration_protocol_list
    import capo_marketplace_discovery.types.url


class ApiEndpoint(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of this endpoint.</p>"""
    endpoint_type: NotRequired[
        "capo_marketplace_discovery.types.api_endpoint_type.ApiEndpointType"
    ]
    """<p>The behavior of this endpoint, which determines whether the URL is static or contains placeholder variables.</p>"""
    endpoint_url: NotRequired["capo_marketplace_discovery.types.url.URL"]
    """<p>The URL of this endpoint. It can include Request for Comments (RFC) 6570 Level 1 placeholders when <code>endpointType</code> is <code>DYNAMIC</code>.</p>"""
    description: NotRequired["str"]
    """<p>A description of this endpoint.</p>"""
    authorization_types: NotRequired[
        "capo_marketplace_discovery.types.api_authorization_type_list.ApiAuthorizationTypeList"
    ]
    """<p>The authorization types supported by this endpoint.</p>"""
    integration_protocols: NotRequired[
        "capo_marketplace_discovery.types.api_integration_protocol_list.ApiIntegrationProtocolList"
    ]
    """<p>The integration protocols supported by this endpoint.</p>"""
    schemas: NotRequired[
        "capo_marketplace_discovery.types.api_endpoint_schema_list.ApiEndpointSchemaList"
    ]
    """<p>The schemas describing this endpoint.</p>"""
    endpoint_url_parameters: NotRequired[
        "capo_marketplace_discovery.types.api_endpoint_url_parameter_list.ApiEndpointUrlParameterList"
    ]
    """<p>The parameters that define placeholder variables in a dynamic endpoint URL. Required when <code>endpointType</code> is <code>DYNAMIC</code>.</p>"""
    estimated_cost_description: NotRequired["str"]
    """<p>A seller-provided, free-form description of the estimated cost of a request to this endpoint.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpoint) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "endpoint_type" in value:
        import capo_marketplace_discovery.types.api_endpoint_type

        out["endpointType"] = (
            capo_marketplace_discovery.types.api_endpoint_type.serialize_json(
                value["endpoint_type"]
            )
        )
    if "endpoint_url" in value:
        out["endpointUrl"] = value["endpoint_url"]
    if "description" in value:
        out["description"] = value["description"]
    if "authorization_types" in value:
        import capo_marketplace_discovery.types.api_authorization_type_list

        out["authorizationTypes"] = (
            capo_marketplace_discovery.types.api_authorization_type_list.serialize_json(
                value["authorization_types"]
            )
        )
    if "integration_protocols" in value:
        import capo_marketplace_discovery.types.api_integration_protocol_list

        out["integrationProtocols"] = (
            capo_marketplace_discovery.types.api_integration_protocol_list.serialize_json(
                value["integration_protocols"]
            )
        )
    if "schemas" in value:
        import capo_marketplace_discovery.types.api_endpoint_schema_list

        out["schemas"] = (
            capo_marketplace_discovery.types.api_endpoint_schema_list.serialize_json(
                value["schemas"]
            )
        )
    if "endpoint_url_parameters" in value:
        import capo_marketplace_discovery.types.api_endpoint_url_parameter_list

        out["endpointUrlParameters"] = (
            capo_marketplace_discovery.types.api_endpoint_url_parameter_list.serialize_json(
                value["endpoint_url_parameters"]
            )
        )
    if "estimated_cost_description" in value:
        out["estimatedCostDescription"] = value["estimated_cost_description"]
    return out


def deserialize_json(data: dict) -> ApiEndpoint:
    out: ApiEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("endpointType") is not None:
        import capo_marketplace_discovery.types.api_endpoint_type

        out["endpoint_type"] = (
            capo_marketplace_discovery.types.api_endpoint_type.deserialize_json(
                data["endpointType"]
            )
        )
    if data.get("endpointUrl") is not None:
        out["endpoint_url"] = data["endpointUrl"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("authorizationTypes") is not None:
        import capo_marketplace_discovery.types.api_authorization_type_list

        out["authorization_types"] = (
            capo_marketplace_discovery.types.api_authorization_type_list.deserialize_json(
                data["authorizationTypes"]
            )
        )
    if data.get("integrationProtocols") is not None:
        import capo_marketplace_discovery.types.api_integration_protocol_list

        out["integration_protocols"] = (
            capo_marketplace_discovery.types.api_integration_protocol_list.deserialize_json(
                data["integrationProtocols"]
            )
        )
    if data.get("schemas") is not None:
        import capo_marketplace_discovery.types.api_endpoint_schema_list

        out["schemas"] = (
            capo_marketplace_discovery.types.api_endpoint_schema_list.deserialize_json(
                data["schemas"]
            )
        )
    if data.get("endpointUrlParameters") is not None:
        import capo_marketplace_discovery.types.api_endpoint_url_parameter_list

        out["endpoint_url_parameters"] = (
            capo_marketplace_discovery.types.api_endpoint_url_parameter_list.deserialize_json(
                data["endpointUrlParameters"]
            )
        )
    if data.get("estimatedCostDescription") is not None:
        out["estimated_cost_description"] = data["estimatedCostDescription"]
    return out
