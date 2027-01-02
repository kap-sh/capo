"""Generated from Smithy shape ``com.amazonaws.redshift#AccountIdentityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.account_identity_federation
    import capo_redshift.types.account_system_roles_federation


class AccountIdentityConfiguration(TypedDict, closed=True):
    identity_federation: NotRequired[
        "capo_redshift.types.account_identity_federation.AccountIdentityFederation"
    ]
    """<p>The account-level identity federation setting, which controls how a TIP for IAM federated user's login is handled.</p>"""
    system_roles_federation: NotRequired[
        "capo_redshift.types.account_system_roles_federation.AccountSystemRolesFederation"
    ]
    """<p>The account-level system roles federation setting, which controls the Amazon Redshift system-defined roles that an identity provider (IdP) group can grant.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AccountIdentityConfiguration, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identity_federation" in value:
        import capo_redshift.types.account_identity_federation

        capo_redshift.types.account_identity_federation._serialize_query(
            value["identity_federation"], pairs, f"{key_prefix}IdentityFederation"
        )
    if "system_roles_federation" in value:
        import capo_redshift.types.account_system_roles_federation

        capo_redshift.types.account_system_roles_federation._serialize_query(
            value["system_roles_federation"],
            pairs,
            f"{key_prefix}SystemRolesFederation",
        )


def _deserialize_query(el: Element) -> AccountIdentityConfiguration:
    out: AccountIdentityConfiguration = {}  # type: ignore[typeddict-item]
    child_identity_federation = el.find("IdentityFederation")
    if child_identity_federation is not None:
        import capo_redshift.types.account_identity_federation

        out["identity_federation"] = (
            capo_redshift.types.account_identity_federation._deserialize_query(
                child_identity_federation
            )
        )
    child_system_roles_federation = el.find("SystemRolesFederation")
    if child_system_roles_federation is not None:
        import capo_redshift.types.account_system_roles_federation

        out["system_roles_federation"] = (
            capo_redshift.types.account_system_roles_federation._deserialize_query(
                child_system_roles_federation
            )
        )
    return out
