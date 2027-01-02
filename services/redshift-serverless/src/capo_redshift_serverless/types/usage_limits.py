"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UsageLimits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.usage_limit

UsageLimits: TypeAlias = list["capo_redshift_serverless.types.usage_limit.UsageLimit"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UsageLimits:
    import capo_redshift_serverless.types.usage_limit

    out: UsageLimits = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.usage_limit._deserialize_aws_json_1_1(item)
        )
    return out
