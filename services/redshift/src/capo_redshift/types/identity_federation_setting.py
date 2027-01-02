"""Generated from Smithy shape ``com.amazonaws.redshift#IdentityFederationSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.identity_federation_value


class IdentityFederationSetting(TypedDict, closed=True):
    mode: NotRequired[
        "capo_redshift.types.identity_federation_value.IdentityFederationValue"
    ]
    """<p>The identity federation mode for the cluster, which determines how a TIP for IAM federated user's login is handled.</p> <p>Valid values are:</p> <ul> <li> <p> <code>DEFAULT</code> – Preserves existing IAM role-based access and records the IAM federated user's subject in <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html">STL_CONNECTION_LOG</a>. If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED</code> – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED_WITH_GROUPS</code> – Everything in <code>FEDERATED</code>. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it.</p> </li> </ul>"""
    inherited: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>Whether the identity federation mode is inherited from the account. If <code>false</code>, the account-level mode is overridden for this cluster.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: IdentityFederationSetting, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "mode" in value:
        import capo_redshift.types.identity_federation_value

        capo_redshift.types.identity_federation_value._serialize_query(
            value["mode"], pairs, f"{key_prefix}Mode"
        )
    if "inherited" in value:
        pairs.append(
            (f"{key_prefix}Inherited", "true" if value["inherited"] else "false")
        )


def _deserialize_query(el: Element) -> IdentityFederationSetting:
    out: IdentityFederationSetting = {}  # type: ignore[typeddict-item]
    child_mode = el.find("Mode")
    if child_mode is not None:
        import capo_redshift.types.identity_federation_value

        out["mode"] = capo_redshift.types.identity_federation_value._deserialize_query(
            child_mode
        )
    child_inherited = el.find("Inherited")
    if child_inherited is not None:
        out["inherited"] = (child_inherited.text or "").lower() == "true"
    return out
