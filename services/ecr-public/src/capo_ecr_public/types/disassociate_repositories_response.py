"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DisassociateRepositoriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class DisassociateRepositoriesResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry ID that's associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The name of the source repository.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the source repository.</p>"""
    associated_repository_name: NotRequired[
        "capo_ecr_public.types.repository_name.RepositoryName"
    ]
    """<p>The name of the repository that was disassociated from the source repository.</p>"""
    associated_repository_type: NotRequired[
        "capo_ecr_public.types.repository_type.RepositoryType"
    ]
    """<p>The type of the repository that was disassociated from the source repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateRepositoriesResponse:
    out: DisassociateRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type._deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("associatedRepositoryName") is not None:
        out["associated_repository_name"] = data["associatedRepositoryName"]
    if data.get("associatedRepositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["associated_repository_type"] = (
            capo_ecr_public.types.repository_type._deserialize_aws_json_1_1(
                data["associatedRepositoryType"]
            )
        )
    return out
