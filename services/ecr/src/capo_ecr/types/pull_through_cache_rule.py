"""Generated from Smithy shape ``com.amazonaws.ecr#PullThroughCacheRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.creation_timestamp
    import capo_ecr.types.credential_arn
    import capo_ecr.types.custom_role_arn
    import capo_ecr.types.pull_through_cache_rule_repository_prefix
    import capo_ecr.types.registry_id
    import capo_ecr.types.updated_timestamp
    import capo_ecr.types.upstream_registry
    import capo_ecr.types.url


class PullThroughCacheRule(TypedDict, closed=True):
    ecr_repository_prefix: NotRequired[
        "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix"
    ]
    """<p>The Amazon ECR repository prefix associated with the pull through cache rule.</p>"""
    upstream_registry_url: NotRequired["capo_ecr.types.url.Url"]
    """<p>The upstream registry URL associated with the pull through cache rule.</p>"""
    created_at: NotRequired["capo_ecr.types.creation_timestamp.CreationTimestamp"]
    """<p>The date and time the pull through cache was created.</p>"""
    registry_id: NotRequired["capo_ecr.types.registry_id.RegistryId"]
    """<p>The Amazon Web Services account ID associated with the registry the pull through cache rule is associated with.</p>"""
    credential_arn: NotRequired["capo_ecr.types.credential_arn.CredentialArn"]
    """<p>The ARN of the Secrets Manager secret associated with the pull through cache rule.</p>"""
    custom_role_arn: NotRequired["capo_ecr.types.custom_role_arn.CustomRoleArn"]
    """<p>The ARN of the IAM role associated with the pull through cache rule.</p>"""
    upstream_role_arn: NotRequired["capo_ecr.types.custom_role_arn.CustomRoleArn"]
    """<p>The ARN of the IAM role that Amazon ECR assumes to authenticate to the Amazon ECR Public Premium upstream registry.</p>"""
    upstream_repository_prefix: NotRequired[
        "capo_ecr.types.pull_through_cache_rule_repository_prefix.PullThroughCacheRuleRepositoryPrefix"
    ]
    """<p>The upstream repository prefix associated with the pull through cache rule.</p>"""
    upstream_registry: NotRequired["capo_ecr.types.upstream_registry.UpstreamRegistry"]
    """<p>The name of the upstream source registry associated with the pull through cache rule.</p>"""
    updated_at: NotRequired["capo_ecr.types.updated_timestamp.UpdatedTimestamp"]
    """<p>The date and time, in JavaScript date format, when the pull through cache rule was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PullThroughCacheRule:
    out: PullThroughCacheRule = {}  # type: ignore[typeddict-item]
    if data.get("ecrRepositoryPrefix") is not None:
        out["ecr_repository_prefix"] = data["ecrRepositoryPrefix"]
    if data.get("upstreamRegistryUrl") is not None:
        out["upstream_registry_url"] = data["upstreamRegistryUrl"]
    if data.get("createdAt") is not None:
        import capo_ecr.types.creation_timestamp

        out["created_at"] = capo_ecr.types.creation_timestamp._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("registryId") is not None:
        out["registry_id"] = data["registryId"]
    if data.get("credentialArn") is not None:
        out["credential_arn"] = data["credentialArn"]
    if data.get("customRoleArn") is not None:
        out["custom_role_arn"] = data["customRoleArn"]
    if data.get("upstreamRoleArn") is not None:
        out["upstream_role_arn"] = data["upstreamRoleArn"]
    if data.get("upstreamRepositoryPrefix") is not None:
        out["upstream_repository_prefix"] = data["upstreamRepositoryPrefix"]
    if data.get("upstreamRegistry") is not None:
        import capo_ecr.types.upstream_registry

        out["upstream_registry"] = (
            capo_ecr.types.upstream_registry._deserialize_aws_json_1_1(
                data["upstreamRegistry"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_ecr.types.updated_timestamp

        out["updated_at"] = capo_ecr.types.updated_timestamp._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    return out
