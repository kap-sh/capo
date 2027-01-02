"""Generated from Smithy shape ``com.amazonaws.redshift#CreateRedshiftIdcApplicationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.application_type
    import capo_redshift.types.authorized_token_issuer_list
    import capo_redshift.types.idc_display_name_string
    import capo_redshift.types.identity_namespace_string
    import capo_redshift.types.redshift_idc_application_name
    import capo_redshift.types.service_integration_list
    import capo_redshift.types.string
    import capo_redshift.types.tag_key_list
    import capo_redshift.types.tag_list


class CreateRedshiftIdcApplicationMessage(TypedDict, closed=True):
    idc_instance_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon resource name (ARN) of the IAM Identity Center instance where Amazon Redshift creates a new managed application.</p>"""
    redshift_idc_application_name: NotRequired[
        "capo_redshift.types.redshift_idc_application_name.RedshiftIdcApplicationName"
    ]
    """<p>The name of the Redshift application in IAM Identity Center.</p>"""
    identity_namespace: NotRequired[
        "capo_redshift.types.identity_namespace_string.IdentityNamespaceString"
    ]
    """<p>The namespace for the Amazon Redshift IAM Identity Center application instance. It determines which managed application verifies the connection token.</p>"""
    idc_display_name: NotRequired[
        "capo_redshift.types.idc_display_name_string.IdcDisplayNameString"
    ]
    """<p>The display name for the Amazon Redshift IAM Identity Center application instance. It appears in the console.</p>"""
    iam_role_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The IAM role ARN for the Amazon Redshift IAM Identity Center application instance. It has the required permissions to be assumed and invoke the IDC Identity Center API.</p>"""
    authorized_token_issuer_list: NotRequired[
        "capo_redshift.types.authorized_token_issuer_list.AuthorizedTokenIssuerList"
    ]
    """<p>The token issuer list for the Amazon Redshift IAM Identity Center application instance.</p>"""
    service_integrations: NotRequired[
        "capo_redshift.types.service_integration_list.ServiceIntegrationList"
    ]
    """<p>A collection of service integrations for the Redshift IAM Identity Center application.</p>"""
    application_type: NotRequired[
        "capo_redshift.types.application_type.ApplicationType"
    ]
    """<p>The type of application being created. Valid values are <code>None</code> or <code>Lakehouse</code>. Use <code>Lakehouse</code> to enable Amazon Redshift federated permissions on cluster.</p>"""
    tags: NotRequired["capo_redshift.types.tag_list.TagList"]
    """<p>A list of tags.</p>"""
    sso_tag_keys: NotRequired["capo_redshift.types.tag_key_list.TagKeyList"]
    """<p>A list of tags keys that Redshift Identity Center applications copy to IAM Identity Center. For each input key, the tag corresponding to the key-value pair is propagated.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateRedshiftIdcApplicationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "idc_instance_arn" in value:
        pairs.append((f"{key_prefix}IdcInstanceArn", str(value["idc_instance_arn"])))
    if "redshift_idc_application_name" in value:
        pairs.append(
            (
                f"{key_prefix}RedshiftIdcApplicationName",
                str(value["redshift_idc_application_name"]),
            )
        )
    if "identity_namespace" in value:
        pairs.append(
            (f"{key_prefix}IdentityNamespace", str(value["identity_namespace"]))
        )
    if "idc_display_name" in value:
        pairs.append((f"{key_prefix}IdcDisplayName", str(value["idc_display_name"])))
    if "iam_role_arn" in value:
        pairs.append((f"{key_prefix}IamRoleArn", str(value["iam_role_arn"])))
    if "authorized_token_issuer_list" in value:
        import capo_redshift.types.authorized_token_issuer_list

        capo_redshift.types.authorized_token_issuer_list._serialize_query(
            value["authorized_token_issuer_list"],
            pairs,
            f"{key_prefix}AuthorizedTokenIssuerList",
        )
    if "service_integrations" in value:
        import capo_redshift.types.service_integration_list

        capo_redshift.types.service_integration_list._serialize_query(
            value["service_integrations"], pairs, f"{key_prefix}ServiceIntegrations"
        )
    if "application_type" in value:
        import capo_redshift.types.application_type

        capo_redshift.types.application_type._serialize_query(
            value["application_type"], pairs, f"{key_prefix}ApplicationType"
        )
    if "tags" in value:
        import capo_redshift.types.tag_list

        capo_redshift.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "sso_tag_keys" in value:
        import capo_redshift.types.tag_key_list

        capo_redshift.types.tag_key_list._serialize_query(
            value["sso_tag_keys"], pairs, f"{key_prefix}SsoTagKeys"
        )
