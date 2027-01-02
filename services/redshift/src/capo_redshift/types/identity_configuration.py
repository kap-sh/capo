"""Generated from Smithy shape ``com.amazonaws.redshift#IdentityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.identity_federation_setting
    import capo_redshift.types.system_roles_federation_setting


class IdentityConfiguration(TypedDict, closed=True):
    identity_federation: NotRequired[
        "capo_redshift.types.identity_federation_setting.IdentityFederationSetting"
    ]
    """<p>The identity federation setting for the cluster, which controls how a TIP for IAM federated user's login is handled.</p>"""
    system_roles_federation: NotRequired[
        "capo_redshift.types.system_roles_federation_setting.SystemRolesFederationSetting"
    ]
    """<p>The system roles federation setting for the cluster, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: IdentityConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identity_federation" in value:
        import capo_redshift.types.identity_federation_setting

        capo_redshift.types.identity_federation_setting._serialize_query(
            value["identity_federation"], pairs, f"{key_prefix}IdentityFederation"
        )
    if "system_roles_federation" in value:
        import capo_redshift.types.system_roles_federation_setting

        capo_redshift.types.system_roles_federation_setting._serialize_query(
            value["system_roles_federation"],
            pairs,
            f"{key_prefix}SystemRolesFederation",
        )


def _deserialize_query(el: Element) -> IdentityConfiguration:
    out: IdentityConfiguration = {}  # type: ignore[typeddict-item]
    child_identity_federation = el.find("IdentityFederation")
    if child_identity_federation is not None:
        import capo_redshift.types.identity_federation_setting

        out["identity_federation"] = (
            capo_redshift.types.identity_federation_setting._deserialize_query(
                child_identity_federation
            )
        )
    child_system_roles_federation = el.find("SystemRolesFederation")
    if child_system_roles_federation is not None:
        import capo_redshift.types.system_roles_federation_setting

        out["system_roles_federation"] = (
            capo_redshift.types.system_roles_federation_setting._deserialize_query(
                child_system_roles_federation
            )
        )
    return out
