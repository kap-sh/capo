"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OpenSearchDataAccessPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.open_search_policy_name
    import capo_cloudwatch_logs.types.open_search_resource_status


class OpenSearchDataAccessPolicy(TypedDict, closed=True):
    policy_name: NotRequired[
        "capo_cloudwatch_logs.types.open_search_policy_name.OpenSearchPolicyName"
    ]
    """<p>The name of the data access policy.</p>"""
    status: NotRequired[
        "capo_cloudwatch_logs.types.open_search_resource_status.OpenSearchResourceStatus"
    ]
    """<p>This structure contains information about the status of this OpenSearch Service resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpenSearchDataAccessPolicy:
    out: OpenSearchDataAccessPolicy = {}  # type: ignore[typeddict-item]
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.open_search_resource_status

        out["status"] = (
            capo_cloudwatch_logs.types.open_search_resource_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out
