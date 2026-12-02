"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SetRepositoryStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_state
    import capo_ecr_public.types.repository_type


class SetRepositoryStateRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the repository to set the state for.</p>"""
    repository_type: "capo_ecr_public.types.repository_type.RepositoryType"
    """<p>The type of the repository. Currently, you can set the state only for a <code>PREMIUM</code> repository. <code>FREE</code> isn't supported, and the request fails with <code>InvalidParameterException</code>.</p>"""
    state: "capo_ecr_public.types.repository_state.RepositoryState"
    """<p>The state to set on the repository. Valid values:</p> <ul> <li> <p> <code>AVAILABLE</code>: Entitled buyers can pull from the repository, and it's listed in the Amazon ECR Public Gallery when at least one of its Amazon Web Services Marketplace products is public.</p> </li> <li> <p> <code>HIDDEN</code>: The repository isn't listed in the Amazon ECR Public Gallery. Buyers with an active entitlement can still pull from it.</p> </li> </ul> <p>A repository can move from <code>DRAFT</code> to <code>AVAILABLE</code>, and between <code>AVAILABLE</code> and <code>HIDDEN</code>. It can't return to <code>DRAFT</code>. Other changes fail with <code>InvalidParameterException</code>. If you specify the current state, the request succeeds and nothing changes.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SetRepositoryStateRequest) -> dict:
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
    import capo_ecr_public.types.repository_state

    out["state"] = capo_ecr_public.types.repository_state.serialize_aws_json_1_1(
        value["state"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> SetRepositoryStateRequest:
    out: SetRepositoryStateRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("state") is not None:
        import capo_ecr_public.types.repository_state

        out["state"] = capo_ecr_public.types.repository_state.deserialize_aws_json_1_1(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_ecr_public.types.repository_state.RepositoryState", ""
        )
    return out
