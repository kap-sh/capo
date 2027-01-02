"""Generated from Smithy shape ``com.amazonaws.apiportal#UpdatePortalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.authorization
    import capo_apiportal.types.endpoint_configuration_request
    import capo_apiportal.types.included_product_arns
    import capo_apiportal.types.logo_uri
    import capo_apiportal.types.portal_content
    import capo_apiportal.types.portal_id
    import capo_apiportal.types.rum_app_monitor_name


class UpdatePortalRequest(TypedDict, closed=True):
    portal_id: "capo_apiportal.types.portal_id.PortalId"
    """The identifier of the portal."""
    portal_content: NotRequired["capo_apiportal.types.portal_content.PortalContent"]
    """The new display name, description, and theme. Omit it to keep the current values."""
    endpoint_configuration: NotRequired[
        "capo_apiportal.types.endpoint_configuration_request.EndpointConfigurationRequest"
    ]
    authorization: NotRequired["capo_apiportal.types.authorization.Authorization"]
    """The new authorization settings. Omit it to keep the current settings."""
    rum_app_monitor_name: NotRequired[
        "capo_apiportal.types.rum_app_monitor_name.RUMAppMonitorName"
    ]
    """The new CloudWatch RUM app monitor name. Omit it to keep the current value."""
    included_product_arns: NotRequired[
        "capo_apiportal.types.included_product_arns.IncludedProductArns"
    ]
    """The new list of product ARNs, up to 200. It replaces the current list. Omit it to keep the current list."""
    logo_uri: NotRequired["capo_apiportal.types.logo_uri.LogoUri"]
    """The new S3 location of the portal logo, in the form `s3://bucket/key`. An empty string removes the logo. Omit it to keep the current logo."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePortalRequest) -> dict:
    out: dict = {}
    if "portal_content" in value:
        import capo_apiportal.types.portal_content

        out["portalContent"] = capo_apiportal.types.portal_content._serialize_json(
            value["portal_content"]
        )
    if "endpoint_configuration" in value:
        import capo_apiportal.types.endpoint_configuration_request

        out["endpointConfiguration"] = (
            capo_apiportal.types.endpoint_configuration_request._serialize_json(
                value["endpoint_configuration"]
            )
        )
    if "authorization" in value:
        import capo_apiportal.types.authorization

        out["authorization"] = capo_apiportal.types.authorization._serialize_json(
            value["authorization"]
        )
    if "rum_app_monitor_name" in value:
        out["rumAppMonitorName"] = value["rum_app_monitor_name"]
    if "included_product_arns" in value:
        import capo_apiportal.types.included_product_arns

        out["includedProductArns"] = (
            capo_apiportal.types.included_product_arns._serialize_json(
                value["included_product_arns"]
            )
        )
    if "logo_uri" in value:
        out["logoUri"] = value["logo_uri"]
    return out
