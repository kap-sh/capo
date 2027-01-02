"""Generated from Smithy shape ``com.amazonaws.sagemaker#ResourceCatalog``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.resource_catalog_arn
    import capo_sagemaker.types.resource_catalog_description
    import capo_sagemaker.types.resource_catalog_name
    import capo_sagemaker.types.timestamp


class ResourceCatalog(TypedDict, closed=True):
    resource_catalog_arn: NotRequired[
        "capo_sagemaker.types.resource_catalog_arn.ResourceCatalogArn"
    ]
    """<p> The Amazon Resource Name (ARN) of the <code>ResourceCatalog</code>. </p>"""
    resource_catalog_name: NotRequired[
        "capo_sagemaker.types.resource_catalog_name.ResourceCatalogName"
    ]
    """<p> The name of the <code>ResourceCatalog</code>. </p>"""
    description: NotRequired[
        "capo_sagemaker.types.resource_catalog_description.ResourceCatalogDescription"
    ]
    """<p> A free form description of the <code>ResourceCatalog</code>. </p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p> The time the <code>ResourceCatalog</code> was created. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceCatalog:
    out: ResourceCatalog = {}  # type: ignore[typeddict-item]
    if data.get("ResourceCatalogArn") is not None:
        out["resource_catalog_arn"] = data["ResourceCatalogArn"]
    if data.get("ResourceCatalogName") is not None:
        out["resource_catalog_name"] = data["ResourceCatalogName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
