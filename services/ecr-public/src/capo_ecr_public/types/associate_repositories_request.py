"""Generated from Smithy shape ``com.amazonaws.ecrpublic#AssociateRepositoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class AssociateRepositoriesRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the repositories to associate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the source repository.</p>"""
    repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""
    associated_repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository to associate with the source repository.</p>"""
    associated_repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the repository to associate with the source repository. This must be different from the type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateRepositoriesRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.repository_type

    out["repositoryType"] = (
        capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
            value["repository_type"]
        )
    )
    out["associatedRepositoryName"] = value["associated_repository_name"]
    import capo_ecr_public.types.repository_type

    out["associatedRepositoryType"] = (
        capo_ecr_public.types.repository_type.serialize_aws_json_1_1(
            value["associated_repository_type"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateRepositoriesRequest:
    out: AssociateRepositoriesRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("repositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["repositoryType"]
            )
        )
    else:
        import typing

        out["repository_type"] = typing.cast(
            "capo_ecr_public.types.repository_type.RepositoryType", ""
        )
    if data.get("associatedRepositoryName") is not None:
        out["associated_repository_name"] = data["associatedRepositoryName"]
    else:
        out["associated_repository_name"] = ""
    if data.get("associatedRepositoryType") is not None:
        import capo_ecr_public.types.repository_type

        out["associated_repository_type"] = (
            capo_ecr_public.types.repository_type.deserialize_aws_json_1_1(
                data["associatedRepositoryType"]
            )
        )
    else:
        import typing

        out["associated_repository_type"] = typing.cast(
            "capo_ecr_public.types.repository_type.RepositoryType", ""
        )
    return out
