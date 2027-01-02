"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateReportConfigurationOutputs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.report_configuration_s3_output


class ExperimentTemplateReportConfigurationOutputs(TypedDict, closed=True):
    s3_configuration: NotRequired[
        "capo_fis.types.report_configuration_s3_output.ReportConfigurationS3Output"
    ]
    """<p>The S3 destination for the experiment report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateReportConfigurationOutputs:
    out: ExperimentTemplateReportConfigurationOutputs = {}  # type: ignore[typeddict-item]
    if data.get("s3Configuration") is not None:
        import capo_fis.types.report_configuration_s3_output

        out["s3_configuration"] = (
            capo_fis.types.report_configuration_s3_output._deserialize_json(
                data["s3Configuration"]
            )
        )
    return out
