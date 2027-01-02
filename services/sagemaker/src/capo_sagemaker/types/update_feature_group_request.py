"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateFeatureGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_additions
    import capo_sagemaker.types.feature_group_name_or_arn
    import capo_sagemaker.types.online_store_config_update
    import capo_sagemaker.types.throughput_config_update


class UpdateFeatureGroupRequest(TypedDict, closed=True):
    feature_group_name: NotRequired[
        "capo_sagemaker.types.feature_group_name_or_arn.FeatureGroupNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the feature group that you're updating.</p>"""
    feature_additions: NotRequired[
        "capo_sagemaker.types.feature_additions.FeatureAdditions"
    ]
    """<p>Updates the feature group. Updating a feature group is an asynchronous operation. When you get an HTTP 200 response, you've made a valid request. It takes some time after you've made a valid request for Feature Store to update the feature group.</p>"""
    online_store_config: NotRequired[
        "capo_sagemaker.types.online_store_config_update.OnlineStoreConfigUpdate"
    ]
    """<p>Updates the feature group online store configuration.</p>"""
    throughput_config: NotRequired[
        "capo_sagemaker.types.throughput_config_update.ThroughputConfigUpdate"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateFeatureGroupRequest) -> dict:
    out: dict = {}
    if "feature_group_name" in value:
        out["FeatureGroupName"] = value["feature_group_name"]
    if "feature_additions" in value:
        import capo_sagemaker.types.feature_additions

        out["FeatureAdditions"] = (
            capo_sagemaker.types.feature_additions._serialize_aws_json_1_1(
                value["feature_additions"]
            )
        )
    if "online_store_config" in value:
        import capo_sagemaker.types.online_store_config_update

        out["OnlineStoreConfig"] = (
            capo_sagemaker.types.online_store_config_update._serialize_aws_json_1_1(
                value["online_store_config"]
            )
        )
    if "throughput_config" in value:
        import capo_sagemaker.types.throughput_config_update

        out["ThroughputConfig"] = (
            capo_sagemaker.types.throughput_config_update._serialize_aws_json_1_1(
                value["throughput_config"]
            )
        )
    return out
