"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SetRepositoryStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_state
    import capo_ecr_public.types.repository_type


class SetRepositoryStateResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry ID that's associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The repository name that's associated with the request.</p>"""
    repository_type: NotRequired["capo_ecr_public.types.repository_type.RepositoryType"]
    """<p>The type of the repository.</p>"""
    state: NotRequired["capo_ecr_public.types.repository_state.RepositoryState"]
    """<p>The state of the repository after the update. Valid values:</p> <ul> <li> <p> <code>AVAILABLE</code>: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public.</p> </li> <li> <p> <code>HIDDEN</code>: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SetRepositoryStateResponse) -> dict:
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
    if "state" in value:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.serialize_aws_json_1_1(
            value["state"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SetRepositoryStateResponse:
    out: SetRepositoryStateResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("state") is not None:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.deserialize_aws_json_1_1(
            data["state"]
        )
    return out
