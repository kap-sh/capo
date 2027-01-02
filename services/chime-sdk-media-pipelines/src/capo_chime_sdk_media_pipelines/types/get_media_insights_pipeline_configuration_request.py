"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#GetMediaInsightsPipelineConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.non_empty_string


class GetMediaInsightsPipelineConfigurationRequest(TypedDict, closed=True):
    identifier: "capo_chime_sdk_media_pipelines.types.non_empty_string.NonEmptyString"
    """<p>The unique identifier of the requested resource. Valid values include the name and ARN of the media insights pipeline configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMediaInsightsPipelineConfigurationRequest) -> dict:
    out: dict = {}
    return out
