"""Generated from Smithy shape ``com.amazonaws.personalize#Dataset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.dataset_type
    import capo_personalize.types.dataset_update_summary
    import capo_personalize.types.date
    import capo_personalize.types.name
    import capo_personalize.types.status
    import capo_personalize.types.tracking_id


class Dataset(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The name of the dataset.</p>"""
    dataset_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset that you want metadata for.</p>"""
    dataset_group_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the dataset group.</p>"""
    dataset_type: NotRequired["capo_personalize.types.dataset_type.DatasetType"]
    """<p>One of the following values:</p> <ul> <li> <p>Interactions</p> </li> <li> <p>Items</p> </li> <li> <p>Users</p> </li> <li> <p>Actions</p> </li> <li> <p>Action_Interactions</p> </li> </ul>"""
    schema_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The ARN of the associated schema.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The status of the dataset.</p> <p>A dataset can be in one of the following states:</p> <ul> <li> <p>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED</p> </li> <li> <p>DELETE PENDING > DELETE IN_PROGRESS</p> </li> </ul>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The creation date and time (in Unix time) of the dataset.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>A time stamp that shows when the dataset was updated.</p>"""
    latest_dataset_update: NotRequired[
        "capo_personalize.types.dataset_update_summary.DatasetUpdateSummary"
    ]
    """<p>Describes the latest update to the dataset.</p>"""
    tracking_id: NotRequired["capo_personalize.types.tracking_id.TrackingId"]
    """<p>The ID of the event tracker for an Action interactions dataset. You specify the tracker's ID in the <code>PutActionInteractions</code> API operation. Amazon Personalize uses it to direct new data to the Action interactions dataset in your dataset group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Dataset:
    out: Dataset = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("datasetArn") is not None:
        out["dataset_arn"] = data["datasetArn"]
    if data.get("datasetGroupArn") is not None:
        out["dataset_group_arn"] = data["datasetGroupArn"]
    if data.get("datasetType") is not None:
        out["dataset_type"] = data["datasetType"]
    if data.get("schemaArn") is not None:
        out["schema_arn"] = data["schemaArn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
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
    if data.get("latestDatasetUpdate") is not None:
        import capo_personalize.types.dataset_update_summary

        out["latest_dataset_update"] = (
            capo_personalize.types.dataset_update_summary._deserialize_aws_json_1_1(
                data["latestDatasetUpdate"]
            )
        )
    if data.get("trackingId") is not None:
        out["tracking_id"] = data["trackingId"]
    return out
