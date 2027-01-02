"""Generated from Smithy shape ``com.amazonaws.mediatailor#ScheduleConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.clip_range
    import capo_mediatailor.types.transition


class ScheduleConfiguration(TypedDict, closed=True):
    transition: "capo_mediatailor.types.transition.Transition"
    """<p>Program transition configurations.</p>"""
    clip_range: NotRequired["capo_mediatailor.types.clip_range.ClipRange"]
    """<p>Program clip range configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleConfiguration) -> dict:
    out: dict = {}
    import capo_mediatailor.types.transition

    out["Transition"] = capo_mediatailor.types.transition._serialize_json(
        value["transition"]
    )
    if "clip_range" in value:
        import capo_mediatailor.types.clip_range

        out["ClipRange"] = capo_mediatailor.types.clip_range._serialize_json(
            value["clip_range"]
        )
    return out
