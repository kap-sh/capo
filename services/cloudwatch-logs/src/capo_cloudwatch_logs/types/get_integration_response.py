"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetIntegrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.integration_details
    import capo_cloudwatch_logs.types.integration_name
    import capo_cloudwatch_logs.types.integration_status
    import capo_cloudwatch_logs.types.integration_type


class GetIntegrationResponse(TypedDict, closed=True):
    integration_name: NotRequired[
        "capo_cloudwatch_logs.types.integration_name.IntegrationName"
    ]
    """<p>The name of the integration.</p>"""
    integration_type: NotRequired[
        "capo_cloudwatch_logs.types.integration_type.IntegrationType"
    ]
    """<p>The type of integration. Integrations with OpenSearch Service have the type <code>OPENSEARCH</code>.</p>"""
    integration_status: NotRequired[
        "capo_cloudwatch_logs.types.integration_status.IntegrationStatus"
    ]
    """<p>The current status of this integration.</p>"""
    integration_details: NotRequired[
        "capo_cloudwatch_logs.types.integration_details.IntegrationDetails"
    ]
    """<p>A structure that contains information about the integration configuration. For an integration with OpenSearch Service, this includes information about OpenSearch Service resources such as the collection, the workspace, and policies.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetIntegrationResponse:
    out: GetIntegrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("integrationName") is not None:
        out["integration_name"] = data["integrationName"]
    if data.get("integrationType") is not None:
        import capo_cloudwatch_logs.types.integration_type

        out["integration_type"] = (
            capo_cloudwatch_logs.types.integration_type._deserialize_aws_json_1_1(
                data["integrationType"]
            )
        )
    if data.get("integrationStatus") is not None:
        import capo_cloudwatch_logs.types.integration_status

        out["integration_status"] = (
            capo_cloudwatch_logs.types.integration_status._deserialize_aws_json_1_1(
                data["integrationStatus"]
            )
        )
    if data.get("integrationDetails") is not None:
        import capo_cloudwatch_logs.types.integration_details

        out["integration_details"] = (
            capo_cloudwatch_logs.types.integration_details._deserialize_aws_json_1_1(
                data["integrationDetails"]
            )
        )
    return out
