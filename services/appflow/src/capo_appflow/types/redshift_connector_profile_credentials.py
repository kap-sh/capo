"""Generated from Smithy shape ``com.amazonaws.appflow#RedshiftConnectorProfileCredentials``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.password
    import capo_appflow.types.string


class RedshiftConnectorProfileCredentials(TypedDict, closed=True):
    username: NotRequired["capo_appflow.types.string.String"]
    """<p> The name of the user. </p>"""
    password: NotRequired["capo_appflow.types.password.Password"]
    """<p> The password that corresponds to the user name. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RedshiftConnectorProfileCredentials) -> dict:
    out: dict = {}
    if "username" in value:
        out["username"] = value["username"]
    if "password" in value:
        out["password"] = value["password"]
    return out


def _redact_sensitive(value: RedshiftConnectorProfileCredentials) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
