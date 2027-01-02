"""Generated from Smithy shape ``com.amazonaws.ecr#DeleteLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.evaluation_timestamp
    import capo_ecr.types.lifecycle_policy_text
    import capo_ecr.types.registry_id
    import capo_ecr.types.repository_name


class DeleteLifecyclePolicyResponse(TypedDict, closed=True):
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    repository_name: NotRequired["capo_ecr.types.repository_name.RepositoryName"]
    """<p>The repository name associated with the request.</p>"""
    lifecycle_policy_text: NotRequired[
        "capo_ecr.types.lifecycle_policy_text.LifecyclePolicyText"
    ]
    """<p>The JSON lifecycle policy text.</p>"""
    last_evaluated_at: NotRequired[
        "capo_ecr.types.evaluation_timestamp.EvaluationTimestamp"
    ]
    """<p>The time stamp of the last time that the lifecycle policy was run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteLifecyclePolicyResponse:
    out: DeleteLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("repositoryName") is not None:
        out["repository_name"] = data["repositoryName"]
    if data.get("lifecyclePolicyText") is not None:
        out["lifecycle_policy_text"] = data["lifecyclePolicyText"]
    if data.get("lastEvaluatedAt") is not None:
        import capo_ecr.types.evaluation_timestamp

        out["last_evaluated_at"] = (
            capo_ecr.types.evaluation_timestamp._deserialize_aws_json_1_1(
                data["lastEvaluatedAt"]
            )
        )
    return out
