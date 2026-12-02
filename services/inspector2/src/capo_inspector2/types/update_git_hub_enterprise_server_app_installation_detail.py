"""Generated from Smithy shape ``com.amazonaws.inspector2#UpdateGitHubEnterpriseServerAppInstallationDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.git_hub_auth_code
    import capo_inspector2.types.git_hub_installation_id
    import capo_inspector2.types.pkce_state


class UpdateGitHubEnterpriseServerAppInstallationDetail(TypedDict, closed=True):
    code: "capo_inspector2.types.git_hub_auth_code.GitHubAuthCode"
    """<p>The authorization code received from GitHub Enterprise Server.</p>"""
    installation_id: (
        "capo_inspector2.types.git_hub_installation_id.GitHubInstallationId"
    )
    """<p>The installation ID of the GitHub App associated with the integration.</p>"""
    state_token: NotRequired["capo_inspector2.types.pkce_state.PkceState"]
    """<p>The PKCE state token used to validate the authorization request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateGitHubEnterpriseServerAppInstallationDetail) -> dict:
    out: dict = {}
    out["code"] = value["code"]
    out["installationId"] = value["installation_id"]
    if "state_token" in value:
        out["stateToken"] = value["state_token"]
    return out


def deserialize_json(data: dict) -> UpdateGitHubEnterpriseServerAppInstallationDetail:
    out: UpdateGitHubEnterpriseServerAppInstallationDetail = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("installationId") is not None:
        out["installation_id"] = data["installationId"]
    else:
        out["installation_id"] = ""
    if data.get("stateToken") is not None:
        out["state_token"] = data["stateToken"]
    return out


def redact_sensitive(
    value: UpdateGitHubEnterpriseServerAppInstallationDetail,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "code" in value:
        out["code"] = "*** Sensitive Data Redacted ***"
    if "state_token" in value:
        out["state_token"] = "*** Sensitive Data Redacted ***"
    return out
