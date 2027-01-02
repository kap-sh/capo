"""Generated from Smithy shape ``com.amazonaws.licensemanager#ReportGenerator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.report_context
    import capo_license_manager.types.report_frequency
    import capo_license_manager.types.report_type_list
    import capo_license_manager.types.s3_location
    import capo_license_manager.types.string
    import capo_license_manager.types.tag_list


class ReportGenerator(TypedDict, closed=True):
    report_generator_name: NotRequired["capo_license_manager.types.string.String"]
    """<p>Name of the report generator.</p>"""
    report_type: NotRequired[
        "capo_license_manager.types.report_type_list.ReportTypeList"
    ]
    """<p>Type of reports that are generated.</p>"""
    report_context: NotRequired[
        "capo_license_manager.types.report_context.ReportContext"
    ]
    """<p>License configuration type for this generator.</p>"""
    report_frequency: NotRequired[
        "capo_license_manager.types.report_frequency.ReportFrequency"
    ]
    """<p>Details about how frequently reports are generated.</p>"""
    license_manager_report_generator_arn: NotRequired[
        "capo_license_manager.types.string.String"
    ]
    """<p>Amazon Resource Name (ARN) of the report generator.</p>"""
    last_run_status: NotRequired["capo_license_manager.types.string.String"]
    """<p>Status of the last report generation attempt.</p>"""
    last_run_failure_reason: NotRequired["capo_license_manager.types.string.String"]
    """<p>Failure message for the last report generation attempt.</p>"""
    last_report_generation_time: NotRequired["capo_license_manager.types.string.String"]
    """<p>Time the last report was generated at.</p>"""
    report_creator_account: NotRequired["capo_license_manager.types.string.String"]
    """<p>The Amazon Web Services account ID used to create the report generator.</p>"""
    description: NotRequired["capo_license_manager.types.string.String"]
    """<p>Description of the report generator.</p>"""
    s3_location: NotRequired["capo_license_manager.types.s3_location.S3Location"]
    """<p>Details of the S3 bucket that report generator reports are published to.</p>"""
    create_time: NotRequired["capo_license_manager.types.string.String"]
    """<p>Time the report was created.</p>"""
    tags: NotRequired["capo_license_manager.types.tag_list.TagList"]
    """<p>Tags associated with the report generator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReportGenerator:
    out: ReportGenerator = {}  # type: ignore[typeddict-item]
    if data.get("ReportGeneratorName") is not None:
        out["report_generator_name"] = data["ReportGeneratorName"]
    if data.get("ReportType") is not None:
        import capo_license_manager.types.report_type_list

        out["report_type"] = (
            capo_license_manager.types.report_type_list._deserialize_aws_json_1_1(
                data["ReportType"]
            )
        )
    if data.get("ReportContext") is not None:
        import capo_license_manager.types.report_context

        out["report_context"] = (
            capo_license_manager.types.report_context._deserialize_aws_json_1_1(
                data["ReportContext"]
            )
        )
    if data.get("ReportFrequency") is not None:
        import capo_license_manager.types.report_frequency

        out["report_frequency"] = (
            capo_license_manager.types.report_frequency._deserialize_aws_json_1_1(
                data["ReportFrequency"]
            )
        )
    if data.get("LicenseManagerReportGeneratorArn") is not None:
        out["license_manager_report_generator_arn"] = data[
            "LicenseManagerReportGeneratorArn"
        ]
    if data.get("LastRunStatus") is not None:
        out["last_run_status"] = data["LastRunStatus"]
    if data.get("LastRunFailureReason") is not None:
        out["last_run_failure_reason"] = data["LastRunFailureReason"]
    if data.get("LastReportGenerationTime") is not None:
        out["last_report_generation_time"] = data["LastReportGenerationTime"]
    if data.get("ReportCreatorAccount") is not None:
        out["report_creator_account"] = data["ReportCreatorAccount"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("S3Location") is not None:
        import capo_license_manager.types.s3_location

        out["s3_location"] = (
            capo_license_manager.types.s3_location._deserialize_aws_json_1_1(
                data["S3Location"]
            )
        )
    if data.get("CreateTime") is not None:
        out["create_time"] = data["CreateTime"]
    if data.get("Tags") is not None:
        import capo_license_manager.types.tag_list

        out["tags"] = capo_license_manager.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
