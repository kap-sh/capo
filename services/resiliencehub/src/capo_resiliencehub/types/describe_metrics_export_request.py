"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DescribeMetricsExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.string255


class DescribeMetricsExportRequest(TypedDict, closed=True):
    metrics_export_id: "capo_resiliencehub.types.string255.String255"
    """<p>Identifier of the metrics export task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeMetricsExportRequest) -> dict:
    out: dict = {}
    out["metricsExportId"] = value["metrics_export_id"]
    return out
