"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ExecuteScheduledReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.health_status


class ExecuteScheduledReportResponse(TypedDict, closed=True):
    health_status: NotRequired["capo_bcm_dashboards.types.health_status.HealthStatus"]
    """<p>The health status of the scheduled report after the execution request.</p>"""
    execution_triggered: NotRequired["bool"]
    """<p>Indicates whether the execution was successfully triggered.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExecuteScheduledReportResponse:
    out: ExecuteScheduledReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("healthStatus") is not None:
        import capo_bcm_dashboards.types.health_status

        out["health_status"] = (
            capo_bcm_dashboards.types.health_status._deserialize_aws_json_1_0(
                data["healthStatus"]
            )
        )
    if data.get("executionTriggered") is not None:
        out["execution_triggered"] = data["executionTriggered"]
    return out
