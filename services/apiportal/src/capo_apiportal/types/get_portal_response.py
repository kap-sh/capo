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
def serialize_json(value: GetPortalResponse) -> dict:
    out: dict = {}
    out["portalId"] = value["portal_id"]
    out["portalArn"] = value["portal_arn"]
    import capo_apiportal.types.endpoint_configuration_response

    out["endpointConfiguration"] = (
        capo_apiportal.types.endpoint_configuration_response.serialize_json(
            value["endpoint_configuration"]
        )
    )
    import capo_apiportal.types.authorization

    out["authorization"] = capo_apiportal.types.authorization.serialize_json(
        value["authorization"]
    )
    import capo_apiportal.types.portal_content

    out["portalContent"] = capo_apiportal.types.portal_content.serialize_json(
        value["portal_content"]
    )
    import capo_apiportal.types.included_product_arns

    out["includedProductArns"] = (
        capo_apiportal.types.included_product_arns.serialize_json(
            value["included_product_arns"]
        )
    )
    if "publish_status" in value:
        import capo_apiportal.types.publish_status

        out["publishStatus"] = capo_apiportal.types.publish_status.serialize_json(
            value["publish_status"]
        )
    if "status_exception" in value:
        import capo_apiportal.types.portal_status_exception

        out["statusException"] = (
            capo_apiportal.types.portal_status_exception.serialize_json(
                value["status_exception"]
            )
        )
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    if "published_at" in value:
        import capo_apiportal.types._prelude.timestamp

        out["publishedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
            value["published_at"]
        )
    if "publish_description" in value:
        out["publishDescription"] = value["publish_description"]
    if "rum_app_monitor_name" in value:
        out["rumAppMonitorName"] = value["rum_app_monitor_name"]
    if "preview" in value:
        import capo_apiportal.types.preview

        out["preview"] = capo_apiportal.types.preview.serialize_json(value["preview"])
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> GetPortalResponse:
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
            capo_apiportal.types.endpoint_configuration_response.deserialize_json(
                data["endpointConfiguration"]
            )
        )
    else:
        raise DeserializationError("GetPortalResponse.endpoint_configuration required")
    if data.get("authorization") is not None:
        import capo_apiportal.types.authorization

        out["authorization"] = capo_apiportal.types.authorization.deserialize_json(
            data["authorization"]
        )
    else:
        raise DeserializationError("GetPortalResponse.authorization required")
    if data.get("portalContent") is not None:
        import capo_apiportal.types.portal_content

        out["portal_content"] = capo_apiportal.types.portal_content.deserialize_json(
            data["portalContent"]
        )
    else:
        raise DeserializationError("GetPortalResponse.portal_content required")
    if data.get("includedProductArns") is not None:
        import capo_apiportal.types.included_product_arns

        out["included_product_arns"] = (
            capo_apiportal.types.included_product_arns.deserialize_json(
                data["includedProductArns"]
            )
        )
    else:
        out["included_product_arns"] = []
    if data.get("publishStatus") is not None:
        import capo_apiportal.types.publish_status

        out["publish_status"] = capo_apiportal.types.publish_status.deserialize_json(
            data["publishStatus"]
        )
    if data.get("statusException") is not None:
        import capo_apiportal.types.portal_status_exception

        out["status_exception"] = (
            capo_apiportal.types.portal_status_exception.deserialize_json(
                data["statusException"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("publishedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["published_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["publishedAt"]
        )
    if data.get("publishDescription") is not None:
        out["publish_description"] = data["publishDescription"]
    if data.get("rumAppMonitorName") is not None:
        out["rum_app_monitor_name"] = data["rumAppMonitorName"]
    if data.get("preview") is not None:
        import capo_apiportal.types.preview

        out["preview"] = capo_apiportal.types.preview.deserialize_json(data["preview"])
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
