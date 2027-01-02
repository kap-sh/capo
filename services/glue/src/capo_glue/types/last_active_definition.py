"""Generated from Smithy shape ``com.amazonaws.glue#LastActiveDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_parameter_spec
    import capo_glue.types.generic512_char_string
    import capo_glue.types.generic_string
    import capo_glue.types.timestamp_value


class LastActiveDefinition(TypedDict, closed=True):
    description: NotRequired[
        "capo_glue.types.generic512_char_string.Generic512CharString"
    ]
    """<p>The description of the blueprint.</p>"""
    last_modified_on: NotRequired["capo_glue.types.timestamp_value.TimestampValue"]
    """<p>The date and time the blueprint was last modified.</p>"""
    parameter_spec: NotRequired[
        "capo_glue.types.blueprint_parameter_spec.BlueprintParameterSpec"
    ]
    """<p>A JSON string specifying the parameters for the blueprint.</p>"""
    blueprint_location: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>Specifies a path in Amazon S3 where the blueprint is published by the Glue developer.</p>"""
    blueprint_service_location: NotRequired[
        "capo_glue.types.generic_string.GenericString"
    ]
    """<p>Specifies a path in Amazon S3 where the blueprint is copied when you create or update the blueprint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LastActiveDefinition:
    out: LastActiveDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LastModifiedOn") is not None:
        import capo_glue.types.timestamp_value

        out["last_modified_on"] = (
            capo_glue.types.timestamp_value._deserialize_aws_json_1_1(
                data["LastModifiedOn"]
            )
        )
    if data.get("ParameterSpec") is not None:
        out["parameter_spec"] = data["ParameterSpec"]
    if data.get("BlueprintLocation") is not None:
        out["blueprint_location"] = data["BlueprintLocation"]
    if data.get("BlueprintServiceLocation") is not None:
        out["blueprint_service_location"] = data["BlueprintServiceLocation"]
    return out
