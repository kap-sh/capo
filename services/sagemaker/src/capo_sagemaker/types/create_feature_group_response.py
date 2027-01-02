"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateFeatureGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_group_arn


class CreateFeatureGroupResponse(TypedDict, closed=True):
    feature_group_arn: NotRequired[
        "capo_sagemaker.types.feature_group_arn.FeatureGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the <code>FeatureGroup</code>. This is a unique identifier for the feature group. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateFeatureGroupResponse:
    out: CreateFeatureGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("FeatureGroupArn") is not None:
        out["feature_group_arn"] = data["FeatureGroupArn"]
    return out
