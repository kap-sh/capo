"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppUpdateGitHubSourceRequest``."""

from typing_extensions import TypedDict


class AppUpdateGitHubSourceRequest(TypedDict, closed=True):
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppUpdateGitHubSourceRequest) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    return out


def deserialize_json(data: dict) -> AppUpdateGitHubSourceRequest:
    out: AppUpdateGitHubSourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    else:
        out["repository_url"] = ""
    return out
