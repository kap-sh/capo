"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#GetTrackResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.serverless_track


class GetTrackResponse(TypedDict, closed=True):
    track: NotRequired[
        "capo_redshift_serverless.types.serverless_track.ServerlessTrack"
    ]
    """<p>The version of the specified track.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTrackResponse:
    out: GetTrackResponse = {}  # type: ignore[typeddict-item]
    if data.get("track") is not None:
        import capo_redshift_serverless.types.serverless_track

        out["track"] = (
            capo_redshift_serverless.types.serverless_track._deserialize_aws_json_1_1(
                data["track"]
            )
        )
    return out
