"""Generated from Smithy shape ``com.amazonaws.glue#DeleteRegistryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.registry_status
    import capo_glue.types.schema_registry_name_string


class DeleteRegistryResponse(TypedDict, closed=True):
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the registry being deleted.</p>"""
    registry_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the registry being deleted.</p>"""
    status: NotRequired["capo_glue.types.registry_status.RegistryStatus"]
    """<p>The status of the registry. A successful operation will return the <code>Deleting</code> status.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteRegistryResponse:
    out: DeleteRegistryResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("RegistryArn") is not None:
        out["registry_arn"] = data["RegistryArn"]
    if data.get("Status") is not None:
        import capo_glue.types.registry_status

        out["status"] = capo_glue.types.registry_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out
