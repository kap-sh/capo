"""Generated from Smithy shape ``com.amazonaws.connectparticipant#GetTranscriptRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.contact_id
    import capo_connectparticipant.types.max_results
    import capo_connectparticipant.types.next_token
    import capo_connectparticipant.types.participant_token
    import capo_connectparticipant.types.scan_direction
    import capo_connectparticipant.types.sort_key
    import capo_connectparticipant.types.start_position


class GetTranscriptRequest(TypedDict, closed=True):
    contact_id: NotRequired["capo_connectparticipant.types.contact_id.ContactId"]
    """<p>The contactId from the current contact chain for which transcript is needed.</p>"""
    max_results: NotRequired["capo_connectparticipant.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the page. Default: 10. </p>"""
    next_token: NotRequired["capo_connectparticipant.types.next_token.NextToken"]
    """<p>The pagination token. Use the value returned previously in the next subsequent request to retrieve the next set of results.</p>"""
    scan_direction: NotRequired[
        "capo_connectparticipant.types.scan_direction.ScanDirection"
    ]
    """<p>The direction from StartPosition from which to retrieve message. Default: BACKWARD when no StartPosition is provided, FORWARD with StartPosition. </p>"""
    sort_order: NotRequired["capo_connectparticipant.types.sort_key.SortKey"]
    """<p>The sort order for the records. Default: DESCENDING.</p>"""
    start_position: NotRequired[
        "capo_connectparticipant.types.start_position.StartPosition"
    ]
    """<p>A filtering option for where to start.</p>"""
    connection_token: "capo_connectparticipant.types.participant_token.ParticipantToken"
    """<p>The authentication token associated with the participant's connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetTranscriptRequest) -> dict:
    out: dict = {}
    if "contact_id" in value:
        out["ContactId"] = value["contact_id"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "scan_direction" in value:
        import capo_connectparticipant.types.scan_direction

        out["ScanDirection"] = (
            capo_connectparticipant.types.scan_direction._serialize_json(
                value["scan_direction"]
            )
        )
    if "sort_order" in value:
        import capo_connectparticipant.types.sort_key

        out["SortOrder"] = capo_connectparticipant.types.sort_key._serialize_json(
            value["sort_order"]
        )
    if "start_position" in value:
        import capo_connectparticipant.types.start_position

        out["StartPosition"] = (
            capo_connectparticipant.types.start_position._serialize_json(
                value["start_position"]
            )
        )
    return out
