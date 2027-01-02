"""Generated from Smithy shape ``com.amazonaws.connect#InvisibleFieldInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.task_template_field_identifier


class InvisibleFieldInfo(TypedDict, closed=True):
    id: NotRequired[
        "capo_connect.types.task_template_field_identifier.TaskTemplateFieldIdentifier"
    ]
    """<p>Identifier of the invisible field.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: InvisibleFieldInfo) -> dict:
    out: dict = {}
    if "id" in value:
        import capo_connect.types.task_template_field_identifier

        out["Id"] = capo_connect.types.task_template_field_identifier._serialize_json(
            value["id"]
        )
    return out


def _deserialize_json(data: dict) -> InvisibleFieldInfo:
    out: InvisibleFieldInfo = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        import capo_connect.types.task_template_field_identifier

        out["id"] = capo_connect.types.task_template_field_identifier._deserialize_json(
            data["Id"]
        )
    return out
