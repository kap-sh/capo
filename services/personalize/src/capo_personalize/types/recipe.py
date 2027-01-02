"""Generated from Smithy shape ``com.amazonaws.personalize#Recipe``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.date
    import capo_personalize.types.description
    import capo_personalize.types.name
    import capo_personalize.types.recipe_type
    import capo_personalize.types.status


class Recipe(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the recipe.</p>"""
    recipe_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the recipe.</p>"""
    algorithm_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the algorithm that Amazon Personalize uses to train the model.</p>"""
    feature_transformation_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the FeatureTransformation object.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the recipe.</p>"""
    description: NotRequired["capo_personalize.types.description.Description"]
    """<p>The description of the recipe.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix format) that the recipe was created.</p>"""
    recipe_type: NotRequired["capo_personalize.types.recipe_type.RecipeType"]
    """<p>One of the following values:</p> <ul> <li> <p>PERSONALIZED_RANKING</p> </li> <li> <p>RELATED_ITEMS</p> </li> <li> <p>USER_PERSONALIZATION</p> </li> </ul>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The date and time (in Unix format) that the recipe was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Recipe:
    out: Recipe = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("recipeArn") is not None:
        out["recipe_arn"] = data["recipeArn"]
    if data.get("algorithmArn") is not None:
        out["algorithm_arn"] = data["algorithmArn"]
    if data.get("featureTransformationArn") is not None:
        out["feature_transformation_arn"] = data["featureTransformationArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("recipeType") is not None:
        out["recipe_type"] = data["recipeType"]
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    return out
