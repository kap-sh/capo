"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetMetricConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.summary_metric_configuration


class GetMetricConfigurationResponse(TypedDict, closed=True):
    summary_metric: NotRequired[
        "capo_iot_wireless.types.summary_metric_configuration.SummaryMetricConfiguration"
    ]
    """<p>The configuration status of the AWS account for summary metric aggregation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetricConfigurationResponse:
    out: GetMetricConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SummaryMetric") is not None:
        import capo_iot_wireless.types.summary_metric_configuration

        out["summary_metric"] = (
            capo_iot_wireless.types.summary_metric_configuration._deserialize_json(
                data["SummaryMetric"]
            )
        )
    return out
