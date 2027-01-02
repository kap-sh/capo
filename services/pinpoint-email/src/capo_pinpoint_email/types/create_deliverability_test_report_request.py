"""Generated from Smithy shape ``com.amazonaws.pinpointemail#CreateDeliverabilityTestReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.email_address
    import capo_pinpoint_email.types.email_content
    import capo_pinpoint_email.types.report_name
    import capo_pinpoint_email.types.tag_list


class CreateDeliverabilityTestReportRequest(TypedDict, closed=True):
    report_name: NotRequired["capo_pinpoint_email.types.report_name.ReportName"]
    """<p>A unique name that helps you to identify the predictive inbox placement test when you retrieve the results.</p>"""
    from_email_address: "capo_pinpoint_email.types.email_address.EmailAddress"
    """<p>The email address that the predictive inbox placement test email was sent from.</p>"""
    content: "capo_pinpoint_email.types.email_content.EmailContent"
    """<p>The HTML body of the message that you sent when you performed the predictive inbox placement test.</p>"""
    tags: NotRequired["capo_pinpoint_email.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) that you want to associate with the predictive inbox placement test.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDeliverabilityTestReportRequest) -> dict:
    out: dict = {}
    if "report_name" in value:
        out["ReportName"] = value["report_name"]
    out["FromEmailAddress"] = value["from_email_address"]
    import capo_pinpoint_email.types.email_content

    out["Content"] = capo_pinpoint_email.types.email_content._serialize_json(
        value["content"]
    )
    if "tags" in value:
        import capo_pinpoint_email.types.tag_list

        out["Tags"] = capo_pinpoint_email.types.tag_list._serialize_json(value["tags"])
    return out
