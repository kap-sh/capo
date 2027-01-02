"""Generated from Smithy shape ``com.amazonaws.connect#AutomaticFailConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.reference_id


class AutomaticFailConfiguration(TypedDict, closed=True):
    target_section: NotRequired["capo_connect.types.reference_id.ReferenceId"]
    """<p>The referenceId of the target section for auto failure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutomaticFailConfiguration) -> dict:
    out: dict = {}
    if "target_section" in value:
        out["TargetSection"] = value["target_section"]
    return out


def _deserialize_json(data: dict) -> AutomaticFailConfiguration:
    out: AutomaticFailConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("TargetSection") is not None:
        out["target_section"] = data["TargetSection"]
    return out
