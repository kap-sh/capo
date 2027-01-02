"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetDatasetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.alias_string
    import capo_finspace_data.types.dataset_arn
    import capo_finspace_data.types.dataset_description
    import capo_finspace_data.types.dataset_id
    import capo_finspace_data.types.dataset_kind
    import capo_finspace_data.types.dataset_status
    import capo_finspace_data.types.dataset_title
    import capo_finspace_data.types.schema_union
    import capo_finspace_data.types.timestamp_epoch


class GetDatasetResponse(TypedDict, closed=True):
    dataset_id: NotRequired["capo_finspace_data.types.dataset_id.DatasetId"]
    """<p>The unique identifier for a Dataset.</p>"""
    dataset_arn: NotRequired["capo_finspace_data.types.dataset_arn.DatasetArn"]
    """<p>The ARN identifier of the Dataset.</p>"""
    dataset_title: NotRequired["capo_finspace_data.types.dataset_title.DatasetTitle"]
    """<p>Display title for a Dataset.</p>"""
    kind: NotRequired["capo_finspace_data.types.dataset_kind.DatasetKind"]
    """<p>The format in which Dataset data is structured.</p> <ul> <li> <p> <code>TABULAR</code> – Data is structured in a tabular format.</p> </li> <li> <p> <code>NON_TABULAR</code> – Data is structured in a non-tabular format.</p> </li> </ul>"""
    dataset_description: NotRequired[
        "capo_finspace_data.types.dataset_description.DatasetDescription"
    ]
    """<p>A description of the Dataset.</p>"""
    create_time: "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    """<p>The timestamp at which the Dataset was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_time: "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    """<p>The last time that the Dataset was modified. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    schema_definition: NotRequired["capo_finspace_data.types.schema_union.SchemaUnion"]
    """<p>Definition for a schema on a tabular Dataset.</p>"""
    alias: NotRequired["capo_finspace_data.types.alias_string.AliasString"]
    """<p>The unique resource identifier for a Dataset.</p>"""
    status: NotRequired["capo_finspace_data.types.dataset_status.DatasetStatus"]
    """<p>Status of the Dataset creation.</p> <ul> <li> <p> <code>PENDING</code> – Dataset is pending creation.</p> </li> <li> <p> <code>FAILED</code> – Dataset creation has failed.</p> </li> <li> <p> <code>SUCCESS</code> – Dataset creation has succeeded.</p> </li> <li> <p> <code>RUNNING</code> – Dataset creation is running.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDatasetResponse:
    out: GetDatasetResponse = {}  # type: ignore[typeddict-item]
    if data.get("datasetId") is not None:
        out["dataset_id"] = data["datasetId"]
    if data.get("datasetArn") is not None:
        out["dataset_arn"] = data["datasetArn"]
    if data.get("datasetTitle") is not None:
        out["dataset_title"] = data["datasetTitle"]
    if data.get("kind") is not None:
        import capo_finspace_data.types.dataset_kind

        out["kind"] = capo_finspace_data.types.dataset_kind._deserialize_json(
            data["kind"]
        )
    if data.get("datasetDescription") is not None:
        out["dataset_description"] = data["datasetDescription"]
    if data.get("createTime") is not None:
        out["create_time"] = data["createTime"]
    else:
        out["create_time"] = 0
    if data.get("lastModifiedTime") is not None:
        out["last_modified_time"] = data["lastModifiedTime"]
    else:
        out["last_modified_time"] = 0
    if data.get("schemaDefinition") is not None:
        import capo_finspace_data.types.schema_union

        out["schema_definition"] = (
            capo_finspace_data.types.schema_union._deserialize_json(
                data["schemaDefinition"]
            )
        )
    if data.get("alias") is not None:
        out["alias"] = data["alias"]
    if data.get("status") is not None:
        import capo_finspace_data.types.dataset_status

        out["status"] = capo_finspace_data.types.dataset_status._deserialize_json(
            data["status"]
        )
    return out
