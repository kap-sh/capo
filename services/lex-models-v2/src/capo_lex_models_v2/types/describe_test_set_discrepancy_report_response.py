"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeTestSetDiscrepancyReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.presigned_s3_url
    import capo_lex_models_v2.types.test_set_discrepancy_errors
    import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target
    import capo_lex_models_v2.types.test_set_discrepancy_report_status
    import capo_lex_models_v2.types.timestamp


class DescribeTestSetDiscrepancyReportResponse(TypedDict, closed=True):
    test_set_discrepancy_report_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test set discrepancy report to describe.</p>"""
    test_set_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The test set Id for the test set discrepancy report.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The time and date of creation for the test set discrepancy report.</p>"""
    target: NotRequired[
        "capo_lex_models_v2.types.test_set_discrepancy_report_resource_target.TestSetDiscrepancyReportResourceTarget"
    ]
    """<p>The target bot location for the test set discrepancy report.</p>"""
    test_set_discrepancy_report_status: NotRequired[
        "capo_lex_models_v2.types.test_set_discrepancy_report_status.TestSetDiscrepancyReportStatus"
    ]
    """<p>The status for the test set discrepancy report.</p>"""
    last_updated_data_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time of the last update for the test set discrepancy report.</p>"""
    test_set_discrepancy_top_errors: NotRequired[
        "capo_lex_models_v2.types.test_set_discrepancy_errors.TestSetDiscrepancyErrors"
    ]
    """<p>The top 200 error results from the test set discrepancy report.</p>"""
    test_set_discrepancy_raw_output_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>Pre-signed Amazon S3 URL to download the test set discrepancy report.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>The failure report for the test set discrepancy report generation action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeTestSetDiscrepancyReportResponse:
    out: DescribeTestSetDiscrepancyReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("testSetDiscrepancyReportId") is not None:
        out["test_set_discrepancy_report_id"] = data["testSetDiscrepancyReportId"]
    if data.get("testSetId") is not None:
        out["test_set_id"] = data["testSetId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("target") is not None:
        import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target

        out["target"] = (
            capo_lex_models_v2.types.test_set_discrepancy_report_resource_target._deserialize_json(
                data["target"]
            )
        )
    if data.get("testSetDiscrepancyReportStatus") is not None:
        import capo_lex_models_v2.types.test_set_discrepancy_report_status

        out["test_set_discrepancy_report_status"] = (
            capo_lex_models_v2.types.test_set_discrepancy_report_status._deserialize_json(
                data["testSetDiscrepancyReportStatus"]
            )
        )
    if data.get("lastUpdatedDataTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_data_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDataTime"]
            )
        )
    if data.get("testSetDiscrepancyTopErrors") is not None:
        import capo_lex_models_v2.types.test_set_discrepancy_errors

        out["test_set_discrepancy_top_errors"] = (
            capo_lex_models_v2.types.test_set_discrepancy_errors._deserialize_json(
                data["testSetDiscrepancyTopErrors"]
            )
        )
    if data.get("testSetDiscrepancyRawOutputUrl") is not None:
        out["test_set_discrepancy_raw_output_url"] = data[
            "testSetDiscrepancyRawOutputUrl"
        ]
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    return out
