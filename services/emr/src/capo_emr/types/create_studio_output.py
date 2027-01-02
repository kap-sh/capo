"""Generated from Smithy shape ``com.amazonaws.emr#CreateStudioOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.xml_string
    import capo_emr.types.xml_string_max_len256


class CreateStudioOutput(TypedDict, closed=True):
    studio_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The ID of the Amazon EMR Studio.</p>"""
    url: NotRequired["capo_emr.types.xml_string.XmlString"]
    """<p>The unique Studio access URL.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateStudioOutput:
    out: CreateStudioOutput = {}  # type: ignore[typeddict-item]
    if data.get("StudioId") is not None:
        out["studio_id"] = data["StudioId"]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    return out
