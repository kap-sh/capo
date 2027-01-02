"""Generated from Smithy shape ``com.amazonaws.personalize#CreateRecommenderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.name
    import capo_personalize.types.recommender_config
    import capo_personalize.types.tags


class CreateRecommenderRequest(TypedDict, closed=True):
    name: "capo_personalize.types.name.Name"
    """<p>The name of the recommender.</p>"""
    dataset_group_arn: "capo_personalize.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the destination domain dataset group for the recommender.</p>"""
    recipe_arn: "capo_personalize.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the recipe that the recommender will use. For a recommender, a recipe is a Domain dataset group use case. Only Domain dataset group use cases can be used to create a recommender. For information about use cases see <a href="https://docs.aws.amazon.com/personalize/latest/dg/domain-use-cases.html">Choosing recommender use cases</a>. </p>"""
    recommender_config: NotRequired[
        "capo_personalize.types.recommender_config.RecommenderConfig"
    ]
    """<p>The configuration details of the recommender.</p>"""
    tags: NotRequired["capo_personalize.types.tags.Tags"]
    """<p>A list of <a href="https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html">tags</a> to apply to the recommender.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateRecommenderRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["datasetGroupArn"] = value["dataset_group_arn"]
    out["recipeArn"] = value["recipe_arn"]
    if "recommender_config" in value:
        import capo_personalize.types.recommender_config

        out["recommenderConfig"] = (
            capo_personalize.types.recommender_config._serialize_aws_json_1_1(
                value["recommender_config"]
            )
        )
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: CreateRecommenderRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._redact_sensitive(value["tags"])
    return out
