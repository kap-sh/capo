"""Generated from Smithy shape ``com.amazonaws.dsql#MetricGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.metric_group


class MetricGroupResponse(TypedDict, closed=True):
    metric_group: "capo_dsql.types.metric_group.MetricGroup"
    """<p>The name of the metric group that you enabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetricGroupResponse:
    out: MetricGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricGroup") is not None:
        import capo_dsql.types.metric_group

        out["metric_group"] = capo_dsql.types.metric_group._deserialize_json(
            data["metricGroup"]
        )
    else:
        import typing

        out["metric_group"] = typing.cast(
            "capo_dsql.types.metric_group.MetricGroup", ""
        )
    return out
