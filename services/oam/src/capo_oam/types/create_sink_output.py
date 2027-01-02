"""Generated from Smithy shape ``com.amazonaws.oam#CreateSinkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_oam.types.tag_map_output


class CreateSinkOutput(TypedDict, closed=True):
    arn: NotRequired["str"]
    """<p>The ARN of the sink that is newly created.</p>"""
    id: NotRequired["str"]
    """<p>The random ID string that Amazon Web Services generated as part of the sink ARN.</p>"""
    name: NotRequired["str"]
    """<p>The name of the sink.</p>"""
    tags: NotRequired["capo_oam.types.tag_map_output.TagMapOutput"]
    """<p>The tags assigned to the sink.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSinkOutput:
    out: CreateSinkOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Tags") is not None:
        import capo_oam.types.tag_map_output

        out["tags"] = capo_oam.types.tag_map_output._deserialize_json(data["Tags"])
    return out
