"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateReportConfigurationOutputsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_s3_output_input


class ExperimentTemplateReportConfigurationOutputsInput(TypedDict, closed=True):
    s3_configuration: NotRequired[
        "capo_fis.types.report_configuration_s3_output_input.ReportConfigurationS3OutputInput"
    ]
    """<p>The S3 destination for the experiment report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExperimentTemplateReportConfigurationOutputsInput) -> dict:
    out: dict = {}
    if "s3_configuration" in value:
        import capo_fis.types.report_configuration_s3_output_input

        out["s3Configuration"] = (
            capo_fis.types.report_configuration_s3_output_input._serialize_json(
                value["s3_configuration"]
            )
        )
    return out
