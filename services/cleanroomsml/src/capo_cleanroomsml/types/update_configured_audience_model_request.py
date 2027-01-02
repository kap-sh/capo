"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#UpdateConfiguredAudienceModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_model_arn
    import capo_cleanroomsml.types.audience_size_config
    import capo_cleanroomsml.types.configured_audience_model_arn
    import capo_cleanroomsml.types.configured_audience_model_output_config
    import capo_cleanroomsml.types.metrics_list
    import capo_cleanroomsml.types.min_matching_seed_size
    import capo_cleanroomsml.types.resource_description


class UpdateConfiguredAudienceModelRequest(TypedDict, closed=True):
    configured_audience_model_arn: "capo_cleanroomsml.types.configured_audience_model_arn.ConfiguredAudienceModelArn"
    """<p>The Amazon Resource Name (ARN) of the configured audience model that you want to update.</p>"""
    output_config: NotRequired[
        "capo_cleanroomsml.types.configured_audience_model_output_config.ConfiguredAudienceModelOutputConfig"
    ]
    """<p>The new output configuration.</p>"""
    audience_model_arn: NotRequired[
        "capo_cleanroomsml.types.audience_model_arn.AudienceModelArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the new audience model that you want to use.</p>"""
    shared_audience_metrics: NotRequired[
        "capo_cleanroomsml.types.metrics_list.MetricsList"
    ]
    """<p>The new value for whether to share audience metrics.</p>"""
    min_matching_seed_size: NotRequired[
        "capo_cleanroomsml.types.min_matching_seed_size.MinMatchingSeedSize"
    ]
    """<p>The minimum number of users from the seed audience that must match with users in the training data of the audience model.</p>"""
    audience_size_config: NotRequired[
        "capo_cleanroomsml.types.audience_size_config.AudienceSizeConfig"
    ]
    """<p>The new audience size configuration.</p>"""
    description: NotRequired[
        "capo_cleanroomsml.types.resource_description.ResourceDescription"
    ]
    """<p>The new description of the configured audience model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateConfiguredAudienceModelRequest) -> dict:
    out: dict = {}
    if "output_config" in value:
        import capo_cleanroomsml.types.configured_audience_model_output_config

        out["outputConfig"] = (
            capo_cleanroomsml.types.configured_audience_model_output_config._serialize_json(
                value["output_config"]
            )
        )
    if "audience_model_arn" in value:
        out["audienceModelArn"] = value["audience_model_arn"]
    if "shared_audience_metrics" in value:
        import capo_cleanroomsml.types.metrics_list

        out["sharedAudienceMetrics"] = (
            capo_cleanroomsml.types.metrics_list._serialize_json(
                value["shared_audience_metrics"]
            )
        )
    if "min_matching_seed_size" in value:
        out["minMatchingSeedSize"] = value["min_matching_seed_size"]
    if "audience_size_config" in value:
        import capo_cleanroomsml.types.audience_size_config

        out["audienceSizeConfig"] = (
            capo_cleanroomsml.types.audience_size_config._serialize_json(
                value["audience_size_config"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    return out
