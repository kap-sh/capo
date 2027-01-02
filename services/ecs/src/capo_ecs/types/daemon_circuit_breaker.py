"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonCircuitBreaker``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment_rollback_monitors_status
    import capo_ecs.types.integer


class DaemonCircuitBreaker(TypedDict, closed=True):
    failure_count: "capo_ecs.types.integer.Integer"
    """<p>The number of times the circuit breaker detected a daemon deployment failure.</p>"""
    status: NotRequired[
        "capo_ecs.types.daemon_deployment_rollback_monitors_status.DaemonDeploymentRollbackMonitorsStatus"
    ]
    """<p>The circuit breaker status. Amazon ECS is not using the circuit breaker for daemon deployment failures when the status is <code>DISABLED</code>.</p>"""
    threshold: "capo_ecs.types.integer.Integer"
    """<p>The threshold which determines that the daemon deployment failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonCircuitBreaker:
    out: DaemonCircuitBreaker = {}  # type: ignore[typeddict-item]
    if data.get("failureCount") is not None:
        out["failure_count"] = data["failureCount"]
    else:
        out["failure_count"] = 0
    if data.get("status") is not None:
        import capo_ecs.types.daemon_deployment_rollback_monitors_status

        out["status"] = (
            capo_ecs.types.daemon_deployment_rollback_monitors_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("threshold") is not None:
        out["threshold"] = data["threshold"]
    else:
        out["threshold"] = 0
    return out
