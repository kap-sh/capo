"""Generated from Smithy shape ``com.amazonaws.continuum#CodeSourceRepository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.build_repository_name
    import capo_continuum.types.code_source_repository_name
    import capo_continuum.types.code_source_repository_provider
    import capo_continuum.types.delivery_git_commit_sha
    import capo_continuum.types.integration_id
    import capo_continuum.types.repository_branch


class CodeSourceRepository(TypedDict, closed=True):
    integration_id: "capo_continuum.types.integration_id.IntegrationId"
    """The integration that supplied this repository when its source was pinned."""
    provider: "capo_continuum.types.code_source_repository_provider.CodeSourceRepositoryProvider"
    """The provider that supplied this repository."""
    repository: (
        "capo_continuum.types.code_source_repository_name.CodeSourceRepositoryName"
    )
    """GitHub owner/repo, GitLab full project path, or S3 logical archive name."""
    workspace_name: "capo_continuum.types.build_repository_name.BuildRepositoryName"
    """The Build workspace directory used in workspace-qualified code paths."""
    commit_sha: NotRequired[
        "capo_continuum.types.delivery_git_commit_sha.DeliveryGitCommitSha"
    ]
    """Optional pinned GitHub or GitLab commit captured from the verified manifest when the finding is pinned or released, then inherited by its issue. Absent for S3 and for older or backfilled records whose manifest has expired or did not record a commit. Read operations never fetch the manifest. The repository can be known even when this member is absent."""
    branch: NotRequired["capo_continuum.types.repository_branch.RepositoryBranch"]
    """Optional pinned GitHub or GitLab branch captured with the finding's source. Absent for S3 and for older or backfilled records whose manifest has expired or did not record a branch. Read operations never fetch the manifest."""


# --- restJson1 ser/de ---
def serialize_json(value: CodeSourceRepository) -> dict:
    out: dict = {}
    out["integrationId"] = value["integration_id"]
    import capo_continuum.types.code_source_repository_provider

    out["provider"] = (
        capo_continuum.types.code_source_repository_provider.serialize_json(
            value["provider"]
        )
    )
    out["repository"] = value["repository"]
    out["workspaceName"] = value["workspace_name"]
    if "commit_sha" in value:
        out["commitSha"] = value["commit_sha"]
    if "branch" in value:
        out["branch"] = value["branch"]
    return out


def deserialize_json(data: dict) -> CodeSourceRepository:
    out: CodeSourceRepository = {}  # type: ignore[typeddict-item]
    if data.get("integrationId") is not None:
        out["integration_id"] = data["integrationId"]
    else:
        out["integration_id"] = ""
    if data.get("provider") is not None:
        import capo_continuum.types.code_source_repository_provider

        out["provider"] = (
            capo_continuum.types.code_source_repository_provider.deserialize_json(
                data["provider"]
            )
        )
    else:
        import typing

        out["provider"] = typing.cast(
            "capo_continuum.types.code_source_repository_provider.CodeSourceRepositoryProvider",
            "",
        )
    if data.get("repository") is not None:
        out["repository"] = data["repository"]
    else:
        out["repository"] = ""
    if data.get("workspaceName") is not None:
        out["workspace_name"] = data["workspaceName"]
    else:
        out["workspace_name"] = ""
    if data.get("commitSha") is not None:
        out["commit_sha"] = data["commitSha"]
    if data.get("branch") is not None:
        out["branch"] = data["branch"]
    return out
