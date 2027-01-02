"""Generated from Smithy shape ``com.amazonaws.personalize#CreateDatasetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.dataset_type
    import capo_personalize.types.name
    import capo_personalize.types.tags


class CreateDatasetRequest(TypedDict, closed=True):
    name: "capo_personalize.types.name.Name"
    """<p>The name for the dataset.</p>"""
    schema_arn: "capo_personalize.types.arn.Arn"
    """<p>The ARN of the schema to associate with the dataset. The schema defines the dataset fields.</p>"""
    dataset_group_arn: "capo_personalize.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the dataset group to add the dataset to.</p>"""
    dataset_type: "capo_personalize.types.dataset_type.DatasetType"
    """<p>The type of dataset.</p> <p>One of the following (case insensitive) values:</p> <ul> <li> <p>Interactions</p> </li> <li> <p>Items</p> </li> <li> <p>Users</p> </li> <li> <p>Actions</p> </li> <li> <p>Action_Interactions</p> </li> </ul>"""
    tags: NotRequired["capo_personalize.types.tags.Tags"]
    """<p>A list of <a href="https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html">tags</a> to apply to the dataset.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateDatasetRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["schemaArn"] = value["schema_arn"]
    out["datasetGroupArn"] = value["dataset_group_arn"]
    out["datasetType"] = value["dataset_type"]
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: CreateDatasetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._redact_sensitive(value["tags"])
    return out
