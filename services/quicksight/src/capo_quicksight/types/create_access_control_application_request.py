"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAccessControlApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_authentication_type
    import capo_quicksight.types.access_control_application_description
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.idp_authorizing_config_input
    import capo_quicksight.types.namespace
    import capo_quicksight.types.quick_authentication_config_input
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.tag_list


class CreateAccessControlApplicationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID for the access control application. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p> <p>Quick Sight reserves IDs that start with <code>quick-aca-</code> for the access control application of the Quick Sight desktop application. To create one, the ID must be <code>quick-aca-</code> followed by your Amazon Web Services account ID and the namespace, separated by a hyphen. For example, <code>quick-aca-111122223333-default</code>. In addition, <code>QuickAuthenticationType</code> must be <code>QUICK_MANAGED_PUBLIC_AUTH_CODE</code> with <code>http://localhost:18080</code> as the only redirect URI, and <code>IdpAuthorizingType</code> must be <code>IDC_AUTH_CODE</code> or <code>QUICK_MANAGED_AUTH_CODE</code>.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The name of the access control application.</p>"""
    description: NotRequired[
        "capo_quicksight.types.access_control_application_description.AccessControlApplicationDescription"
    ]
    """<p>The description of the access control application.</p>"""
    namespace: "capo_quicksight.types.namespace.Namespace"
    """<p>The Quick Sight namespace for the access control application.</p>"""
    authentication_type: "capo_quicksight.types.access_control_application_authentication_type.AccessControlApplicationAuthenticationType"
    """<p>The authentication protocol that the access control application uses.</p>"""
    idp_authorizing_configuration: (
        "capo_quicksight.types.idp_authorizing_config_input.IdpAuthorizingConfigInput"
    )
    """<p>The identity provider configuration of the access control application.</p>"""
    quick_authentication_configuration: "capo_quicksight.types.quick_authentication_config_input.QuickAuthenticationConfigInput"
    """<p>The Quick Sight authentication configuration of the access control application. You provide redirect URIs, and Quick Sight generates the client ID.</p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>The tags to assign to the access control application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAccessControlApplicationRequest) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["Namespace"] = value["namespace"]
    import capo_quicksight.types.access_control_application_authentication_type

    out["AuthenticationType"] = (
        capo_quicksight.types.access_control_application_authentication_type._serialize_json(
            value["authentication_type"]
        )
    )
    import capo_quicksight.types.idp_authorizing_config_input

    out["IdpAuthorizingConfiguration"] = (
        capo_quicksight.types.idp_authorizing_config_input._serialize_json(
            value["idp_authorizing_configuration"]
        )
    )
    import capo_quicksight.types.quick_authentication_config_input

    out["QuickAuthenticationConfiguration"] = (
        capo_quicksight.types.quick_authentication_config_input._serialize_json(
            value["quick_authentication_configuration"]
        )
    )
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list._serialize_json(value["tags"])
    return out
