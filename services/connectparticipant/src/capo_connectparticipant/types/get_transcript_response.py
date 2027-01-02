"""Generated from Smithy shape ``com.amazonaws.connectparticipant#GetTranscriptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.contact_id
    import capo_connectparticipant.types.next_token
    import capo_connectparticipant.types.transcript


class GetTranscriptResponse(TypedDict, closed=True):
    initial_contact_id: NotRequired[
        "capo_connectparticipant.types.contact_id.ContactId"
    ]
    """<p>The initial contact ID for the contact. </p>"""
    transcript: NotRequired["capo_connectparticipant.types.transcript.Transcript"]
    """<p>The list of messages in the session.</p>"""
    next_token: NotRequired["capo_connectparticipant.types.next_token.NextToken"]
    """<p>The pagination token. Use the value returned previously in the next subsequent request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTranscriptResponse:
    out: GetTranscriptResponse = {}  # type: ignore[typeddict-item]
    if data.get("InitialContactId") is not None:
        out["initial_contact_id"] = data["InitialContactId"]
    if data.get("Transcript") is not None:
        import capo_connectparticipant.types.transcript

        out["transcript"] = capo_connectparticipant.types.transcript._deserialize_json(
            data["Transcript"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
