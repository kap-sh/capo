"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#PipelineInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.pipeline_info

PipelineInfoList: TypeAlias = list[
    "capo_migrationhubstrategy.types.pipeline_info.PipelineInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipelineInfoList:
    import capo_migrationhubstrategy.types.pipeline_info

    out: PipelineInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.pipeline_info._deserialize_json(item)
        )
    return out
