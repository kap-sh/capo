"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentGitSourceRequest``."""

from typing_extensions import TypedDict


class DeploymentGitSourceRequest(TypedDict, closed=True):
    git_ref: "str"
    """<p>The Git reference to deploy, such as a branch or tag.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentGitSourceRequest) -> dict:
    out: dict = {}
    out["GitRef"] = value["git_ref"]
    return out
