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
def serialize_aws_json_1_1(value: DisassociateRepositoriesResponse) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    if "repository_name" in value:
        out["repositoryName"] = value["repository_name"]
    if "repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["repositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["repository_type"]
            )
        )
    if "associated_repository_name" in value:
        out["associatedRepositoryName"] = value["associated_repository_name"]
    if "associated_repository_type" in value:
        import capo_ecr_public.types.repository_type

        out["associatedRepositoryType"] = (
            capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
                value["associated_repository_type"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DisassociateRepositoriesResponse:
    out: DisassociateRepositoriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    if data.get("associatedRepositoryName") is not None:
        out["associated_repository_name"] = data["associatedRepositoryName"]
    if data.get("associatedRepositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["associated_repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["associatedRepositoryType"]
            )
        )
    return out
