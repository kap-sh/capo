"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.expected_revision_id
    import capo_cloudwatch_logs.types.resource_policy


class PutResourcePolicyResponse(TypedDict, closed=True):
    resource_policy: NotRequired[
        "capo_cloudwatch_logs.types.resource_policy.ResourcePolicy"
    ]
    """<p>The new policy.</p>"""
    revision_id: NotRequired[
        "capo_cloudwatch_logs.types.expected_revision_id.ExpectedRevisionId"
    ]
    """<p>The revision ID of the created or updated resource policy. Only returned for resource-scoped policies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutResourcePolicyResponse:
    out: PutResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourcePolicy") is not None:
        import capo_cloudwatch_logs.types.resource_policy

        out["resource_policy"] = (
            capo_cloudwatch_logs.types.resource_policy._deserialize_aws_json_1_1(
                data["resourcePolicy"]
            )
        )
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    return out
