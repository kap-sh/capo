"""Generated from Smithy shape ``com.amazonaws.pcs#DeepHealthChecks``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pcs.types.deep_health_check_on_start


class DeepHealthChecks(TypedDict, closed=True):
    on_start: NotRequired[
        "capo_pcs.types.deep_health_check_on_start.DeepHealthCheckOnStart"
    ]
    """<p>The deep health check to run each time an instance starts, including after a reboot, before the compute node accepts jobs. If the check fails after a reboot, PCS takes the same <code>repairAction</code> as at launch. For example, with <code>REPLACE</code>, PCS replaces the instance instead of returning it to service. If the compute node group has scripts in the <code>nodeBootstrapped</code> stage of <code>nodeLifecycleActions</code>, the deep health check runs after those scripts. If a script fails and its <code>onError</code> setting terminates the compute node, the deep health check doesn't run. This value is required when you specify <code>deepHealthChecks</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeepHealthChecks) -> dict:
    out: dict = {}
    if "on_start" in value:
        import capo_pcs.types.deep_health_check_on_start

        out["onStart"] = (
            capo_pcs.types.deep_health_check_on_start._serialize_aws_json_1_0(
                value["on_start"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> DeepHealthChecks:
    out: DeepHealthChecks = {}  # type: ignore[typeddict-item]
    if data.get("onStart") is not None:
        import capo_pcs.types.deep_health_check_on_start

        out["on_start"] = (
            capo_pcs.types.deep_health_check_on_start._deserialize_aws_json_1_0(
                data["onStart"]
            )
        )
    return out
