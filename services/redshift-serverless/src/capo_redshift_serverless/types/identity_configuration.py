"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#IdentityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.identity_federation_setting
    import capo_redshift_serverless.types.system_roles_federation_setting


class IdentityConfiguration(TypedDict, closed=True):
    identity_federation: NotRequired[
        "capo_redshift_serverless.types.identity_federation_setting.IdentityFederationSetting"
    ]
    """<p>The identity federation setting for the namespace, which controls how a TIP for IAM federated user's login is handled.</p>"""
    system_roles_federation: NotRequired[
        "capo_redshift_serverless.types.system_roles_federation_setting.SystemRolesFederationSetting"
    ]
    """<p>The system roles federation setting for the namespace, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityConfiguration) -> dict:
    out: dict = {}
    if "identity_federation" in value:
        import capo_redshift_serverless.types.identity_federation_setting

        out["identityFederation"] = (
            capo_redshift_serverless.types.identity_federation_setting._serialize_aws_json_1_1(
                value["identity_federation"]
            )
        )
    if "system_roles_federation" in value:
        import capo_redshift_serverless.types.system_roles_federation_setting

        out["systemRolesFederation"] = (
            capo_redshift_serverless.types.system_roles_federation_setting._serialize_aws_json_1_1(
                value["system_roles_federation"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> IdentityConfiguration:
    out: IdentityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("identityFederation") is not None:
        import capo_redshift_serverless.types.identity_federation_setting

        out["identity_federation"] = (
            capo_redshift_serverless.types.identity_federation_setting._deserialize_aws_json_1_1(
                data["identityFederation"]
            )
        )
    if data.get("systemRolesFederation") is not None:
        import capo_redshift_serverless.types.system_roles_federation_setting

        out["system_roles_federation"] = (
            capo_redshift_serverless.types.system_roles_federation_setting._deserialize_aws_json_1_1(
                data["systemRolesFederation"]
            )
        )
    return out
