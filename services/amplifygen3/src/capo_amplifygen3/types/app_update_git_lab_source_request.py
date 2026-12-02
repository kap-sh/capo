"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppUpdateGitLabSourceRequest``."""

from typing_extensions import TypedDict


class AppUpdateGitLabSourceRequest(TypedDict, closed=True):
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""
    owner: "str"
    """<p>The owner of the repository in the Git provider.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppUpdateGitLabSourceRequest) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    out["Owner"] = value["owner"]
    return out


def deserialize_json(data: dict) -> AppUpdateGitLabSourceRequest:
    out: AppUpdateGitLabSourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    else:
        out["repository_url"] = ""
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    else:
        out["owner"] = ""
    return out
