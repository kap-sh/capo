"""Generated from Smithy shape ``com.amazonaws.ecrpublic#GetDownloadUrlForPublisherReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.publisher_report_id


class GetDownloadUrlForPublisherReportRequest(TypedDict, closed=True):
    report_id: "capo_ecr_public.types.publisher_report_id.PublisherReportId"
    """<p>The ID of the publisher report to download.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDownloadUrlForPublisherReportRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    return out
