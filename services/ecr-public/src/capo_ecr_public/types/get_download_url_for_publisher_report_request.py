"""Generated from Smithy shape ``com.amazonaws.ecrpublic#GetDownloadUrlForPublisherReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.publisher_report_id


class GetDownloadUrlForPublisherReportRequest(TypedDict, closed=True):
    report_id: "capo_ecr_public.types.publisher_report_id.PublisherReportId"
    """<p>The ID of the publisher report to download.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDownloadUrlForPublisherReportRequest) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDownloadUrlForPublisherReportRequest:
    out: GetDownloadUrlForPublisherReportRequest = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    else:
        out["report_id"] = ""
    return out
