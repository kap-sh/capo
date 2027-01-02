"""Generated from Smithy shape ``com.amazonaws.datapipeline#ValidatePipelineDefinitionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.boolean
    import capo_data_pipeline.types.validation_errors
    import capo_data_pipeline.types.validation_warnings


class ValidatePipelineDefinitionOutput(TypedDict, closed=True):
    validation_errors: NotRequired[
        "capo_data_pipeline.types.validation_errors.ValidationErrors"
    ]
    """<p>Any validation errors that were found.</p>"""
    validation_warnings: NotRequired[
        "capo_data_pipeline.types.validation_warnings.ValidationWarnings"
    ]
    """<p>Any validation warnings that were found.</p>"""
    errored: "capo_data_pipeline.types.boolean.boolean"
    """<p>Indicates whether there were validation errors.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ValidatePipelineDefinitionOutput:
    out: ValidatePipelineDefinitionOutput = {}  # type: ignore[typeddict-item]
    if data.get("validationErrors") is not None:
        import capo_data_pipeline.types.validation_errors

        out["validation_errors"] = (
            capo_data_pipeline.types.validation_errors._deserialize_aws_json_1_1(
                data["validationErrors"]
            )
        )
    if data.get("validationWarnings") is not None:
        import capo_data_pipeline.types.validation_warnings

        out["validation_warnings"] = (
            capo_data_pipeline.types.validation_warnings._deserialize_aws_json_1_1(
                data["validationWarnings"]
            )
        )
    if data.get("errored") is not None:
        out["errored"] = data["errored"]
    else:
        out["errored"] = False
    return out
