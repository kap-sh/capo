"""Generated from Smithy shape ``com.amazonaws.redshift#AccountIdentityFederation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.identity_federation_value


class AccountIdentityFederation(TypedDict, closed=True):
    mode: NotRequired[
        "capo_redshift.types.identity_federation_value.IdentityFederationValue"
    ]
    """<p>The identity federation mode for the account, which determines how a TIP for IAM federated user's login is handled. This is the default mode for provisioned clusters and Redshift Serverless namespaces in the Region that don't override it.</p> <p>Default: <code>DEFAULT</code> </p> <p>Valid values are:</p> <ul> <li> <p> <code>DEFAULT</code> – Preserves existing IAM role-based access and records the IAM federated user's subject in <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html">STL_CONNECTION_LOG</a>. If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED</code> – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED_WITH_GROUPS</code> – Everything in <code>FEDERATED</code>. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AccountIdentityFederation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "mode" in value:
        import capo_redshift.types.identity_federation_value

        capo_redshift.types.identity_federation_value._serialize_query(
            value["mode"], pairs, f"{key_prefix}Mode"
        )


def _deserialize_query(el: Element) -> AccountIdentityFederation:
    out: AccountIdentityFederation = {}  # type: ignore[typeddict-item]
    child_mode = el.find("Mode")
    if child_mode is not None:
        import capo_redshift.types.identity_federation_value

        out["mode"] = capo_redshift.types.identity_federation_value._deserialize_query(
            child_mode
        )
    return out
