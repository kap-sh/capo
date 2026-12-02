"""Generated from Smithy shape ``com.amazonaws.apiportal#CreatePortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_apiportal.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apiportal.types.authorization
    import capo_apiportal.types.endpoint_configuration_request
    import capo_apiportal.types.included_product_arns
    import capo_apiportal.types.logo_uri
    import capo_apiportal.types.portal_content
    import capo_apiportal.types.rum_app_monitor_name
    import capo_apiportal.types.tags


class CreatePortalRequest(TypedDict, closed=True):
    portal_content: "capo_apiportal.types.portal_content.PortalContent"
    """The portal's display name, description, and theme."""
    endpoint_configuration: "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest"
    authorization: "capo_apiportal.types.authorization.Authorization"
    """How readers sign in to the portal, and whether fine-grained access control is on."""
    included_product_arns: NotRequired[
        "capo_apiportal.types.included_product_arns.IncludedProductArns"
    ]
    """The ARNs of the products the portal includes, up to 200."""
    logo_uri: NotRequired["capo_apiportal.types.logo_uri.LogoUri"]
    """The S3 location of the portal logo, in the form `s3://bucket/key`."""
    rum_app_monitor_name: NotRequired[
        "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
    ]
    """The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal."""
    tags: NotRequired["capo_apiportal.types.tags.Tags"]


# --- restJson1 ser/de ---
def serialize_json(value: CreatePortalRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.portal_content

    out["portalContent"] = capo_apiportal.types.portal_content.serialize_json(
        value["portal_content"]
    )
    import capo_apiportal.types.endpoint_configuration_request

    out["endpointConfiguration"] = (
        capo_apiportal.types.endpoint_configuration_request.serialize_json(
            value["endpoint_configuration"]
        )
    )
    import capo_apiportal.types.authorization

    out["authorization"] = capo_apiportal.types.authorization.serialize_json(
        value["authorization"]
    )
    if "included_product_arns" in value:
        import capo_apiportal.types.included_product_arns

        out["includedProductArns"] = (
            capo_apiportal.types.included_product_arns.serialize_json(
                value["included_product_arns"]
            )
        )
    if "logo_uri" in value:
        out["logoUri"] = value["logo_uri"]
    if "rum_app_monitor_name" in value:
        out["rumAppMonitorName"] = value["rum_app_monitor_name"]
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreatePortalRequest:
    out: CreatePortalRequest = {}  # type: ignore[typeddict-item]
    if data.get("portalContent") is not None:
        import capo_apiportal.types.portal_content

        out["portal_content"] = capo_apiportal.types.portal_content.deserialize_json(
            data["portalContent"]
        )
    else:
        raise DeserializationError("CreatePortalRequest.portal_content required")
    if data.get("endpointConfiguration") is not None:
        import capo_apiportal.types.endpoint_configuration_request

        out["endpoint_configuration"] = (
            capo_apiportal.types.endpoint_configuration_request.deserialize_json(
                data["endpointConfiguration"]
            )
        )
    else:
        out["endpoint_configuration"] = {"$unknown": {"name": ""}}
    if data.get("authorization") is not None:
        import capo_apiportal.types.authorization

        out["authorization"] = capo_apiportal.types.authorization.deserialize_json(
            data["authorization"]
        )
    else:
        raise DeserializationError("CreatePortalRequest.authorization required")
    if data.get("includedProductArns") is not None:
        import capo_apiportal.types.included_product_arns

        out["included_product_arns"] = (
            capo_apiportal.types.included_product_arns.deserialize_json(
                data["includedProductArns"]
            )
        )
    if data.get("logoUri") is not None:
        out["logo_uri"] = data["logoUri"]
    if data.get("rumAppMonitorName") is not None:
        out["rum_app_monitor_name"] = data["rumAppMonitorName"]
    if data.get("tags") is not None:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags.deserialize_json(data["tags"])
    return out
