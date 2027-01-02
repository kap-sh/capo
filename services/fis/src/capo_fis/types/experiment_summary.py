"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.creation_time
    import capo_fis.types.experiment_id
    import capo_fis.types.experiment_options
    import capo_fis.types.experiment_state
    import capo_fis.types.experiment_template_id
    import capo_fis.types.resource_arn
    import capo_fis.types.tag_map


class ExperimentSummary(TypedDict, closed=True):
    id: NotRequired["capo_fis.types.experiment_id.ExperimentId"]
    """<p>The ID of the experiment.</p>"""
    arn: NotRequired["capo_fis.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the experiment.</p>"""
    experiment_template_id: NotRequired[
        "capo_fis.types.experiment_template_id.ExperimentTemplateId"
    ]
    """<p>The ID of the experiment template.</p>"""
    state: NotRequired["capo_fis.types.experiment_state.ExperimentState"]
    """<p>The state of the experiment.</p>"""
    creation_time: NotRequired["capo_fis.types.creation_time.CreationTime"]
    """<p>The time that the experiment was created.</p>"""
    tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the experiment.</p>"""
    experiment_options: NotRequired[
        "capo_fis.types.experiment_options.ExperimentOptions"
    ]
    """<p>The experiment options for the experiment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentSummary:
    out: ExperimentSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("experimentTemplateId") is not None:
        out["experiment_template_id"] = data["experimentTemplateId"]
    if data.get("state") is not None:
        import capo_fis.types.experiment_state

        out["state"] = capo_fis.types.experiment_state._deserialize_json(data["state"])
    if data.get("creationTime") is not None:
        import capo_fis.types.creation_time

        out["creation_time"] = capo_fis.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("tags") is not None:
        import capo_fis.types.tag_map

        out["tags"] = capo_fis.types.tag_map._deserialize_json(data["tags"])
    if data.get("experimentOptions") is not None:
        import capo_fis.types.experiment_options

        out["experiment_options"] = capo_fis.types.experiment_options._deserialize_json(
            data["experimentOptions"]
        )
    return out
