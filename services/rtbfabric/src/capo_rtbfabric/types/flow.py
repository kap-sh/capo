"""Generated from Smithy shape ``com.amazonaws.rtbfabric#Flow``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_name
    import capo_rtbfabric.types.flow_pipeline


class Flow(TypedDict, closed=True):
    name: "capo_rtbfabric.types.flow_name.FlowName"
    """<p>The flow's name, unique within the link.</p>"""
    pipeline: "capo_rtbfabric.types.flow_pipeline.FlowPipeline"
    """<p>The pipeline that the flow's modules run in. In a sequential pipeline, each module sees the previous module's output. In a phased pipeline, a phase's modules see the prior phase's output, not each other's.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Flow) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_rtbfabric.types.flow_pipeline

    out["pipeline"] = capo_rtbfabric.types.flow_pipeline._serialize_json(
        value["pipeline"]
    )
    return out


def _deserialize_json(data: dict) -> Flow:
    out: Flow = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("pipeline") is not None:
        import capo_rtbfabric.types.flow_pipeline

        out["pipeline"] = capo_rtbfabric.types.flow_pipeline._deserialize_json(
            data["pipeline"]
        )
    else:
        out["pipeline"] = {"$unknown": {"name": ""}}
    return out
