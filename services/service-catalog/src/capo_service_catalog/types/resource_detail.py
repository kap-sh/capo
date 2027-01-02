"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ResourceDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.resource_detail_arn
    import capo_service_catalog.types.resource_detail_created_time
    import capo_service_catalog.types.resource_detail_description
    import capo_service_catalog.types.resource_detail_id
    import capo_service_catalog.types.resource_detail_name


class ResourceDetail(TypedDict, closed=True):
    id: NotRequired["capo_service_catalog.types.resource_detail_id.ResourceDetailId"]
    """<p>The identifier of the resource.</p>"""
    arn: NotRequired["capo_service_catalog.types.resource_detail_arn.ResourceDetailARN"]
    """<p>The ARN of the resource.</p>"""
    name: NotRequired[
        "capo_service_catalog.types.resource_detail_name.ResourceDetailName"
    ]
    """<p>The name of the resource.</p>"""
    description: NotRequired[
        "capo_service_catalog.types.resource_detail_description.ResourceDetailDescription"
    ]
    """<p>The description of the resource.</p>"""
    created_time: NotRequired[
        "capo_service_catalog.types.resource_detail_created_time.ResourceDetailCreatedTime"
    ]
    """<p>The creation time of the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceDetail:
    out: ResourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedTime") is not None:
        import capo_service_catalog.types.resource_detail_created_time

        out["created_time"] = (
            capo_service_catalog.types.resource_detail_created_time._deserialize_aws_json_1_1(
                data["CreatedTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceDetail:
    out: ResourceDetail = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedTime") is not None:
        import capo_service_catalog.types.resource_detail_created_time

        out["created_time"] = (
            capo_service_catalog.types.resource_detail_created_time._deserialize_cbor(
                data["CreatedTime"]
            )
        )
    return out
