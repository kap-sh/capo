"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.resource_name
    import capo_imagebuilder.types.version_number
    import capo_imagebuilder.types.workflow_type
    import capo_imagebuilder.types.workflow_wildcard_version_arn


class WorkflowVersion(TypedDict, closed=True):
    arn: NotRequired[
        "capo_imagebuilder.types.workflow_wildcard_version_arn.WorkflowWildcardVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the workflow resource.</p>"""
    name: NotRequired["capo_imagebuilder.types.resource_name.ResourceName"]
    """<p>The name of the workflow.</p>"""
    version: NotRequired["capo_imagebuilder.types.version_number.VersionNumber"]
    """<p>The semantic version of the workflow resource. The format includes three nodes: <major>.<minor>.<patch>.</p>"""
    description: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Describes the workflow.</p>"""
    type: NotRequired["capo_imagebuilder.types.workflow_type.WorkflowType"]
    """<p>The image creation stage that this workflow applies to.</p>"""
    owner: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The owner of the workflow resource.</p>"""
    date_created: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when Image Builder created the workflow version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowVersion:
    out: WorkflowVersion = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("type") is not None:
        import capo_imagebuilder.types.workflow_type

        out["type"] = capo_imagebuilder.types.workflow_type._deserialize_json(
            data["type"]
        )
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("dateCreated") is not None:
        out["date_created"] = data["dateCreated"]
    return out
