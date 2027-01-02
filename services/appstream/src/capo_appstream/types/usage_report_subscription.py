"""Generated from Smithy shape ``com.amazonaws.appstream#UsageReportSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.last_report_generation_execution_errors
    import capo_appstream.types.string
    import capo_appstream.types.timestamp
    import capo_appstream.types.usage_report_schedule


class UsageReportSubscription(TypedDict, closed=True):
    s3_bucket_name: NotRequired["capo_appstream.types.string.String"]
    """<p>The Amazon S3 bucket where generated reports are stored.</p> <p>If you enabled on-instance session scripts and Amazon S3 logging for your session script configuration, WorkSpaces Applications created an S3 bucket to store the script output. The bucket is unique to your account and Region. When you enable usage reporting in this case, WorkSpaces Applications uses the same bucket to store your usage reports. If you haven't already enabled on-instance session scripts, when you enable usage reports, WorkSpaces Applications creates a new S3 bucket.</p>"""
    schedule: NotRequired[
        "capo_appstream.types.usage_report_schedule.UsageReportSchedule"
    ]
    """<p>The schedule for generating usage reports.</p>"""
    last_generated_report_date: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time when the last usage report was generated.</p>"""
    subscription_errors: NotRequired[
        "capo_appstream.types.last_report_generation_execution_errors.LastReportGenerationExecutionErrors"
    ]
    """<p>The errors that were returned if usage reports couldn't be generated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UsageReportSubscription:
    out: UsageReportSubscription = {}  # type: ignore[typeddict-item]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("Schedule") is not None:
        import capo_appstream.types.usage_report_schedule

        out["schedule"] = (
            capo_appstream.types.usage_report_schedule._deserialize_aws_json_1_1(
                data["Schedule"]
            )
        )
    if data.get("LastGeneratedReportDate") is not None:
        import capo_appstream.types.timestamp

        out["last_generated_report_date"] = (
            capo_appstream.types.timestamp._deserialize_aws_json_1_1(
                data["LastGeneratedReportDate"]
            )
        )
    if data.get("SubscriptionErrors") is not None:
        import capo_appstream.types.last_report_generation_execution_errors

        out["subscription_errors"] = (
            capo_appstream.types.last_report_generation_execution_errors._deserialize_aws_json_1_1(
                data["SubscriptionErrors"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UsageReportSubscription:
    out: UsageReportSubscription = {}  # type: ignore[typeddict-item]
    if data.get("S3BucketName") is not None:
        out["s3_bucket_name"] = data["S3BucketName"]
    if data.get("Schedule") is not None:
        import capo_appstream.types.usage_report_schedule

        out["schedule"] = capo_appstream.types.usage_report_schedule._deserialize_cbor(
            data["Schedule"]
        )
    if data.get("LastGeneratedReportDate") is not None:
        import capo_appstream.types.timestamp

        out["last_generated_report_date"] = (
            capo_appstream.types.timestamp._deserialize_cbor(
                data["LastGeneratedReportDate"]
            )
        )
    if data.get("SubscriptionErrors") is not None:
        import capo_appstream.types.last_report_generation_execution_errors

        out["subscription_errors"] = (
            capo_appstream.types.last_report_generation_execution_errors._deserialize_cbor(
                data["SubscriptionErrors"]
            )
        )
    return out
