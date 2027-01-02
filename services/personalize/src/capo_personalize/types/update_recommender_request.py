"""Generated from Smithy shape ``com.amazonaws.personalize#UpdateRecommenderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.recommender_config


class UpdateRecommenderRequest(TypedDict, closed=True):
    recommender_arn: "capo_personalize.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the recommender to modify.</p>"""
    recommender_config: "capo_personalize.types.recommender_config.RecommenderConfig"
    """<p>The configuration details of the recommender.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateRecommenderRequest) -> dict:
    out: dict = {}
    out["recommenderArn"] = value["recommender_arn"]
    import capo_personalize.types.recommender_config

    out["recommenderConfig"] = (
        capo_personalize.types.recommender_config._serialize_aws_json_1_1(
            value["recommender_config"]
        )
    )
    return out
