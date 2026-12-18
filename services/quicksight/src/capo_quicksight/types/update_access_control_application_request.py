"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAccessControlApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_description
    import capo_quicksight.types.access_control_application_status
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.idp_authorizing_config_update_input
    import capo_quicksight.types.quick_authentication_config_input
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateAccessControlApplicationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the access control application.</p>"""
    name: NotRequired["capo_quicksight.types.resource_name.ResourceName"]
    """<p>The new name of the access control application.</p>"""
    description: NotRequired[
        "capo_quicksight.types.access_control_application_description.AccessControlApplicationDescription"
    ]
    """<p>The new description of the access control application.</p>"""
    idp_authorizing_configuration: NotRequired[
        "capo_quicksight.types.idp_authorizing_config_update_input.IdpAuthorizingConfigUpdateInput"
    ]
    """<p>The identity provider settings to update, such as the client ID and issuer URL. You can't change the <code>IdpAuthorizingType</code> or the trusted token issuer. To manage client secrets, use the client secret operations.</p>"""
    quick_authentication_configuration: NotRequired[
        "capo_quicksight.types.quick_authentication_config_input.QuickAuthenticationConfigInput"
    ]
    """<p>The Quick Sight authentication settings to update, such as redirect URIs. You can't change the <code>QuickAuthenticationType</code>.</p>"""
    status: NotRequired[
        "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus"
    ]
    """<p>The new status of the access control application.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAccessControlApplicationRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "idp_authorizing_configuration" in value:
        import capo_quicksight.types.idp_authorizing_config_update_input

        out["IdpAuthorizingConfiguration"] = (
            capo_quicksight.types.idp_authorizing_config_update_input.serialize_json(
                value["idp_authorizing_configuration"]
            )
        )
    if "quick_authentication_configuration" in value:
        import capo_quicksight.types.quick_authentication_config_input

        out["QuickAuthenticationConfiguration"] = (
            capo_quicksight.types.quick_authentication_config_input.serialize_json(
                value["quick_authentication_configuration"]
            )
        )
    if "status" in value:
        import capo_quicksight.types.access_control_application_status

        out["Status"] = (
            capo_quicksight.types.access_control_application_status.serialize_json(
                value["status"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAccessControlApplicationRequest:
    out: UpdateAccessControlApplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("IdpAuthorizingConfiguration") is not None:
        import capo_quicksight.types.idp_authorizing_config_update_input

        out["idp_authorizing_configuration"] = (
            capo_quicksight.types.idp_authorizing_config_update_input.deserialize_json(
                data["IdpAuthorizingConfiguration"]
            )
        )
    if data.get("QuickAuthenticationConfiguration") is not None:
        import capo_quicksight.types.quick_authentication_config_input

        out["quick_authentication_configuration"] = (
            capo_quicksight.types.quick_authentication_config_input.deserialize_json(
                data["QuickAuthenticationConfiguration"]
            )
        )
    if data.get("Status") is not None:
        import capo_quicksight.types.access_control_application_status

        out["status"] = (
            capo_quicksight.types.access_control_application_status.deserialize_json(
                data["Status"]
            )
        )
    return out
