"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteUsageLimitResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.usage_limit


class DeleteUsageLimitResponse(TypedDict, closed=True):
    usage_limit: NotRequired["capo_redshift_serverless.types.usage_limit.UsageLimit"]
    """<p>The deleted usage limit object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteUsageLimitResponse:
    out: DeleteUsageLimitResponse = {}  # type: ignore[typeddict-item]
    if data.get("usageLimit") is not None:
        import capo_redshift_serverless.types.usage_limit

        out["usage_limit"] = (
            capo_redshift_serverless.types.usage_limit._deserialize_aws_json_1_1(
                data["usageLimit"]
            )
        )
    return out
