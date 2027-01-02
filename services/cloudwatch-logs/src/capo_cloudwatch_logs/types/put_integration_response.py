"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutIntegrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.integration_name
    import capo_cloudwatch_logs.types.integration_status


class PutIntegrationResponse(TypedDict, closed=True):
    integration_name: NotRequired[
        "capo_cloudwatch_logs.types.integration_name.IntegrationName"
    ]
    """<p>The name of the integration that you just created.</p>"""
    integration_status: NotRequired[
        "capo_cloudwatch_logs.types.integration_status.IntegrationStatus"
    ]
    """<p>The status of the integration that you just created.</p> <p>After you create an integration, it takes a few minutes to complete. During this time, you'll see the status as <code>PROVISIONING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutIntegrationResponse:
    out: PutIntegrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("integrationName") is not None:
        out["integration_name"] = data["integrationName"]
    if data.get("integrationStatus") is not None:
        import capo_cloudwatch_logs.types.integration_status

        out["integration_status"] = (
            capo_cloudwatch_logs.types.integration_status._deserialize_aws_json_1_1(
                data["integrationStatus"]
            )
        )
    return out
