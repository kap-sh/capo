"""Generated from Smithy shape ``com.amazonaws.pcs#InstanceHealthChecks``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.deep_health_checks
    import capo_pcs.types.health_monitoring


class InstanceHealthChecks(TypedDict, closed=True):
    health_monitoring: NotRequired["capo_pcs.types.health_monitoring.HealthMonitoring"]
    """<p>The health monitoring settings. Health monitoring continuously checks running instances for hardware and software faults.</p>"""
    deep_health_checks: NotRequired[
        "capo_pcs.types.deep_health_checks.DeepHealthChecks"
    ]
    """<p>The deep health check settings. Deep health checks test the graphics processing units (GPUs) of an instance each time it starts, including after a reboot, before it accepts jobs.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InstanceHealthChecks:
    out: InstanceHealthChecks = {}  # type: ignore[typeddict-item]
    if data.get("healthMonitoring") is not None:
        import capo_pcs.types.health_monitoring

        out["health_monitoring"] = (
            capo_pcs.types.health_monitoring._deserialize_aws_json_1_0(
                data["healthMonitoring"]
            )
        )
    if data.get("deepHealthChecks") is not None:
        import capo_pcs.types.deep_health_checks

        out["deep_health_checks"] = (
            capo_pcs.types.deep_health_checks._deserialize_aws_json_1_0(
                data["deepHealthChecks"]
            )
        )
    return out
