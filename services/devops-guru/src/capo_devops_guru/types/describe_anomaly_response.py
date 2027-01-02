"""Generated from Smithy shape ``com.amazonaws.devopsguru#DescribeAnomalyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.proactive_anomaly
    import capo_devops_guru.types.reactive_anomaly


class DescribeAnomalyResponse(TypedDict, closed=True):
    proactive_anomaly: NotRequired[
        "capo_devops_guru.types.proactive_anomaly.ProactiveAnomaly"
    ]
    """<p> A <code>ProactiveAnomaly</code> object that represents the requested anomaly. </p>"""
    reactive_anomaly: NotRequired[
        "capo_devops_guru.types.reactive_anomaly.ReactiveAnomaly"
    ]
    """<p> A <code>ReactiveAnomaly</code> object that represents the requested anomaly. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAnomalyResponse:
    out: DescribeAnomalyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProactiveAnomaly") is not None:
        import capo_devops_guru.types.proactive_anomaly

        out["proactive_anomaly"] = (
            capo_devops_guru.types.proactive_anomaly._deserialize_json(
                data["ProactiveAnomaly"]
            )
        )
    if data.get("ReactiveAnomaly") is not None:
        import capo_devops_guru.types.reactive_anomaly

        out["reactive_anomaly"] = (
            capo_devops_guru.types.reactive_anomaly._deserialize_json(
                data["ReactiveAnomaly"]
            )
        )
    return out
