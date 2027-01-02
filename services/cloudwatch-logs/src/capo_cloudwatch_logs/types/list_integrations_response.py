"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ListIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.integration_summaries


class ListIntegrationsResponse(TypedDict, closed=True):
    integration_summaries: NotRequired[
        "capo_cloudwatch_logs.types.integration_summaries.IntegrationSummaries"
    ]
    """<p>An array, where each object in the array contains information about one CloudWatch Logs integration in this account. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListIntegrationsResponse:
    out: ListIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("integrationSummaries") is not None:
        import capo_cloudwatch_logs.types.integration_summaries

        out["integration_summaries"] = (
            capo_cloudwatch_logs.types.integration_summaries._deserialize_aws_json_1_1(
                data["integrationSummaries"]
            )
        )
    return out
