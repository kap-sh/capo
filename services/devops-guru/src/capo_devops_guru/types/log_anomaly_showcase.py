"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogAnomalyShowcase``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.log_anomaly_classes


class LogAnomalyShowcase(TypedDict, closed=True):
    log_anomaly_classes: NotRequired[
        "capo_devops_guru.types.log_anomaly_classes.LogAnomalyClasses"
    ]
    """<p> A list of anomalous log events that may be related. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogAnomalyShowcase:
    out: LogAnomalyShowcase = {}  # type: ignore[typeddict-item]
    if data.get("LogAnomalyClasses") is not None:
        import capo_devops_guru.types.log_anomaly_classes

        out["log_anomaly_classes"] = (
            capo_devops_guru.types.log_anomaly_classes._deserialize_json(
                data["LogAnomalyClasses"]
            )
        )
    return out
