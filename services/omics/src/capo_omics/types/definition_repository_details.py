"""Generated from Smithy shape ``com.amazonaws.omics#DefinitionRepositoryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.connection_arn
    import capo_omics.types.full_repository_id
    import capo_omics.types.source_reference


class DefinitionRepositoryDetails(TypedDict, closed=True):
    connection_arn: NotRequired["capo_omics.types.connection_arn.ConnectionArn"]
    """<p>The Amazon Resource Name (ARN) of the connection to the source code repository.</p>"""
    full_repository_id: NotRequired[
        "capo_omics.types.full_repository_id.FullRepositoryId"
    ]
    """<p>The full repository identifier, including the repository owner and name. For example, 'repository-owner/repository-name'.</p>"""
    source_reference: NotRequired["capo_omics.types.source_reference.SourceReference"]
    """<p>The source reference for the repository, such as a branch name, tag, or commit ID.</p>"""
    provider_type: NotRequired["str"]
    """<p>The provider type of the source code repository, such as Bitbucket, GitHub, GitHubEnterpriseServer, GitLab, and GitLabSelfManaged.</p>"""
    provider_endpoint: NotRequired["str"]
    """<p>The endpoint URL of the source code repository provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DefinitionRepositoryDetails:
    out: DefinitionRepositoryDetails = {}  # type: ignore[typeddict-item]
    if data.get("connectionArn") is not None:
        out["connection_arn"] = data["connectionArn"]
    if data.get("fullRepositoryId") is not None:
        out["full_repository_id"] = data["fullRepositoryId"]
    if data.get("sourceReference") is not None:
        import capo_omics.types.source_reference

        out["source_reference"] = capo_omics.types.source_reference._deserialize_json(
            data["sourceReference"]
        )
    if data.get("providerType") is not None:
        out["provider_type"] = data["providerType"]
    if data.get("providerEndpoint") is not None:
        out["provider_endpoint"] = data["providerEndpoint"]
    return out
