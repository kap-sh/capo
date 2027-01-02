"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#SourceMetricsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.metrics_filter_string


class SourceMetricsConfiguration(TypedDict, closed=True):
    metrics_selection_criteria: NotRequired[
        "capo_observabilityadmin.types.metrics_filter_string.MetricsFilterString"
    ]
    """<p>The filter expression that selects which source metrics to centralize. Currently, only <code>*</code> (all metrics) is supported. Other values return a validation error.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceMetricsConfiguration) -> dict:
    out: dict = {}
    if "metrics_selection_criteria" in value:
        out["MetricsSelectionCriteria"] = value["metrics_selection_criteria"]
    return out


def _deserialize_json(data: dict) -> SourceMetricsConfiguration:
    out: SourceMetricsConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("MetricsSelectionCriteria") is not None:
        out["metrics_selection_criteria"] = data["MetricsSelectionCriteria"]
    return out
