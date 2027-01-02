"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreatePortalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of__string_min20_max2048
    import capo_apigatewayv2.types.__string_min0_max255
    import capo_apigatewayv2.types.__string_min0_max1024
    import capo_apigatewayv2.types.__string_min10_max30_pattern_az09
    import capo_apigatewayv2.types.__string_min20_max2048
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.authorization
    import capo_apigatewayv2.types.endpoint_configuration_response
    import capo_apigatewayv2.types.portal_content
    import capo_apigatewayv2.types.publish_status
    import capo_apigatewayv2.types.status_exception
    import capo_apigatewayv2.types.tags


class CreatePortalResponse(TypedDict, closed=True):
    authorization: NotRequired["capo_apigatewayv2.types.authorization.Authorization"]
    """<p>The authorization for the portal. Supports Cognito-based user authentication or no authentication.</p>"""
    endpoint_configuration: NotRequired[
        "capo_apigatewayv2.types.endpoint_configuration_response.EndpointConfigurationResponse"
    ]
    """<p>The endpoint configuration.</p>"""
    included_portal_product_arns: NotRequired[
        "capo_apigatewayv2.types.__list_of__string_min20_max2048.__listOf__stringMin20Max2048"
    ]
    """<p>The ARNs of the portal products included in the portal.</p>"""
    last_modified: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the portal configuration was last modified.</p>"""
    last_published: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the portal was last published.</p>"""
    last_published_description: NotRequired[
        "capo_apigatewayv2.types.__string_min0_max1024.__stringMin0Max1024"
    ]
    """<p>A user-written description of the changes made in the last published version of the portal.</p>"""
    portal_arn: NotRequired[
        "capo_apigatewayv2.types.__string_min20_max2048.__stringMin20Max2048"
    ]
    """<p>The ARN of the portal.</p>"""
    portal_content: NotRequired["capo_apigatewayv2.types.portal_content.PortalContent"]
    """<p>The name, description, and theme for the portal.</p>"""
    portal_id: NotRequired[
        "capo_apigatewayv2.types.__string_min10_max30_pattern_az09.__stringMin10Max30PatternAZ09"
    ]
    """<p>The portal identifier.</p>"""
    publish_status: NotRequired["capo_apigatewayv2.types.publish_status.PublishStatus"]
    """<p>The current publishing status of the portal.</p>"""
    rum_app_monitor_name: NotRequired[
        "capo_apigatewayv2.types.__string_min0_max255.__stringMin0Max255"
    ]
    """<p>The name of the Amazon CloudWatch RUM app monitor.</p>"""
    status_exception: NotRequired[
        "capo_apigatewayv2.types.status_exception.StatusException"
    ]
    """<p>Error information for failed portal operations. Contains details about any issues encountered during portal creation or publishing.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePortalResponse:
    out: CreatePortalResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorization") is not None:
        import capo_apigatewayv2.types.authorization

        out["authorization"] = capo_apigatewayv2.types.authorization._deserialize_json(
            data["authorization"]
        )
    if data.get("endpointConfiguration") is not None:
        import capo_apigatewayv2.types.endpoint_configuration_response

        out["endpoint_configuration"] = (
            capo_apigatewayv2.types.endpoint_configuration_response._deserialize_json(
                data["endpointConfiguration"]
            )
        )
    if data.get("includedPortalProductArns") is not None:
        import capo_apigatewayv2.types.__list_of__string_min20_max2048

        out["included_portal_product_arns"] = (
            capo_apigatewayv2.types.__list_of__string_min20_max2048._deserialize_json(
                data["includedPortalProductArns"]
            )
        )
    if data.get("lastModified") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_modified"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastModified"]
            )
        )
    if data.get("lastPublished") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_published"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastPublished"]
            )
        )
    if data.get("lastPublishedDescription") is not None:
        out["last_published_description"] = data["lastPublishedDescription"]
    if data.get("portalArn") is not None:
        out["portal_arn"] = data["portalArn"]
    if data.get("portalContent") is not None:
        import capo_apigatewayv2.types.portal_content

        out["portal_content"] = (
            capo_apigatewayv2.types.portal_content._deserialize_json(
                data["portalContent"]
            )
        )
    if data.get("portalId") is not None:
        out["portal_id"] = data["portalId"]
    if data.get("publishStatus") is not None:
        import capo_apigatewayv2.types.publish_status

        out["publish_status"] = (
            capo_apigatewayv2.types.publish_status._deserialize_json(
                data["publishStatus"]
            )
        )
    if data.get("rumAppMonitorName") is not None:
        out["rum_app_monitor_name"] = data["rumAppMonitorName"]
    if data.get("statusException") is not None:
        import capo_apigatewayv2.types.status_exception

        out["status_exception"] = (
            capo_apigatewayv2.types.status_exception._deserialize_json(
                data["statusException"]
            )
        )
    if data.get("tags") is not None:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._deserialize_json(data["tags"])
    return out
