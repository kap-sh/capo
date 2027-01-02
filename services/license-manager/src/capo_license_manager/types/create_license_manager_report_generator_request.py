"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateLicenseManagerReportGeneratorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.client_request_token
    import capo_license_manager.types.report_context
    import capo_license_manager.types.report_frequency
    import capo_license_manager.types.report_generator_name
    import capo_license_manager.types.report_type_list
    import capo_license_manager.types.string
    import capo_license_manager.types.tag_list


class CreateLicenseManagerReportGeneratorRequest(TypedDict, closed=True):
    report_generator_name: (
        "capo_license_manager.types.report_generator_name.ReportGeneratorName"
    )
    """<p>Name of the report generator.</p>"""
    type: "capo_license_manager.types.report_type_list.ReportTypeList"
    """<p>Type of reports to generate. The following report types an be generated:</p> <ul> <li> <p>License configuration report - Reports the number and details of consumed licenses for a license configuration.</p> </li> <li> <p>Resource report - Reports the tracked licenses and resource consumption for a license configuration.</p> </li> </ul>"""
    report_context: "capo_license_manager.types.report_context.ReportContext"
    """<p>Defines the type of license configuration the report generator tracks.</p>"""
    report_frequency: "capo_license_manager.types.report_frequency.ReportFrequency"
    """<p>Frequency by which reports are generated. Reports can be generated daily, monthly, or weekly.</p>"""
    client_token: "capo_license_manager.types.client_request_token.ClientRequestToken"
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    description: NotRequired["capo_license_manager.types.string.String"]
    """<p>Description of the report generator.</p>"""
    tags: NotRequired["capo_license_manager.types.tag_list.TagList"]
    """<p>Tags to add to the report generator.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateLicenseManagerReportGeneratorRequest) -> dict:
    out: dict = {}
    out["ReportGeneratorName"] = value["report_generator_name"]
    import capo_license_manager.types.report_type_list

    out["Type"] = capo_license_manager.types.report_type_list._serialize_aws_json_1_1(
        value["type"]
    )
    import capo_license_manager.types.report_context

    out["ReportContext"] = (
        capo_license_manager.types.report_context._serialize_aws_json_1_1(
            value["report_context"]
        )
    )
    import capo_license_manager.types.report_frequency

    out["ReportFrequency"] = (
        capo_license_manager.types.report_frequency._serialize_aws_json_1_1(
            value["report_frequency"]
        )
    )
    out["ClientToken"] = value["client_token"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_license_manager.types.tag_list

        out["Tags"] = capo_license_manager.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
