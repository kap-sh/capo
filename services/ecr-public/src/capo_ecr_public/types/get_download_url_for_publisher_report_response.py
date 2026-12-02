"""Generated from Smithy shape ``com.amazonaws.ecrpublic#GetDownloadUrlForPublisherReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.publisher_report_id
    import capo_ecr_public.types.url


class GetDownloadUrlForPublisherReportResponse(TypedDict, closed=True):
    report_id: "capo_ecr_public.types.publisher_report_id.PublisherReportId"
    """<p>The ID of the publisher report.</p>"""
    download_url: "capo_ecr_public.types.url.Url"
    """<p>The URL that you can use to download the publisher report. The URL is valid for up to one hour and can expire sooner. If the download fails, call <code>GetDownloadUrlForPublisherReport</code> again.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDownloadUrlForPublisherReportResponse) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    out["downloadUrl"] = value["download_url"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDownloadUrlForPublisherReportResponse:
    out: GetDownloadUrlForPublisherReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    else:
        out["report_id"] = ""
    if data.get("downloadUrl") is not None:
        out["download_url"] = data["downloadUrl"]
    else:
        out["download_url"] = ""
    return out
