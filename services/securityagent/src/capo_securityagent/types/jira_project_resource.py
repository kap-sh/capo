"""Generated from Smithy shape ``com.amazonaws.securityagent#JiraProjectResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.provider_resource_name


class JiraProjectResource(TypedDict, closed=True):
    name: "capo_securityagent.types.provider_resource_name.ProviderResourceName"
    project_key: "str"
    """<p>The Jira project key, for example PROJ.</p>"""
    project_id: "str"
    """<p>The Jira project identifier.</p>"""
    project_name: NotRequired["str"]
    """<p>The display name of the Jira project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JiraProjectResource) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["projectKey"] = value["project_key"]
    out["projectId"] = value["project_id"]
    if "project_name" in value:
        out["projectName"] = value["project_name"]
    return out
