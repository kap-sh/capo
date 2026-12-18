"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetFolderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.git_branch_name
    import capo_amplifygen3.types.git_file_path
    import capo_amplifygen3.types.git_owner_name
    import capo_amplifygen3.types.git_provider
    import capo_amplifygen3.types.git_repository_name
    import capo_amplifygen3.types.git_repository_path


class GetFolderRequest(TypedDict, closed=True):
    provider: "capo_amplifygen3.types.git_provider.GitProvider"
    """<p>The Git provider.</p>"""
    owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName"
    """<p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>"""
    repository_name: NotRequired[
        "capo_amplifygen3.types.git_repository_name.GitRepositoryName"
    ]
    """<p>The name of the repository, which is the last segment of RepositoryPath.</p>"""
    repository_path: "capo_amplifygen3.types.git_repository_path.GitRepositoryPath"
    """<p>The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.</p>"""
    folder_path: "capo_amplifygen3.types.git_file_path.GitFilePath"
    """<p>The path of the folder, relative to the root of the repository, for example src/app. To list the root of the repository, use /.</p>"""
    branch: "capo_amplifygen3.types.git_branch_name.GitBranchName"
    """<p>The name of the branch to read from.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetFolderRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetFolderRequest:
    out: GetFolderRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("RepositoryName") is not None:
        out["repository_name"] = data["RepositoryName"]
    if data.get("RepositoryPath") is not None:
        out["repository_path"] = data["RepositoryPath"]
    else:
        out["repository_path"] = ""
    if data.get("FolderPath") is not None:
        out["folder_path"] = data["FolderPath"]
    else:
        out["folder_path"] = ""
    if data.get("Branch") is not None:
        out["branch"] = data["Branch"]
    else:
        out["branch"] = ""
    return out
