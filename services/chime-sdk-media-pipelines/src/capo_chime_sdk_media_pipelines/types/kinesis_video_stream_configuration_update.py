"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#KinesisVideoStreamConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.data_retention_change_in_hours


class KinesisVideoStreamConfigurationUpdate(TypedDict, closed=True):
    data_retention_in_hours: NotRequired[
        "capo_chime_sdk_media_pipelines.types.data_retention_change_in_hours.DataRetentionChangeInHours"
    ]
    """<p>The updated time that data is retained.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KinesisVideoStreamConfigurationUpdate) -> dict:
    out: dict = {}
    if "data_retention_in_hours" in value:
        out["DataRetentionInHours"] = value["data_retention_in_hours"]
    return out
