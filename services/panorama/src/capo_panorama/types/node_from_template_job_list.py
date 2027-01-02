"""Generated from Smithy shape ``com.amazonaws.panorama#NodeFromTemplateJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.node_from_template_job

NodeFromTemplateJobList: TypeAlias = list[
    "capo_panorama.types.node_from_template_job.NodeFromTemplateJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeFromTemplateJobList:
    import capo_panorama.types.node_from_template_job

    out: NodeFromTemplateJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.node_from_template_job._deserialize_json(item))
    return out
