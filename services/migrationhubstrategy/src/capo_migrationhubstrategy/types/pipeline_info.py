"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#PipelineInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.pipeline_type
    import capo_migrationhubstrategy.types.string


class PipelineInfo(TypedDict, closed=True):
    pipeline_type: NotRequired[
        "capo_migrationhubstrategy.types.pipeline_type.PipelineType"
    ]
    """<p>The type of pipeline.</p>"""
    pipeline_configuration_time_stamp: NotRequired[
        "capo_migrationhubstrategy.types.string.String"
    ]
    """<p>The time when the pipeline info was configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineInfo:
    out: PipelineInfo = {}  # type: ignore[typeddict-item]
    if data.get("pipelineType") is not None:
        out["pipeline_type"] = data["pipelineType"]
    if data.get("pipelineConfigurationTimeStamp") is not None:
        out["pipeline_configuration_time_stamp"] = data[
            "pipelineConfigurationTimeStamp"
        ]
    return out
