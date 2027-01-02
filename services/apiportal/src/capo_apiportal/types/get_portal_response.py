"""Generated from Smithy shape ``com.amazonaws.apiportal#GetPortalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.authorization
    import capo_apiportal.types.endpoint_configuration_response
    import capo_apiportal.types.included_product_arns
    import capo_apiportal.types.portal_arn
    import capo_apiportal.types.portal_content
    import capo_apiportal.types.portal_id
    import capo_apiportal.types.portal_status_exception
    import capo_apiportal.types.preview
    import capo_apiportal.types.publish_description
    import capo_apiportal.types.publish_status
    import capo_apiportal.types.rum_app_monitor_name
    import capo_apiportal.types.tags


class GetPortalResponse(TypedDict, closed=True):
    portal_id: "capo_apiportal.types.portal_id.PortalId"
    """The identifier of the portal."""
    portal_arn: "capo_apiportal.types.portal_arn.PortalArn"
    """The ARN of the portal."""
    endpoint_configuration: "capo_apiportal.types.endpoint_configuration_response.EndpointConfigurationResponse"
    """The domain configuration of the portal."""
    authorization: "capo_apiportal.types.authorization.Authorization"
    """How readers sign in to the portal, and whether fine-grained access control is on."""
    portal_content: "capo_apiportal.types.portal_content.PortalContent"
    """The portal's display name, description, and theme."""
    included_product_arns: (
        "capo_apiportal.types.included_product_arns.IncludedProductArns"
    )
    """The ARNs of the products the portal includes."""
    publish_status: NotRequired["capo_apiportal.types.publish_status.PublishStatus"]
    """The publish status of the portal. Absent if the portal has never been published."""
    status_exception: NotRequired[
        "capo_apiportal.types.portal_status_exception.PortalStatusException"
    ]
    updated_at: "datetime.datetime"
    """When the resource was last updated."""
    published_at: NotRequired["datetime.datetime"]
    """When the portal was last published."""
    publish_description: NotRequired[
        "capo_apiportal.types.publish_description.PublishDescription"
    ]
    """The description supplied with the most recent publish request."""
    rum_app_monitor_name: NotRequired[
        "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
    ]
    """The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal."""
    preview: NotRequired["capo_apiportal.types.preview.Preview"]
    """The most recent preview of the portal. Absent if no preview has been created."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPortalResponse:
    out: GetPortalResponse = {}  # type: ignore[typeddict-item]
    if data.get("portalId") is not None:
        out["portal_id"] = data["portalId"]
    else:
        out["portal_id"] = ""
    if data.get("portalArn") is not None:
        out["portal_arn"] = data["portalArn"]
    else:
        out["portal_arn"] = ""
    if data.get("endpointConfiguration") is not None:
        import capo_apiportal.types.endpoint_configuration_response

        out["endpoint_configuration"] = (
            capo_apiportal.types.endpoint_configuration_response._deserialize_json(
                data["endpointConfiguration"]
            )
        )
    else:
        raise DeserializationError("GetPortalResponse.endpoint_configuration required")
    if data.get("authorization") is not None:
        import capo_apiportal.types.authorization

        out["authorization"] = capo_apiportal.types.authorization._deserialize_json(
            data["authorization"]
        )
    else:
        raise DeserializationError("GetPortalResponse.authorization required")
    if data.get("portalContent") is not None:
        import capo_apiportal.types.portal_content

        out["portal_content"] = capo_apiportal.types.portal_content._deserialize_json(
            data["portalContent"]
        )
    else:
        raise DeserializationError("GetPortalResponse.portal_content required")
    if data.get("includedProductArns") is not None:
        import capo_apiportal.types.included_product_arns

        out["included_product_arns"] = (
            capo_apiportal.types.included_product_arns._deserialize_json(
                data["includedProductArns"]
            )
        )
    else:
        out["included_product_arns"] = []
    if data.get("publishStatus") is not None:
        import capo_apiportal.types.publish_status

        out["publish_status"] = capo_apiportal.types.publish_status._deserialize_json(
            data["publishStatus"]
        )
    if data.get("statusException") is not None:
        import capo_apiportal.types.portal_status_exception

        out["status_exception"] = (
            capo_apiportal.types.portal_status_exception._deserialize_json(
                data["statusException"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("publishedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["published_at"] = capo_apiportal.types._prelude.timestamp._deserialize_json(
            data["publishedAt"]
        )
    if data.get("publishDescription") is not None:
        out["publish_description"] = data["publishDescription"]
    if data.get("rumAppMonitorName") is not None:
        out["rum_app_monitor_name"] = data["rumAppMonitorName"]
    if data.get("preview") is not None:
        import capo_apiportal.types.preview

        out["preview"] = capo_apiportal.types.preview._deserialize_json(data["preview"])
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._deserialize_json(data["tags"])
    return out
