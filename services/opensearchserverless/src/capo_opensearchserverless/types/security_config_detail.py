"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#SecurityConfigDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.config_description
    import capo_opensearchserverless.types.iam_federation_config_options
    import capo_opensearchserverless.types.iam_identity_center_config_options
    import capo_opensearchserverless.types.policy_version
    import capo_opensearchserverless.types.saml_config_options
    import capo_opensearchserverless.types.security_config_id
    import capo_opensearchserverless.types.security_config_type


class SecurityConfigDetail(TypedDict, closed=True):
    id: NotRequired[
        "capo_opensearchserverless.types.security_config_id.SecurityConfigId"
    ]
    """<p>The unique identifier of the security configuration.</p>"""
    type: NotRequired[
        "capo_opensearchserverless.types.security_config_type.SecurityConfigType"
    ]
    """<p>The type of security configuration.</p>"""
    config_version: NotRequired[
        "capo_opensearchserverless.types.policy_version.PolicyVersion"
    ]
    """<p>The version of the security configuration.</p>"""
    description: NotRequired[
        "capo_opensearchserverless.types.config_description.ConfigDescription"
    ]
    """<p>The description of the security configuration.</p>"""
    saml_options: NotRequired[
        "capo_opensearchserverless.types.saml_config_options.SamlConfigOptions"
    ]
    """<p>SAML options for the security configuration in the form of a key-value map.</p>"""
    iam_identity_center_options: NotRequired[
        "capo_opensearchserverless.types.iam_identity_center_config_options.IamIdentityCenterConfigOptions"
    ]
    """<p>Describes IAM Identity Center options in the form of a key-value map.</p>"""
    iam_federation_options: NotRequired[
        "capo_opensearchserverless.types.iam_federation_config_options.IamFederationConfigOptions"
    ]
    """<p>Describes IAM federation options in the form of a key-value map. Contains configuration details about how OpenSearch Serverless integrates with external identity providers through federation.</p>"""
    created_date: NotRequired["int"]
    """<p>The date the configuration was created.</p>"""
    last_modified_date: NotRequired["int"]
    """<p>The timestamp of when the configuration was last modified.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SecurityConfigDetail:
    out: SecurityConfigDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("configVersion") is not None:
        out["config_version"] = data["configVersion"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("samlOptions") is not None:
        import capo_opensearchserverless.types.saml_config_options

        out["saml_options"] = (
            capo_opensearchserverless.types.saml_config_options._deserialize_aws_json_1_0(
                data["samlOptions"]
            )
        )
    if data.get("iamIdentityCenterOptions") is not None:
        import capo_opensearchserverless.types.iam_identity_center_config_options

        out["iam_identity_center_options"] = (
            capo_opensearchserverless.types.iam_identity_center_config_options._deserialize_aws_json_1_0(
                data["iamIdentityCenterOptions"]
            )
        )
    if data.get("iamFederationOptions") is not None:
        import capo_opensearchserverless.types.iam_federation_config_options

        out["iam_federation_options"] = (
            capo_opensearchserverless.types.iam_federation_config_options._deserialize_aws_json_1_0(
                data["iamFederationOptions"]
            )
        )
    if data.get("createdDate") is not None:
        out["created_date"] = data["createdDate"]
    if data.get("lastModifiedDate") is not None:
        out["last_modified_date"] = data["lastModifiedDate"]
    return out
