"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SystemEventDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.system_event_metadata


class SystemEventDetails(TypedDict, closed=True):
    title: "str"
    """<p>The title of the event.</p>"""
    description: "str"
    """<p>The description of the event.</p>"""
    event_metadata: NotRequired[
        "capo_resiliencehubv2.types.system_event_metadata.SystemEventMetadata"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SystemEventDetails:
    out: SystemEventDetails = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("eventMetadata") is not None:
        import capo_resiliencehubv2.types.system_event_metadata

        out["event_metadata"] = (
            capo_resiliencehubv2.types.system_event_metadata._deserialize_json(
                data["eventMetadata"]
            )
        )
    return out
