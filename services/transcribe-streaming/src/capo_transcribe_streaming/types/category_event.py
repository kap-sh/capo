"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#CategoryEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_transcribe_streaming._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.matched_category_details
    import capo_transcribe_streaming.types.string_list


class CategoryEvent(TypedDict, closed=True):
    matched_categories: NotRequired[
        "capo_transcribe_streaming.types.string_list.StringList"
    ]
    """<p>Lists the categories that were matched in your audio segment.</p>"""
    matched_details: NotRequired[
        "capo_transcribe_streaming.types.matched_category_details.MatchedCategoryDetails"
    ]
    """<p>Contains information about the matched categories, including category names and timestamps.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CategoryEvent:
    out: CategoryEvent = {}  # type: ignore[typeddict-item]
    if data.get("MatchedCategories") is not None:
        import capo_transcribe_streaming.types.string_list

        out["matched_categories"] = (
            capo_transcribe_streaming.types.string_list._deserialize_json(
                data["MatchedCategories"]
            )
        )
    if data.get("MatchedDetails") is not None:
        import capo_transcribe_streaming.types.matched_category_details

        out["matched_details"] = (
            capo_transcribe_streaming.types.matched_category_details._deserialize_json(
                data["MatchedDetails"]
            )
        )
    return out


def _deserialize_event_json(message: Message) -> CategoryEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: CategoryEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
