"""Generated from Smithy shape ``com.amazonaws.ecrpublic#DeletePremiumRepositoryPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_policy_text


class DeletePremiumRepositoryPolicyResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The registry ID that's associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr_public.types.repository_name.RepositoryName"]
    """<p>The premium repository name that's associated with the request.</p>"""
    policy_text: NotRequired[
        "capo_ecr_public.types.repository_policy_text.RepositoryPolicyText"
    ]
    """<p>The JSON repository policy that was deleted from the premium repository.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeletePremiumRepositoryPolicyResponse:
    out: DeletePremiumRepositoryPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("policyText") is not None:
        out["policy_text"] = data["policyText"]
    return out
