"""Generated from Smithy shape ``com.amazonaws.personalize#FeatureTransformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.date
    import capo_personalize.types.featurization_parameters
    import capo_personalize.types.name
    import capo_personalize.types.status


class FeatureTransformation(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the feature transformation.</p>"""
    feature_transformation_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the FeatureTransformation object.</p>"""
    default_parameters: NotRequired[
        "capo_personalize.types.featurization_parameters.FeaturizationParameters"
    ]
    """<p>Provides the default parameters for feature transformation.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The creation date and time (in Unix time) of the feature transformation.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The last update date and time (in Unix time) of the feature transformation.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the feature transformation.</p> <p>A feature transformation can be in one of the following states:</p> <ul> <li> <p>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FeatureTransformation:
    out: FeatureTransformation = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("featureTransformationArn") is not None:
        out["feature_transformation_arn"] = data["featureTransformationArn"]
    if data.get("defaultParameters") is not None:
        import capo_personalize.types.featurization_parameters

        out["default_parameters"] = (
            capo_personalize.types.featurization_parameters._deserialize_aws_json_1_1(
                data["defaultParameters"]
            )
        )
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
