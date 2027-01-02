"""Generated from Smithy shape ``com.amazonaws.elementalinference#ContextualMetadataSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.resource_name


class ContextualMetadataSettings(TypedDict, closed=True):
    output_name: "capo_elementalinference.types.resource_name.ResourceName"
    """<p>The name of an ENABLED contextual metadata output on this feed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ContextualMetadataSettings) -> dict:
    out: dict = {}
    out["outputName"] = value["output_name"]
    return out


def _deserialize_json(data: dict) -> ContextualMetadataSettings:
    out: ContextualMetadataSettings = {}  # type: ignore[typeddict-item]
    if data.get("outputName") is not None:
        out["output_name"] = data["outputName"]
    else:
        out["output_name"] = ""
    return out
