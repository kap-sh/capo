"""Generated from Smithy shape ``com.amazonaws.devopsagent#GitLabDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.git_lab_token_type
    import capo_devops_agent.types.git_lab_token_value


class GitLabDetails(TypedDict, closed=True):
    target_url: "str"
    """<p>GitLab instance URL (e.g., https://gitlab.com or self-hosted instance).</p>"""
    token_type: "capo_devops_agent.types.git_lab_token_type.GitLabTokenType"
    """<p>Type of GitLab access token</p>"""
    token_value: "capo_devops_agent.types.git_lab_token_value.GitLabTokenValue"
    """<p>GitLab access token value</p>"""
    group_id: NotRequired["str"]
    """<p>Optional GitLab group ID for group-level access tokens</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GitLabDetails) -> dict:
    out: dict = {}
    out["targetUrl"] = value["target_url"]
    import capo_devops_agent.types.git_lab_token_type

    out["tokenType"] = capo_devops_agent.types.git_lab_token_type._serialize_json(
        value["token_type"]
    )
    out["tokenValue"] = value["token_value"]
    if "group_id" in value:
        out["groupId"] = value["group_id"]
    return out


def _redact_sensitive(value: GitLabDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "token_value" in value:
        out["token_value"] = "*** Sensitive Data Redacted ***"
    return out
