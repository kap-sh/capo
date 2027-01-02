"""Generated from Smithy shape ``com.amazonaws.securityagent#GitLabIntegrationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.access_token
    import capo_securityagent.types.git_lab_token_type
    import capo_securityagent.types.target_url


class GitLabIntegrationInput(TypedDict, closed=True):
    access_token: "capo_securityagent.types.access_token.AccessToken"
    """<p>The GitLab access token used to authenticate. This can be a personal access token or a group access token.</p>"""
    target_url: NotRequired["capo_securityagent.types.target_url.TargetUrl"]
    """<p>The HTTPS URL of a self-managed GitLab instance. Omit this value for GitLab SaaS (gitlab.com).</p>"""
    token_type: "capo_securityagent.types.git_lab_token_type.GitLabTokenType"
    """<p>The type of GitLab access token provided in accessToken.</p>"""
    group_id: NotRequired["str"]
    """<p>The identifier of the GitLab group. Required when tokenType is group and ignored for personal tokens.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GitLabIntegrationInput) -> dict:
    out: dict = {}
    out["accessToken"] = value["access_token"]
    if "target_url" in value:
        out["targetUrl"] = value["target_url"]
    import capo_securityagent.types.git_lab_token_type

    out["tokenType"] = capo_securityagent.types.git_lab_token_type._serialize_json(
        value["token_type"]
    )
    if "group_id" in value:
        out["groupId"] = value["group_id"]
    return out


def _redact_sensitive(value: GitLabIntegrationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
