"""Generated from Smithy shape ``com.amazonaws.configservice#FieldInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.field_name


class FieldInfo(TypedDict, closed=True):
    name: NotRequired["capo_config_service.types.field_name.FieldName"]
    """<p>Name of the field.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FieldInfo:
    out: FieldInfo = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
