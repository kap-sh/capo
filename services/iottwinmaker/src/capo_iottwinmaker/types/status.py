"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#Status``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.error_details
    import capo_iottwinmaker.types.state


class Status(TypedDict, closed=True):
    state: NotRequired["capo_iottwinmaker.types.state.State"]
    """<p>The current state of the entity, component, component type, or workspace.</p>"""
    error: NotRequired["capo_iottwinmaker.types.error_details.ErrorDetails"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Status:
    out: Status = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("error") is not None:
        import capo_iottwinmaker.types.error_details

        out["error"] = capo_iottwinmaker.types.error_details._deserialize_json(
            data["error"]
        )
    return out
