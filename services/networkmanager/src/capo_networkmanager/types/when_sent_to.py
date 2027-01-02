"""Generated from Smithy shape ``com.amazonaws.networkmanager#WhenSentTo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.when_sent_to_segments_list


class WhenSentTo(TypedDict, closed=True):
    when_sent_to_segments_list: NotRequired[
        "capo_networkmanager.types.when_sent_to_segments_list.WhenSentToSegmentsList"
    ]
    """<p>The list of destination segments when the service insertion action is <code>send-to</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WhenSentTo:
    out: WhenSentTo = {}  # type: ignore[typeddict-item]
    if data.get("WhenSentToSegmentsList") is not None:
        import capo_networkmanager.types.when_sent_to_segments_list

        out["when_sent_to_segments_list"] = (
            capo_networkmanager.types.when_sent_to_segments_list._deserialize_json(
                data["WhenSentToSegmentsList"]
            )
        )
    return out
