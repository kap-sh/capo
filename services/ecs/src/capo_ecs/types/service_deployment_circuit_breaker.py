"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceDeploymentCircuitBreaker``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.integer
    import capo_ecs.types.service_deployment_rollback_monitors_status


class ServiceDeploymentCircuitBreaker(TypedDict, closed=True):
    status: NotRequired[
        "capo_ecs.types.service_deployment_rollback_monitors_status.ServiceDeploymentRollbackMonitorsStatus"
    ]
    """<p>The circuit breaker status. Amazon ECS is not using the circuit breaker for service deployment failures when the status is <code>DISABLED</code>.</p>"""
    failure_count: "capo_ecs.types.integer.Integer"
    """<p>The number of times the circuit breaker detected a service deploymeny failure.</p>"""
    threshold: "capo_ecs.types.integer.Integer"
    """<p>The threshhold which determines that the service deployment failed.</p> <p>The deployment circuit breaker calculates the threshold value, and then uses the value to determine when to move the deployment to a FAILED state. The deployment circuit breaker has a minimum threshold of 3 and a maximum threshold of 200. and uses the values in the following formula to determine the deployment failure.</p> <p> <code>0.5 * desired task count</code> </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceDeploymentCircuitBreaker:
    out: ServiceDeploymentCircuitBreaker = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_ecs.types.service_deployment_rollback_monitors_status

        out["status"] = (
            capo_ecs.types.service_deployment_rollback_monitors_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("failureCount") is not None:
        out["failure_count"] = data["failureCount"]
    else:
        out["failure_count"] = 0
    if data.get("threshold") is not None:
        out["threshold"] = data["threshold"]
    else:
        out["threshold"] = 0
    return out
