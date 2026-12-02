"""Generated from Smithy shape ``com.amazonaws.quicksight#AccessControlApplication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.access_control_application_authentication_type
    import capo_quicksight.types.access_control_application_description
    import capo_quicksight.types.access_control_application_status
    import capo_quicksight.types.arn
    import capo_quicksight.types.idp_authorizing_config
    import capo_quicksight.types.quick_authentication_config
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id


class AccessControlApplication(TypedDict, closed=True):
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the access control application.</p>"""
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The ARN of the access control application.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The name of the access control application.</p>"""
    namespace: "str"
    """<p>The Quick Sight namespace that the access control application belongs to.</p>"""
    authentication_type: "capo_quicksight.types.access_control_application_authentication_type.AccessControlApplicationAuthenticationType"
    """<p>The authentication protocol that the access control application uses.</p>"""
    status: "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus"
    """<p>The status of the access control application.</p>"""
    created_time: "datetime.datetime"
    """<p>The time when the access control application was created.</p>"""
    last_updated_time: "datetime.datetime"
    """<p>The time when the access control application was last updated.</p>"""
    tenant_url: "str"
    """<p>The tenant URL of the access control application. This URL hosts the OAuth 2.0 and OpenID Connect endpoints for the application, such as <code>/authorize</code>, <code>/token</code>, <code>/.well-known/openid-configuration</code>, and <code>/jwks</code>.</p>"""
    description: NotRequired[
        "capo_quicksight.types.access_control_application_description.AccessControlApplicationDescription"
    ]
    """<p>The description of the access control application.</p>"""
    idc_application_arn: NotRequired["str"]
    """<p>The ARN of the Amazon Web Services IAM Identity Center application that Quick Sight manages for this access control application. This value is present when the <code>IdpAuthorizingType</code> is <code>IDC_AUTH_CODE</code>, or when a trusted token issuer is configured.</p>"""
    idp_authorizing_configuration: NotRequired[
        "capo_quicksight.types.idp_authorizing_config.IdpAuthorizingConfig"
    ]
    """<p>The identity provider configuration of the access control application. Client secret values are never included.</p>"""
    quick_authentication_configuration: NotRequired[
        "capo_quicksight.types.quick_authentication_config.QuickAuthenticationConfig"
    ]
    """<p>The Quick Sight authentication configuration of the access control application. Client secret values are never included.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AccessControlApplication) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    out["Arn"] = value["arn"]
    out["Name"] = value["name"]
    out["Namespace"] = value["namespace"]
    import capo_quicksight.types.access_control_application_authentication_type

    out["AuthenticationType"] = (
        capo_quicksight.types.access_control_application_authentication_type.serialize_json(
            value["authentication_type"]
        )
    )
    import capo_quicksight.types.access_control_application_status

    out["Status"] = (
        capo_quicksight.types.access_control_application_status.serialize_json(
            value["status"]
        )
    )
    import capo_quicksight.types._prelude.timestamp

    out["CreatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_time"]
    )
    import capo_quicksight.types._prelude.timestamp

    out["LastUpdatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["last_updated_time"]
    )
    out["TenantUrl"] = value["tenant_url"]
    if "description" in value:
        out["Description"] = value["description"]
    if "idc_application_arn" in value:
        out["IdcApplicationArn"] = value["idc_application_arn"]
    if "idp_authorizing_configuration" in value:
        import capo_quicksight.types.idp_authorizing_config

        out["IdpAuthorizingConfiguration"] = (
            capo_quicksight.types.idp_authorizing_config.serialize_json(
                value["idp_authorizing_configuration"]
            )
        )
    if "quick_authentication_configuration" in value:
        import capo_quicksight.types.quick_authentication_config

        out["QuickAuthenticationConfiguration"] = (
            capo_quicksight.types.quick_authentication_config.serialize_json(
                value["quick_authentication_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> AccessControlApplication:
    out: AccessControlApplication = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    else:
        out["namespace"] = ""
    if data.get("AuthenticationType") is not None:
        import capo_quicksight.types.access_control_application_authentication_type

        out["authentication_type"] = (
            capo_quicksight.types.access_control_application_authentication_type.deserialize_json(
                data["AuthenticationType"]
            )
        )
    else:
        import typing

        out["authentication_type"] = typing.cast(
            "capo_quicksight.types.access_control_application_authentication_type.AccessControlApplicationAuthenticationType",
            "",
        )
    if data.get("Status") is not None:
        import capo_quicksight.types.access_control_application_status

        out["status"] = (
            capo_quicksight.types.access_control_application_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus",
            "",
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_time"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["last_updated_time"] = (
            capo_quicksight.types._prelude.timestamp.deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    else:
        import datetime

        out["last_updated_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("TenantUrl") is not None:
        out["tenant_url"] = data["TenantUrl"]
    else:
        out["tenant_url"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("IdcApplicationArn") is not None:
        out["idc_application_arn"] = data["IdcApplicationArn"]
    if data.get("IdpAuthorizingConfiguration") is not None:
        import capo_quicksight.types.idp_authorizing_config

        out["idp_authorizing_configuration"] = (
            capo_quicksight.types.idp_authorizing_config.deserialize_json(
                data["IdpAuthorizingConfiguration"]
            )
        )
    if data.get("QuickAuthenticationConfiguration") is not None:
        import capo_quicksight.types.quick_authentication_config

        out["quick_authentication_configuration"] = (
            capo_quicksight.types.quick_authentication_config.deserialize_json(
                data["QuickAuthenticationConfiguration"]
            )
        )
    return out
