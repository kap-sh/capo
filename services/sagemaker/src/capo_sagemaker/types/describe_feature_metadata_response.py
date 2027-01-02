"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeFeatureMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.feature_description
    import capo_sagemaker.types.feature_group_arn
    import capo_sagemaker.types.feature_group_name
    import capo_sagemaker.types.feature_name
    import capo_sagemaker.types.feature_parameters
    import capo_sagemaker.types.feature_type
    import capo_sagemaker.types.last_modified_time


class DescribeFeatureMetadataResponse(TypedDict, closed=True):
    feature_group_arn: NotRequired[
        "capo_sagemaker.types.feature_group_arn.FeatureGroupArn"
    ]
    """<p>The Amazon Resource Number (ARN) of the feature group that contains the feature.</p>"""
    feature_group_name: NotRequired[
        "capo_sagemaker.types.feature_group_name.FeatureGroupName"
    ]
    """<p>The name of the feature group that you've specified.</p>"""
    feature_name: NotRequired["capo_sagemaker.types.feature_name.FeatureName"]
    """<p>The name of the feature that you've specified.</p>"""
    feature_type: NotRequired["capo_sagemaker.types.feature_type.FeatureType"]
    """<p>The data type of the feature.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A timestamp indicating when the feature was created.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A timestamp indicating when the metadata for the feature group was modified. For example, if you add a parameter describing the feature, the timestamp changes to reflect the last time you </p>"""
    description: NotRequired[
        "capo_sagemaker.types.feature_description.FeatureDescription"
    ]
    """<p>The description you added to describe the feature.</p>"""
    parameters: NotRequired["capo_sagemaker.types.feature_parameters.FeatureParameters"]
    """<p>The key-value pairs that you added to describe the feature.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFeatureMetadataResponse:
    out: DescribeFeatureMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupArn") is not None:
        out["feature_group_arn"] = data["FeatureGroupArn"]
    if data.get("FeatureGroupName") is not None:
        out["feature_group_name"] = data["FeatureGroupName"]
    if data.get("FeatureName") is not None:
        out["feature_name"] = data["FeatureName"]
    if data.get("FeatureType") is not None:
        import capo_sagemaker.types.feature_type

        out["feature_type"] = (
            capo_sagemaker.types.feature_type._deserialize_aws_json_1_1(
                data["FeatureType"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Parameters") is not None:
        import capo_sagemaker.types.feature_parameters

        out["parameters"] = (
            capo_sagemaker.types.feature_parameters._deserialize_aws_json_1_1(
                data["Parameters"]
            )
        )
    return out
