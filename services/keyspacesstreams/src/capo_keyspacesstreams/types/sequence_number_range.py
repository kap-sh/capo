"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#SequenceNumberRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.sequence_number


class SequenceNumberRange(TypedDict, closed=True):
    starting_sequence_number: NotRequired[
        "capo_keyspacesstreams.types.sequence_number.SequenceNumber"
    ]
    """<p>The starting sequence number of the range.</p>"""
    ending_sequence_number: NotRequired[
        "capo_keyspacesstreams.types.sequence_number.SequenceNumber"
    ]
    """<p>The ending sequence number of the range, which may be null for open-ended ranges.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SequenceNumberRange:
    out: SequenceNumberRange = {}  # type: ignore[typeddict-item]
    if data.get("startingSequenceNumber") is not None:
        out["starting_sequence_number"] = data["startingSequenceNumber"]
    if data.get("endingSequenceNumber") is not None:
        out["ending_sequence_number"] = data["endingSequenceNumber"]
    return out
