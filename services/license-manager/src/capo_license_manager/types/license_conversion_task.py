"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConversionTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.date_time
    import capo_license_manager.types.license_conversion_context
    import capo_license_manager.types.license_conversion_task_id
    import capo_license_manager.types.license_conversion_task_status
    import capo_license_manager.types.string


class LicenseConversionTask(TypedDict, closed=True):
    license_conversion_task_id: NotRequired[
        "capo_license_manager.types.license_conversion_task_id.LicenseConversionTaskId"
    ]
    """<p>The ID of the license type conversion task.</p>"""
    resource_arn: NotRequired["capo_license_manager.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the resource associated with the license type conversion task.</p>"""
    source_license_context: NotRequired[
        "capo_license_manager.types.license_conversion_context.LicenseConversionContext"
    ]
    """<p>Information about the license type this conversion task converted from.</p>"""
    destination_license_context: NotRequired[
        "capo_license_manager.types.license_conversion_context.LicenseConversionContext"
    ]
    """<p>Information about the license type this conversion task converted to.</p>"""
    status: NotRequired[
        "capo_license_manager.types.license_conversion_task_status.LicenseConversionTaskStatus"
    ]
    """<p>The status of the conversion task.</p>"""
    status_message: NotRequired["capo_license_manager.types.string.String"]
    """<p>The status message for the conversion task.</p>"""
    start_time: NotRequired["capo_license_manager.types.date_time.DateTime"]
    """<p>The time the conversion task was started at.</p>"""
    license_conversion_time: NotRequired[
        "capo_license_manager.types.date_time.DateTime"
    ]
    """<p>The time the usage operation value of the resource was changed.</p>"""
    end_time: NotRequired["capo_license_manager.types.date_time.DateTime"]
    """<p>The time the conversion task was completed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LicenseConversionTask:
    out: LicenseConversionTask = {}  # type: ignore[typeddict-item]
    if data.get("LicenseConversionTaskId") is not None:
        out["license_conversion_task_id"] = data["LicenseConversionTaskId"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("SourceLicenseContext") is not None:
        import capo_license_manager.types.license_conversion_context

        out["source_license_context"] = (
            capo_license_manager.types.license_conversion_context._deserialize_aws_json_1_1(
                data["SourceLicenseContext"]
            )
        )
    if data.get("DestinationLicenseContext") is not None:
        import capo_license_manager.types.license_conversion_context

        out["destination_license_context"] = (
            capo_license_manager.types.license_conversion_context._deserialize_aws_json_1_1(
                data["DestinationLicenseContext"]
            )
        )
    if data.get("Status") is not None:
        import capo_license_manager.types.license_conversion_task_status

        out["status"] = (
            capo_license_manager.types.license_conversion_task_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("StartTime") is not None:
        import capo_license_manager.types.date_time

        out["start_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["StartTime"]
            )
        )
    if data.get("LicenseConversionTime") is not None:
        import capo_license_manager.types.date_time

        out["license_conversion_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["LicenseConversionTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_license_manager.types.date_time

        out["end_time"] = (
            capo_license_manager.types.date_time._deserialize_aws_json_1_1(
                data["EndTime"]
            )
        )
    return out
