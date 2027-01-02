"""Generated from Smithy shape ``com.amazonaws.rum#BatchGetRumMetricDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.metric_definitions


class BatchGetRumMetricDefinitionsResponse(TypedDict, closed=True):
    metric_definitions: NotRequired[
        "capo_rum.types.metric_definitions.MetricDefinitions"
    ]
    """<p>An array of structures that display information about the metrics that are sent by the specified app monitor to the specified destination.</p>"""
    next_token: NotRequired["str"]
    """<p>A token that you can use in a subsequent operation to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetRumMetricDefinitionsResponse:
    out: BatchGetRumMetricDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MetricDefinitions") is not None:
        import capo_rum.types.metric_definitions

        out["metric_definitions"] = capo_rum.types.metric_definitions._deserialize_json(
            data["MetricDefinitions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
