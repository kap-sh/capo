"""Generated from Smithy shape ``com.amazonaws.guardduty#RuntimeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.process_details
    import capo_guardduty.types.runtime_context


class RuntimeDetails(TypedDict, closed=True):
    process: NotRequired["capo_guardduty.types.process_details.ProcessDetails"]
    """<p>Information about the observed process.</p>"""
    context: NotRequired["capo_guardduty.types.runtime_context.RuntimeContext"]
    """<p>Additional information about the suspicious activity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuntimeDetails:
    out: RuntimeDetails = {}  # type: ignore[typeddict-item]
    if data.get("process") is not None:
        import capo_guardduty.types.process_details

        out["process"] = capo_guardduty.types.process_details._deserialize_json(
            data["process"]
        )
    if data.get("context") is not None:
        import capo_guardduty.types.runtime_context

        out["context"] = capo_guardduty.types.runtime_context._deserialize_json(
            data["context"]
        )
    return out
