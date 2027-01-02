"""Generated from Smithy shape ``com.amazonaws.mediaconnect#TransportMediaInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__list_of_transport_stream_program


class TransportMediaInfo(TypedDict, closed=True):
    programs: NotRequired[
        "capo_mediaconnect.types.__list_of_transport_stream_program.__listOfTransportStreamProgram"
    ]
    """<p> The list of transport stream programs in the current flow's source.</p>"""
    ts_id: NotRequired["int"]
    """<p>The transport stream ID (TSID) of the source, from the Program Association Table (PAT).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransportMediaInfo:
    out: TransportMediaInfo = {}  # type: ignore[typeddict-item]
    if data.get("programs") is not None:
        import capo_mediaconnect.types.__list_of_transport_stream_program

        out["programs"] = (
            capo_mediaconnect.types.__list_of_transport_stream_program._deserialize_json(
                data["programs"]
            )
        )
    if data.get("tsId") is not None:
        out["ts_id"] = data["tsId"]
    return out
