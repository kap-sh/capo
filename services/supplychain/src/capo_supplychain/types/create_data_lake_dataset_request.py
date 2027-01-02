"""Generated from Smithy shape ``com.amazonaws.supplychain#CreateDataLakeDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_lake_dataset_description
    import capo_supplychain.types.data_lake_dataset_name
    import capo_supplychain.types.data_lake_dataset_partition_spec
    import capo_supplychain.types.data_lake_dataset_schema
    import capo_supplychain.types.data_lake_namespace_name
    import capo_supplychain.types.tag_map
    import capo_supplychain.types.uuid


class CreateDataLakeDatasetRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The Amazon Web Services Supply Chain instance identifier.</p>"""
    namespace: "capo_supplychain.types.data_lake_namespace_name.DataLakeNamespaceName"
    """<p>The namespace of the dataset, besides the custom defined namespace, every instance comes with below pre-defined namespaces:</p> <ul> <li> <p> <b>asc</b> - For information on the Amazon Web Services Supply Chain supported datasets see <a href="https://docs.aws.amazon.com/aws-supply-chain/latest/userguide/data-model-asc.html">https://docs.aws.amazon.com/aws-supply-chain/latest/userguide/data-model-asc.html</a>.</p> </li> <li> <p> <b>default</b> - For datasets with custom user-defined schemas.</p> </li> </ul>"""
    name: "capo_supplychain.types.data_lake_dataset_name.DataLakeDatasetName"
    """<p>The name of the dataset. For <b>asc</b> name space, the name must be one of the supported data entities under <a href="https://docs.aws.amazon.com/aws-supply-chain/latest/userguide/data-model-asc.html">https://docs.aws.amazon.com/aws-supply-chain/latest/userguide/data-model-asc.html</a>.</p>"""
    schema: NotRequired[
        "capo_supplychain.types.data_lake_dataset_schema.DataLakeDatasetSchema"
    ]
    """<p>The custom schema of the data lake dataset and required for dataset in <b>default</b> and custom namespaces.</p>"""
    description: NotRequired[
        "capo_supplychain.types.data_lake_dataset_description.DataLakeDatasetDescription"
    ]
    """<p>The description of the dataset.</p>"""
    partition_spec: NotRequired[
        "capo_supplychain.types.data_lake_dataset_partition_spec.DataLakeDatasetPartitionSpec"
    ]
    """<p>The partition specification of the dataset. Partitioning can effectively improve the dataset query performance by reducing the amount of data scanned during query execution. But partitioning or not will affect how data get ingested by data ingestion methods, such as SendDataIntegrationEvent's dataset UPSERT will upsert records within partition (instead of within whole dataset). For more details, refer to those data ingestion documentations.</p>"""
    tags: NotRequired["capo_supplychain.types.tag_map.TagMap"]
    """<p>The tags of the dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDataLakeDatasetRequest) -> dict:
    out: dict = {}
    if "schema" in value:
        import capo_supplychain.types.data_lake_dataset_schema

        out["schema"] = capo_supplychain.types.data_lake_dataset_schema._serialize_json(
            value["schema"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "partition_spec" in value:
        import capo_supplychain.types.data_lake_dataset_partition_spec

        out["partitionSpec"] = (
            capo_supplychain.types.data_lake_dataset_partition_spec._serialize_json(
                value["partition_spec"]
            )
        )
    if "tags" in value:
        import capo_supplychain.types.tag_map

        out["tags"] = capo_supplychain.types.tag_map._serialize_json(value["tags"])
    return out
