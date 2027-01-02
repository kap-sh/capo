"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#TrackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.serverless_track

TrackList: TypeAlias = list[
    "capo_redshift_serverless.types.serverless_track.ServerlessTrack"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrackList:
    import capo_redshift_serverless.types.serverless_track

    out: TrackList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.serverless_track._deserialize_aws_json_1_1(
                item
            )
        )
    return out
