"""Generated from Smithy shape ``com.amazonaws.databrew#DescribeProjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.arn
    import capo_databrew.types.created_by
    import capo_databrew.types.dataset_name
    import capo_databrew.types.date
    import capo_databrew.types.last_modified_by
    import capo_databrew.types.opened_by
    import capo_databrew.types.project_name
    import capo_databrew.types.recipe_name
    import capo_databrew.types.sample
    import capo_databrew.types.session_status
    import capo_databrew.types.tag_map


class DescribeProjectResponse(TypedDict, closed=True):
    create_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the project was created.</p>"""
    created_by: NotRequired["capo_databrew.types.created_by.CreatedBy"]
    """<p>The identifier (user name) of the user who created the project.</p>"""
    dataset_name: NotRequired["capo_databrew.types.dataset_name.DatasetName"]
    """<p>The dataset associated with the project.</p>"""
    last_modified_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time that the project was last modified.</p>"""
    last_modified_by: NotRequired["capo_databrew.types.last_modified_by.LastModifiedBy"]
    """<p>The identifier (user name) of the user who last modified the project.</p>"""
    name: "capo_databrew.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    recipe_name: NotRequired["capo_databrew.types.recipe_name.RecipeName"]
    """<p>The recipe associated with this job.</p>"""
    resource_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the project.</p>"""
    sample: NotRequired["capo_databrew.types.sample.Sample"]
    role_arn: NotRequired["capo_databrew.types.arn.Arn"]
    """<p>The ARN of the Identity and Access Management (IAM) role to be assumed when DataBrew runs the job.</p>"""
    tags: NotRequired["capo_databrew.types.tag_map.TagMap"]
    """<p>Metadata tags associated with this project.</p>"""
    session_status: NotRequired["capo_databrew.types.session_status.SessionStatus"]
    """<p>Describes the current state of the session:</p> <ul> <li> <p> <code>PROVISIONING</code> - allocating resources for the session.</p> </li> <li> <p> <code>INITIALIZING</code> - getting the session ready for first use.</p> </li> <li> <p> <code>ASSIGNED</code> - the session is ready for use.</p> </li> </ul>"""
    opened_by: NotRequired["capo_databrew.types.opened_by.OpenedBy"]
    """<p>The identifier (user name) of the user that opened the project for use. </p>"""
    open_date: NotRequired["capo_databrew.types.date.Date"]
    """<p>The date and time when the project was opened. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeProjectResponse:
    out: DescribeProjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreateDate") is not None:
        import capo_databrew.types.date

        out["create_date"] = capo_databrew.types.date._deserialize_json(
            data["CreateDate"]
        )
    if data.get("CreatedBy") is not None:
        out["created_by"] = data["CreatedBy"]
    if data.get("DatasetName") is not None:
        out["dataset_name"] = data["DatasetName"]
    if data.get("LastModifiedDate") is not None:
        import capo_databrew.types.date

        out["last_modified_date"] = capo_databrew.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("RecipeName") is not None:
        out["recipe_name"] = data["RecipeName"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("Sample") is not None:
        import capo_databrew.types.sample

        out["sample"] = capo_databrew.types.sample._deserialize_json(data["Sample"])
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("Tags") is not None:
        import capo_databrew.types.tag_map

        out["tags"] = capo_databrew.types.tag_map._deserialize_json(data["Tags"])
    if data.get("SessionStatus") is not None:
        import capo_databrew.types.session_status

        out["session_status"] = capo_databrew.types.session_status._deserialize_json(
            data["SessionStatus"]
        )
    if data.get("OpenedBy") is not None:
        out["opened_by"] = data["OpenedBy"]
    if data.get("OpenDate") is not None:
        import capo_databrew.types.date

        out["open_date"] = capo_databrew.types.date._deserialize_json(data["OpenDate"])
    return out
