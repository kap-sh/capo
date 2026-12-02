"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RepositorySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.git_provider


class RepositorySummary(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    owner: "str"
    """<p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, this is the user or organization name.</p> </li> <li> <p>For GitLab, this is the user name.</p> </li> </ul>"""
    name: "str"
    """<p>The name of the repository.</p>"""
    default_branch: "str"
    """<p>The repository's default branch, such as main.</p>"""
    repository_path: "str"
    """<p>The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the repository last changed in the Git provider.</p>"""
    clone_url: NotRequired["str"]
    """<p>The HTTPS URL for cloning the repository with Git.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RepositorySummary) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.git_provider

    out["Provider"] = capo_amplifygen3.types.git_provider.serialize_json(
        value["provider"]
    )
    out["Owner"] = value["owner"]
    out["Name"] = value["name"]
    out["DefaultBranch"] = value["default_branch"]
    out["RepositoryPath"] = value["repository_path"]
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    if "clone_url" in value:
        out["CloneUrl"] = value["clone_url"]
    return out


def deserialize_json(data: dict) -> RepositorySummary:
    out: RepositorySummary = {}  # type: ignore[typeddict-item]
    if data.get("Provider") is not None:
        import capo_amplifygen3.types.git_provider

        out["provider"] = capo_amplifygen3.types.git_provider.deserialize_json(
            data["Provider"]
        )
    else:
        import typing

        out["provider"] = typing.cast(
            "capo_amplifygen3.types.git_provider.GitProvider", ""
        )
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    else:
        out["owner"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("DefaultBranch") is not None:
        out["default_branch"] = data["DefaultBranch"]
    else:
        out["default_branch"] = ""
    if data.get("RepositoryPath") is not None:
        out["repository_path"] = data["RepositoryPath"]
    else:
        out["repository_path"] = ""
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    if data.get("CloneUrl") is not None:
        out["clone_url"] = data["CloneUrl"]
    return out
