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
def _serialize_json(value: AppGitLabSourceRequest) -> dict:
    out: dict = {}
    out["RepositoryUrl"] = value["repository_url"]
    out["Owner"] = value["owner"]
    out["ProductionBranch"] = value["production_branch"]
    return out
