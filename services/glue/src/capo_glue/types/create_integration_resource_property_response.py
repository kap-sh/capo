"""Generated from Smithy shape ``com.amazonaws.glue#CreateIntegrationResourcePropertyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.source_processing_properties
    import capo_glue.types.string512
    import capo_glue.types.target_processing_properties


class CreateIntegrationResourcePropertyResponse(TypedDict, closed=True):
    resource_arn: "capo_glue.types.string512.String512"
    """<p>The connection ARN of the source, or the database ARN of the target.</p>"""
    resource_property_arn: NotRequired["capo_glue.types.string512.String512"]
    """<p>The resource ARN created through this create API. The format is something like arn:aws:glue:<region>:<account_id>:integrationresourceproperty/*</p>"""
    source_processing_properties: NotRequired[
        "capo_glue.types.source_processing_properties.SourceProcessingProperties"
    ]
    """<p>The resource properties associated with the integration source.</p>"""
    target_processing_properties: NotRequired[
        "capo_glue.types.target_processing_properties.TargetProcessingProperties"
    ]
    """<p>The resource properties associated with the integration target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateIntegrationResourcePropertyResponse:
    out: CreateIntegrationResourcePropertyResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("ResourcePropertyArn") is not None:
        out["resource_property_arn"] = data["ResourcePropertyArn"]
    if data.get("SourceProcessingProperties") is not None:
        import capo_glue.types.source_processing_properties

        out["source_processing_properties"] = (
            capo_glue.types.source_processing_properties._deserialize_aws_json_1_1(
                data["SourceProcessingProperties"]
            )
        )
    if data.get("TargetProcessingProperties") is not None:
        import capo_glue.types.target_processing_properties

        out["target_processing_properties"] = (
            capo_glue.types.target_processing_properties._deserialize_aws_json_1_1(
                data["TargetProcessingProperties"]
            )
        )
    return out
