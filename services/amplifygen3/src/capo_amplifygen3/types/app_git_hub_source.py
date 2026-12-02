"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppGitHubSource``."""

from typing_extensions import TypedDict


class AppGitHubSource(TypedDict, closed=True):
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppGitHubSource) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    return out


def deserialize_json(data: dict) -> AppGitHubSource:
    out: AppGitHubSource = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    else:
        out["repository_url"] = ""
    return out
