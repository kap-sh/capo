"""Generated from Smithy shape ``com.amazonaws.glue#CreateIntegrationResourcePropertyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.integration_tags_list
    import capo_glue.types.source_processing_properties
    import capo_glue.types.string512
    import capo_glue.types.target_processing_properties


class CreateIntegrationResourcePropertyRequest(TypedDict, closed=True):
    resource_arn: "capo_glue.types.string512.String512"
    """<p>The connection ARN of the source, or the database ARN of the target.</p>"""
    source_processing_properties: NotRequired[
        "capo_glue.types.source_processing_properties.SourceProcessingProperties"
    ]
    """<p>The resource properties associated with the integration source.</p>"""
    target_processing_properties: NotRequired[
        "capo_glue.types.target_processing_properties.TargetProcessingProperties"
    ]
    """<p>The resource properties associated with the integration target.</p>"""
    tags: NotRequired["capo_glue.types.integration_tags_list.IntegrationTagsList"]
    """<p>Metadata assigned to the resource consisting of a list of key-value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateIntegrationResourcePropertyRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    if "source_processing_properties" in value:
        import capo_glue.types.source_processing_properties

        out["SourceProcessingProperties"] = (
            capo_glue.types.source_processing_properties._serialize_aws_json_1_1(
                value["source_processing_properties"]
            )
        )
    if "target_processing_properties" in value:
        import capo_glue.types.target_processing_properties

        out["TargetProcessingProperties"] = (
            capo_glue.types.target_processing_properties._serialize_aws_json_1_1(
                value["target_processing_properties"]
            )
        )
    if "tags" in value:
        import capo_glue.types.integration_tags_list

        out["Tags"] = capo_glue.types.integration_tags_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
