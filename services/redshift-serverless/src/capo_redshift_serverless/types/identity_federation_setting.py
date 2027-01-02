"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#IdentityFederationSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.identity_federation_mode


class IdentityFederationSetting(TypedDict, closed=True):
    mode: NotRequired[
        "capo_redshift_serverless.types.identity_federation_mode.IdentityFederationMode"
    ]
    """<p>The identity federation mode for the namespace, which determines how a TIP for IAM federated user's login is handled.</p> <p>Valid values are:</p> <ul> <li> <p> <code>DEFAULT</code> – Preserves existing IAM role-based access and records the IAM federated user's subject in <a href="https://docs.aws.amazon.com/redshift/latest/dg/r_STL_CONNECTION_LOG.html">STL_CONNECTION_LOG</a>. If the IAM role has no database user, the federated user logs in as the database user with the same name, which is created if it doesn't exist. The login fails if that database user exists but is not enabled for federation. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED</code> – Logs the IAM federated user in as the database user with the same name, or creates that user if none exists. Does not associate IdP groups with database roles.</p> </li> <li> <p> <code>FEDERATED_WITH_GROUPS</code> – Everything in <code>FEDERATED</code>. In addition, associates each IdP group with the existing database role with the same name. Associates a group with a system-defined role only if the system roles federation setting allows it.</p> </li> </ul>"""
    inherited: NotRequired["bool"]
    """<p>Whether the identity federation mode is inherited from the account. If <code>false</code>, the account-level mode is overridden for this namespace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityFederationSetting) -> dict:
    out: dict = {}
    if "mode" in value:
        out["mode"] = value["mode"]
    if "inherited" in value:
        out["inherited"] = value["inherited"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> IdentityFederationSetting:
    out: IdentityFederationSetting = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        out["mode"] = data["mode"]
    if data.get("inherited") is not None:
        out["inherited"] = data["inherited"]
    return out
