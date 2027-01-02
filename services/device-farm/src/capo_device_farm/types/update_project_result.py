"""Generated from Smithy shape ``com.amazonaws.devicefarm#UpdateProjectResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.project


class UpdateProjectResult(TypedDict, closed=True):
    project: NotRequired["capo_device_farm.types.project.Project"]
    """<p>The project to update.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateProjectResult:
    out: UpdateProjectResult = {}  # type: ignore[typeddict-item]
    if data.get("project") is not None:
        import capo_device_farm.types.project

        out["project"] = capo_device_farm.types.project._deserialize_aws_json_1_1(
            data["project"]
        )
    return out
