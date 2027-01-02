"""Generated from Smithy shape ``com.amazonaws.apprunner#ConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.app_runner_resource_arn
    import capo_apprunner.types.connection_name
    import capo_apprunner.types.connection_status
    import capo_apprunner.types.provider_type
    import capo_apprunner.types.timestamp


class ConnectionSummary(TypedDict, closed=True):
    connection_name: NotRequired["capo_apprunner.types.connection_name.ConnectionName"]
    """<p>The customer-provided connection name.</p>"""
    connection_arn: NotRequired[
        "capo_apprunner.types.app_runner_resource_arn.AppRunnerResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of this connection.</p>"""
    provider_type: NotRequired["capo_apprunner.types.provider_type.ProviderType"]
    """<p>The source repository provider.</p>"""
    status: NotRequired["capo_apprunner.types.connection_status.ConnectionStatus"]
    """<p>The current state of the App Runner connection. When the state is <code>AVAILABLE</code>, you can use the connection to create an App Runner service.</p>"""
    created_at: NotRequired["capo_apprunner.types.timestamp.Timestamp"]
    """<p>The App Runner connection creation time, expressed as a Unix time stamp.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ConnectionSummary:
    out: ConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionName") is not None:
        out["connection_name"] = data["ConnectionName"]
    if data.get("ConnectionArn") is not None:
        out["connection_arn"] = data["ConnectionArn"]
    if data.get("ProviderType") is not None:
        import capo_apprunner.types.provider_type

        out["provider_type"] = (
            capo_apprunner.types.provider_type._deserialize_aws_json_1_0(
                data["ProviderType"]
            )
        )
    if data.get("Status") is not None:
        import capo_apprunner.types.connection_status

        out["status"] = (
            capo_apprunner.types.connection_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_apprunner.types.timestamp

        out["created_at"] = capo_apprunner.types.timestamp._deserialize_aws_json_1_0(
            data["CreatedAt"]
        )
    return out
