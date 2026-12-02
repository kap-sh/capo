"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppGitLabSourceRequest``."""

from typing_extensions import TypedDict


class AppGitLabSourceRequest(TypedDict, closed=True):
    repository_url: "str"
    """<p>The URL of the source repository.</p>"""
    owner: "str"
    """<p>The owner of the repository in the Git provider.</p>"""
    production_branch: "str"
    """<p>The name of the production branch. CreateApp uses this only to set the branch patterns of the Production and Preview environments that it creates. The app doesn't store it. To change the branches that an environment tracks, use UpdateEnvironment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppGitLabSourceRequest) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    out["Owner"] = value["owner"]
    out["ProductionBranch"] = value["production_branch"]
    return out


def deserialize_json(data: dict) -> AppGitLabSourceRequest:
    out: AppGitLabSourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("RepositoryUrl") is not None:
        out["repository_url"] = data["RepositoryUrl"]
    else:
        out["repository_url"] = ""
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    else:
        out["owner"] = ""
    if data.get("ProductionBranch") is not None:
        out["production_branch"] = data["ProductionBranch"]
    else:
        out["production_branch"] = ""
    return out
