"""Generated from Smithy shape ``com.amazonaws.ecr#UpdatePullThroughCacheRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.credential_arn
    import capo_ecr.types.custom_role_arn
    import capo_ecr.types.pull_through_cache_rule_repository_prefix
    import capo_ecr.types.registry_id
    import capo_ecr.types.updated_timestamp


class UpdatePullThroughCacheRuleResponse(TypedDict, closed=True):
    ecr_repository_prefix: NotRequired[
        "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix"
    ]
    """<p>The Amazon ECR repository prefix associated with the pull through cache rule.</p>"""
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The registry ID associated with the request.</p>"""
    updated_at: NotRequired["capo_ecr.types.updated_timestamp.UpdatedTimestamp"]
    """<p>The date and time, in JavaScript date format, when the pull through cache rule was updated.</p>"""
    credential_arn: NotRequired["capo_ecr.types.credential_arn.CredentialArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret associated with the pull through cache rule.</p>"""
    custom_role_arn: NotRequired["capo_ecr.types.custom_role_arn.CustomRoleArn"]
    """<p>The ARN of the IAM role associated with the pull through cache rule.</p>"""
    upstream_role_arn: NotRequired["capo_ecr.types.custom_role_arn.CustomRoleArn"]
    """<p>The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry.</p>"""
    upstream_repository_prefix: NotRequired[
        "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix"
    ]
    """<p>The upstream repository prefix associated with the pull through cache rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdatePullThroughCacheRuleResponse:
    out: UpdatePullThroughCacheRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ecrRepositoryPrefix") is not None:
        out["ecr_repository_prefix"] = data["ecrRepositoryPrefix"]
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("updatedAt") is not None:
        import capo_ecr.types.updated_timestamp

        out["updated_at"] = capo_ecr.types.updated_timestamp._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    if data.get("credentialArn") is not None:
        out["credential_arn"] = data["credentialArn"]
    if data.get("customRoleArn") is not None:
        out["custom_role_arn"] = data["customRoleArn"]
    if data.get("upstreamRoleArn") is not None:
        out["upstream_role_arn"] = data["upstreamRoleArn"]
    if data.get("upstreamRepositoryPrefix") is not None:
        out["upstream_repository_prefix"] = data["upstreamRepositoryPrefix"]
    return out
