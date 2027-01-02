"""Generated from Smithy shape ``com.amazonaws.batch#EcsPropertiesDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.list_ecs_task_details


class EcsPropertiesDetail(TypedDict, closed=True):
    task_properties: NotRequired[
        "capo_batch.types.list_ecs_task_details.ListEcsTaskDetails"
    ]
    """<p>The properties for the Amazon ECS task definition of a job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EcsPropertiesDetail:
    out: EcsPropertiesDetail = {}  # type: ignore[typeddict-item]
    if data.get("taskProperties") is not None:
        import capo_batch.types.list_ecs_task_details

        out["task_properties"] = (
            capo_batch.types.list_ecs_task_details._deserialize_json(
                data["taskProperties"]
            )
        )
    return out
