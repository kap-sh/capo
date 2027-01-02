"""Generated from Smithy shape ``com.amazonaws.apiportal#CreatePortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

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
def _serialize_json(value: CreatePortalRequest) -> dict:
    out: dict = {}
    import capo_apiportal.types.portal_content

    out["portalContent"] = capo_apiportal.types.portal_content._serialize_json(
        value["portal_content"]
    )
    import capo_apiportal.types.endpoint_configuration_request

    out["endpointConfiguration"] = (
        capo_apiportal.types.endpoint_configuration_request._serialize_json(
            value["endpoint_configuration"]
        )
    )
    import capo_apiportal.types.authorization

    out["authorization"] = capo_apiportal.types.authorization._serialize_json(
        value["authorization"]
    )
    if "included_product_arns" in value:
        import capo_apiportal.types.included_product_arns

        out["includedProductArns"] = (
            capo_apiportal.types.included_product_arns._serialize_json(
                value["included_product_arns"]
            )
        )
    if "logo_uri" in value:
        out["logoUri"] = value["logo_uri"]
    if "rum_app_monitor_name" in value:
        out["rumAppMonitorName"] = value["rum_app_monitor_name"]
    if "tags" in value:
        import capo_apiportal.types.tags

        out["tags"] = capo_apiportal.types.tags._serialize_json(value["tags"])
    return out
