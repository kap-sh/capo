"""Generated from Smithy shape ``com.amazonaws.databrew#Recipe``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.created_by
    import capo_databrew.types.date
    import capo_databrew.types.last_modified_by
    import capo_databrew.types.project_name
    import capo_databrew.types.published_by
    import capo_databrew.types.recipe_description
    import capo_databrew.types.recipe_name
    import capo_databrew.types.recipe_step_list
    import capo_databrew.types.recipe_version
    import capo_databrew.types.tag_map


class Recipe(TypedDict, closed=True):
    created_by: NotRequired["capo_databrew.types.created_by.CreatedBy"]
    """<p>The Amazon Resource Name (ARN) of the user who created the recipe.</p>"""
    create_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the recipe was created.</p>"""
    last_modified_by: NotRequired["capo_databrew.types.last_modified_by.LastModifiedBy"]
    """<p>The Amazon Resource Name (ARN) of the user who last modified the recipe.</p>"""
    last_modified_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The last modification date and time of the recipe.</p>"""
    project_name: NotRequired["capo_databrew.types.project_name.ProjectName"]
    """<p>The name of the project that the recipe is associated with.</p>"""
    published_by: NotRequired["capo_databrew.types.published_by.PublishedBy"]
    """<p>The Amazon Resource Name (ARN) of the user who published the recipe.</p>"""
    published_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time when the recipe was published.</p>"""
    description: NotRequired["capo_databrew.types.recipe_description.RecipeDescription"]
    """<p>The description of the recipe.</p>"""
    name: "capo_databrew.types.recipe_name.RecipeName"
    """<p>The unique name for the recipe.</p>"""
    resource_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the recipe.</p>"""
    steps: NotRequired["capo_databrew.types.recipe_step_list.RecipeStepList"]
    """<p>A list of steps that are defined by the recipe.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags that have been applied to the recipe.</p>"""
    recipe_version: NotRequired["capo_databrew.types.recipe_version.RecipeVersion"]
    """<p>The identifier for the version for the recipe. Must be one of the following:</p> <ul> <li> <p>Numeric version (<code>X.Y</code>) - <code>X</code> and <code>Y</code> stand for major and minor version numbers. The maximum length of each is 6 digits, and neither can be negative values. Both <code>X</code> and <code>Y</code> are required, and "0.0" isn't a valid version.</p> </li> <li> <p> <code>LATEST_WORKING</code> - the most recent valid version being developed in a DataBrew project.</p> </li> <li> <p> <code>LATEST_PUBLISHED</code> - the most recent published version.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Recipe:
    out: Recipe = {}  # type: ignore[typeddict-item]
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("CreateDate") is not None:
        import capo_databrew.types.date

        out["create_date"] = capo_databrew.types.date._deserialize_json(
            data["CreateDate"]
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("LastModifiedDate") is not None:
        import capo_databrew.types.date

        out["last_modified_date"] = capo_databrew.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("ProjectName") is not None:
        out["project_name"] = data["ProjectName"]
    if data.get("PublishedBy") is not None:
        out["published_by"] = data["PublishedBy"]
    if data.get("PublishedDate") is not None:
        import capo_databrew.types.date

        out["published_date"] = capo_databrew.types.date._deserialize_json(
            data["PublishedDate"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Steps") is not None:
        import capo_databrew.types.recipe_step_list

        out["steps"] = capo_databrew.types.recipe_step_list._deserialize_json(
            data["Steps"]
        )
    if data.get("Tags") is not None:
        import capo_databrew.types.tag_map

        out["tags"] = capo_databrew.types.tag_map._deserialize_json(data["Tags"])
    if data.get("RecipeVersion") is not None:
        out["recipe_version"] = data["RecipeVersion"]
    return out
