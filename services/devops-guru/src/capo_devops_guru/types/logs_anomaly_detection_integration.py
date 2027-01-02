"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogsAnomalyDetectionIntegration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.opt_in_status


class LogsAnomalyDetectionIntegration(TypedDict, closed=True):
    opt_in_status: NotRequired["capo_devops_guru.types.opt_in_status.OptInStatus"]
    """<p>Specifies if DevOps Guru is configured to perform log anomaly detection on CloudWatch log groups.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogsAnomalyDetectionIntegration:
    out: LogsAnomalyDetectionIntegration = {}  # type: ignore[typeddict-item]
    if data.get("OptInStatus") is not None:
        import capo_devops_guru.types.opt_in_status

        out["opt_in_status"] = capo_devops_guru.types.opt_in_status._deserialize_json(
            data["OptInStatus"]
        )
    return out
