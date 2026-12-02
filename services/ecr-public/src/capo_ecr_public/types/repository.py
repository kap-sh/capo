"""Generated from Smithy shape ``com.amazonaws.ecrpublic#Repository``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.arn
    import capo_ecr_public.types.associated_repository_list
    import capo_ecr_public.types.creation_timestamp
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.url


class Repository(TypedDict, closed=True):
    repository_arn: NotRequired["capo_ecr_public.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) that identifies the repository. The ARN contains the <code>arn:aws:ecr</code> namespace, followed by the region of the repository, Amazon Web Services account ID of the repository owner, repository namespace, and repository name. For example, <code>arn:aws:ecr:region:012345678910:repository/test</code>.</p>"""
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the repository.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the repository.</p>"""
    repository_uri: NotRequired["capo_ecr_public.types.url.Url"]
    """<p>The URI for the repository. You can use this URI for container image <code>push</code> and <code>pull</code> operations.</p>"""
    created_at: NotRequired[
        "capo_ecr_public.types.creation_timestamp.CreationTimestamp"
    ]
    """<p>The date and time, in JavaScript date format, when the repository was created.</p>"""
    associated_repositories: NotRequired[
        "capo_ecr_public.types.associated_repository_list.AssociatedRepositoryList"
    ]
    """<p>The repositories that are associated with this repository.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Repository) -> dict:
    out: dict = {}
    if "repository_arn" in value:
        out["repositoryArn"] = value["repository_arn"]
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_uri" in value:
        out["repositoryUri"] = value["repository_uri"]
    if "created_at" in value:
        import capo_ecr_public.types.creation_timestamp

        out["createdAt"] = (
            capo_ecr_public.types.creation_timestamp.serialize_aws_json_1_1(
                value["created_at"]
            )
        )
    if "associated_repositories" in value:
        import capo_ecr_public.types.associated_repository_list

        out["associatedRepositories"] = (
            capo_ecr_public.types.associated_repository_list.serialize_aws_json_1_1(
                value["associated_repositories"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> Repository:
    out: Repository = {}  # type: ignore[typeddict-item]
    if data.get("repositoryArn") is not None:
        out["repository_arn"] = data["repositoryArn"]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryUri") is not None:
        out["repository_uri"] = data["repositoryUri"]
    if data.get("createdAt") is not None:
        import capo_ecr_public.types.creation_timestamp

        out["created_at"] = (
            capo_ecr_public.types.creation_timestamp.deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("associatedRepositories") is not None:
        import capo_ecr_public.types.associated_repository_list

        out["associated_repositories"] = (
            capo_ecr_public.types.associated_repository_list.deserialize_aws_json_1_1(
                data["associatedRepositories"]
            )
        )
    return out
