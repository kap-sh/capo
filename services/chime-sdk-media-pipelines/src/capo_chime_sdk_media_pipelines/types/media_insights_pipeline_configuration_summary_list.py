"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#MediaInsightsPipelineConfigurationSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary

MediaInsightsPipelineConfigurationSummaryList: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary.MediaInsightsPipelineConfigurationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MediaInsightsPipelineConfigurationSummaryList:
    import capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary

    out: MediaInsightsPipelineConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: MediaInsightsPipelineConfigurationSummaryList,
) -> list[Any]:
    import capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary

    return [
        capo_chime_sdk_media_pipelines.types.media_insights_pipeline_configuration_summary._redact_sensitive(
            item
        )
        for item in value
    ]
