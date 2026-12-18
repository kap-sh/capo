"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#DeleteMediaInsightsPipelineConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.non_empty_string


class DeleteMediaInsightsPipelineConfigurationRequest(TypedDict, closed=True):
    identifier: "capo_chime_sdk_media_pipelines.types.non_empty_string.NonEmptyString"
    """<p>The unique identifier of the resource to be deleted. Valid values include the name and ARN of the media insights pipeline configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMediaInsightsPipelineConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteMediaInsightsPipelineConfigurationRequest:
    out: DeleteMediaInsightsPipelineConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
