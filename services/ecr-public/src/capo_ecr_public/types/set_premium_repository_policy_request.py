"""Generated from Smithy shape ``com.amazonaws.ecrpublic#SetPremiumRepositoryPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.force_flag
    import capo_ecr_public.types.registry_id
    import capo_ecr_public.types.repository_name
    import capo_ecr_public.types.repository_policy_text


class SetPremiumRepositoryPolicyRequest(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr_public.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID that's associated with the public registry that contains the premium repository. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn't supported for this operation.</p>"""
    repository_name: "capo_ecr_public.types.repository_name.RepositoryName"
    """<p>The name of the premium repository to receive the policy.</p>"""
    policy_text: "capo_ecr_public.types.repository_policy_text.RepositoryPolicyText"
    """<p>The JSON repository policy text to apply to the premium repository. For more information, see <a href="https://docs.aws.amazon.com/AmazonECR/latest/public/public-repository-policies.html">Amazon ECR repository policies</a> in the <i>Amazon Elastic Container Registry Public User Guide</i>.</p>"""
    force: NotRequired["capo_ecr_public.types.force_flag.ForceFlag"]
    """<p>If the policy that you want to set on a premium repository policy would prevent you from setting another policy in the future, you must force the <code>SetPremiumRepositoryPolicy</code> operation. This prevents accidental premium repository lockouts.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SetPremiumRepositoryPolicyRequest) -> dict:
    out: dict = {}
    if "registry_id" in value:
        out["registryId"] = value["registry_id"]
    out["repositoryName"] = value["repository_name"]
    out["policyText"] = value["policy_text"]
    if "force" in value:
        out["force"] = value["force"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SetPremiumRepositoryPolicyRequest:
    out: SetPremiumRepositoryPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    else:
        out["repository_name"] = ""
    if data.get("policyText") is not None:
        out["policy_text"] = data["policyText"]
    else:
        out["policy_text"] = ""
    if data.get("force") is not None:
        out["force"] = data["force"]
    return out
