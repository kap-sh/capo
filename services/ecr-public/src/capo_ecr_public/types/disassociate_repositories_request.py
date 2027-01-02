"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DisassociateRepositoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_type


class DisassociateRepositoriesRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the repositories to disassociate. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the source repository.</p>"""
    repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""
    associated_repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository to disassociate from the source repository.</p>"""
    associated_repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the repository to disassociate from the source repository. Valid values:</p> <ul> <li> <p> <code>FREE</code>: A free repository.</p> </li> <li> <p> <code>PREMIUM</code>: A premium repository that holds paid content.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateRepositoriesRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    import capo_ecr_public.types.repository_type

    out["repositoryType"] = (
        capo_ecr_public.types.repository_type._serialize_aws_json_1_1(
            value["repository_type"]
        )
    )
    out["associatedRepositoryName"] = value["associated_repository_name"]
    import capo_ecr_public.types.repository_type

    out["associatedRepositoryType"] = (
        capo_ecr_public.types.repository_type._serialize_aws_json_1_1(
            value["associated_repository_type"]
        )
    )
    return out
