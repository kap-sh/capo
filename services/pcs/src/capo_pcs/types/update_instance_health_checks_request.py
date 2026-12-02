"""Generated from Smithy shape ``com.amazonaws.pcs#UpdateInstanceHealthChecksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.deep_health_checks
    import capo_pcs.types.health_monitoring


class UpdateInstanceHealthChecksRequest(TypedDict, closed=True):
    health_monitoring: NotRequired["capo_pcs.types.health_monitoring.HealthMonitoring"]
    """<p>The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults. If you specify this object, it can't be empty. If you omit this object, health monitoring is turned off.</p>"""
    deep_health_checks: NotRequired[
        "capo_pcs.types.deep_health_checks.DeepHealthChecks"
    ]
    """<p>The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs. If you specify this object, it can't be empty. If you omit this object, deep health checks are turned off.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateInstanceHealthChecksRequest) -> dict:
    out: dict = {}
    if "health_monitoring" in value:
        import capo_pcs.types.health_monitoring

        out["healthMonitoring"] = (
            capo_pcs.types.health_monitoring.serialize_aws_json_1_0(
                value["health_monitoring"]
            )
        )
    if "deep_health_checks" in value:
        import capo_pcs.types.deep_health_checks

        out["deepHealthChecks"] = (
            capo_pcs.types.deep_health_checks.serialize_aws_json_1_0(
                value["deep_health_checks"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateInstanceHealthChecksRequest:
    out: UpdateInstanceHealthChecksRequest = {}  # type: ignore[typeddict-item]
    if data.get("healthMonitoring") is not None:
        import capo_pcs.types.health_monitoring

        out["health_monitoring"] = (
            capo_pcs.types.health_monitoring.deserialize_aws_json_1_0(
                data["healthMonitoring"]
            )
        )
    if data.get("deepHealthChecks") is not None:
        import capo_pcs.types.deep_health_checks

        out["deep_health_checks"] = (
            capo_pcs.types.deep_health_checks.deserialize_aws_json_1_0(
                data["deepHealthChecks"]
            )
        )
    return out
