"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#GetTrackRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.track_name


class GetTrackRequest(TypedDict, closed=True):
    track_name: "capo_redshift_serverless.types.track_name.TrackName"
    """<p>The name of the track of which its version is fetched.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetTrackRequest) -> dict:
    out: dict = {}
    out["trackName"] = value["track_name"]
    return out
