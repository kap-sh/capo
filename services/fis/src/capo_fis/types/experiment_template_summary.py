"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.creation_time
    import capo_fis.types.experiment_template_description
    import capo_fis.types.experiment_template_id
    import capo_fis.types.last_update_time
    import capo_fis.types.resource_arn
    import capo_fis.types.tag_map


class ExperimentTemplateSummary(TypedDict, closed=True):
    id: NotRequired["capo_fis.types.experiment_template_id.ExperimentTemplateId"]
    """<p>The ID of the experiment template.</p>"""
    arn: NotRequired["capo_fis.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the experiment template.</p>"""
    description: NotRequired[
        "capo_fis.types.experiment_template_description.ExperimentTemplateDescription"
    ]
    """<p>The description of the experiment template.</p>"""
    creation_time: NotRequired["capo_fis.types.creation_time.CreationTime"]
    """<p>The time that the experiment template was created.</p>"""
    last_update_time: NotRequired["capo_fis.types.last_update_time.LastUpdateTime"]
    """<p>The time that the experiment template was last updated.</p>"""
    tags: NotRequired["capo_fis.types.tag_map.TagMap"]
    """<p>The tags for the experiment template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateSummary:
    out: ExperimentTemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("creationTime") is not None:
        import capo_fis.types.creation_time

        out["creation_time"] = capo_fis.types.creation_time._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdateTime") is not None:
        import capo_fis.types.last_update_time

        out["last_update_time"] = capo_fis.types.last_update_time._deserialize_json(
            data["lastUpdateTime"]
        )
    if data.get("tags") is not None:
        import capo_fis.types.tag_map

        out["tags"] = capo_fis.types.tag_map._deserialize_json(data["tags"])
    return out
