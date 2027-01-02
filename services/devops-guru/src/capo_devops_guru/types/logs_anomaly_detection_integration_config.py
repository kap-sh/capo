"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogsAnomalyDetectionIntegrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.opt_in_status


class LogsAnomalyDetectionIntegrationConfig(TypedDict, closed=True):
    opt_in_status: NotRequired["capo_devops_guru.types.opt_in_status.OptInStatus"]
    """<p>Specifies if DevOps Guru is configured to perform log anomaly detection on CloudWatch log groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogsAnomalyDetectionIntegrationConfig) -> dict:
    out: dict = {}
    if "opt_in_status" in value:
        import capo_devops_guru.types.opt_in_status

        out["OptInStatus"] = capo_devops_guru.types.opt_in_status._serialize_json(
            value["opt_in_status"]
        )
    return out
