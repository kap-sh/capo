"""Generated from Smithy shape ``com.amazonaws.deadline#TaskRunManifestPropertiesListResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.task_run_manifest_properties_response

TaskRunManifestPropertiesListResponse: TypeAlias = list[
    "capo_deadline.types.task_run_manifest_properties_response.TaskRunManifestPropertiesResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskRunManifestPropertiesListResponse:
    import capo_deadline.types.task_run_manifest_properties_response

    out: TaskRunManifestPropertiesListResponse = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.task_run_manifest_properties_response._deserialize_json(
                item
            )
        )
    return out
