"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DeliverabilityTestReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.deliverability_test_status
    import capo_pinpoint_email.types.deliverability_test_subject
    import capo_pinpoint_email.types.email_address
    import capo_pinpoint_email.types.report_id
    import capo_pinpoint_email.types.report_name
    import capo_pinpoint_email.types.timestamp


class DeliverabilityTestReport(TypedDict, closed=True):
    report_id: NotRequired["capo_pinpoint_email.types.report_id.ReportId"]
    """<p>A unique string that identifies the predictive inbox placement test.</p>"""
    report_name: NotRequired["capo_pinpoint_email.types.report_name.ReportName"]
    """<p>A name that helps you identify a predictive inbox placement test report.</p>"""
    subject: NotRequired[
        "capo_pinpoint_email.types.deliverability_test_subject.DeliverabilityTestSubject"
    ]
    """<p>The subject line for an email that you submitted in a predictive inbox placement test.</p>"""
    from_email_address: NotRequired[
        "capo_pinpoint_email.types.email_address.EmailAddress"
    ]
    """<p>The sender address that you specified for the predictive inbox placement test.</p>"""
    create_date: NotRequired["capo_pinpoint_email.types.timestamp.Timestamp"]
    """<p>The date and time when the predictive inbox placement test was created, in Unix time format.</p>"""
    deliverability_test_status: NotRequired[
        "capo_pinpoint_email.types.deliverability_test_status.DeliverabilityTestStatus"
    ]
    """<p>The status of the predictive inbox placement test. If the status is <code>IN_PROGRESS</code>, then the predictive inbox placement test is currently running. Predictive inbox placement tests are usually complete within 24 hours of creating the test. If the status is <code>COMPLETE</code>, then the test is finished, and you can use the <code>GetDeliverabilityTestReport</code> to view the results of the test.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeliverabilityTestReport:
    out: DeliverabilityTestReport = {}  # type: ignore[typeddict-item]
    if data.get("ReportId") is not None:
        out["report_id"] = data["ReportId"]
    if data.get("ReportName") is not None:
        out["report_name"] = data["ReportName"]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("FromEmailAddress") is not None:
        out["from_email_address"] = data["FromEmailAddress"]
    if data.get("CreateDate") is not None:
        import capo_pinpoint_email.types.timestamp

        out["create_date"] = capo_pinpoint_email.types.timestamp._deserialize_json(
            data["CreateDate"]
        )
    if data.get("DeliverabilityTestStatus") is not None:
        import capo_pinpoint_email.types.deliverability_test_status

        out["deliverability_test_status"] = (
            capo_pinpoint_email.types.deliverability_test_status._deserialize_json(
                data["DeliverabilityTestStatus"]
            )
        )
    return out
