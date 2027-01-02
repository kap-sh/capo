"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppUpdateGitLabSourceRequest``."""

from typing_extensions import TypedDict


class AppUpdateGitLabSourceRequest(TypedDict, closed=True):
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""
    owner: "str"
    """<p>The owner of the repository in the Git provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AppUpdateGitLabSourceRequest) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    out["Owner"] = value["owner"]
    return out
