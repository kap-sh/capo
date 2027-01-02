"""Generated from Smithy shape ``com.amazonaws.connect#TaskTemplateFieldIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.task_template_field_name


class TaskTemplateFieldIdentifier(TypedDict, closed=True):
    name: NotRequired[
        "capo_connect.types.task_template_field_name.TaskTemplateFieldName"
    ]
    """<p>The name of the task template field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTemplateFieldIdentifier) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> TaskTemplateFieldIdentifier:
    out: TaskTemplateFieldIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
