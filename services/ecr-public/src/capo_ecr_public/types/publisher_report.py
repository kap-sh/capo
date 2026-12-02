"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PublisherReport``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ecr_public.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ecr_public.types.creation_timestamp
    import capo_ecr_public.types.publisher_report_granularity
    import capo_ecr_public.types.publisher_report_id
    import capo_ecr_public.types.publisher_report_period
    import capo_ecr_public.types.publisher_report_size_in_bytes
    import capo_ecr_public.types.publisher_report_type


class PublisherReport(TypedDict, closed=True):
    report_id: "capo_ecr_public.types.publisher_report_id.PublisherReportId"
    """<p>The ID of the report. Use this ID with <code>GetDownloadUrlForPublisherReport</code> to download the report.</p>"""
    report_type: "capo_ecr_public.types.publisher_report_type.PublisherReportType"
    """<p>The type of the report. Valid values:</p> <ul> <li> <p> <code>SUMMARY</code>: The number of pulls and version checks for each image.</p> </li> <li> <p> <code>TRENDS</code>: The same counts for each image, broken down by the country, cloud provider, client, domain and company of the puller.</p> </li> </ul>"""
    granularity: (
        "capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity"
    )
    """<p>The time period that the report covers. Valid values:</p> <ul> <li> <p> <code>WEEKLY</code>: Each report covers one week, from Monday to Sunday.</p> </li> <li> <p> <code>MONTHLY</code>: Each report covers one calendar month.</p> </li> </ul>"""
    period: "capo_ecr_public.types.publisher_report_period.PublisherReportPeriod"
    """<p>The first and last dates of the time period that the report covers.</p>"""
    size_in_bytes: "capo_ecr_public.types.publisher_report_size_in_bytes.PublisherReportSizeInBytes"
    """<p>The size of the compressed report file, in bytes.</p>"""
    created_at: "capo_ecr_public.types.creation_timestamp.CreationTimestamp"
    """<p>The date and time that the report was created.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PublisherReport) -> dict:
    out: dict = {}
    out["reportId"] = value["report_id"]
    import capo_ecr_public.types.publisher_report_type

    out["reportType"] = (
        capo_ecr_public.types.publisher_report_type.serialize_aws_json_1_1(
            value["report_type"]
        )
    )
    import capo_ecr_public.types.publisher_report_granularity

    out["granularity"] = (
        capo_ecr_public.types.publisher_report_granularity.serialize_aws_json_1_1(
            value["granularity"]
        )
    )
    import capo_ecr_public.types.publisher_report_period

    out["period"] = (
        capo_ecr_public.types.publisher_report_period.serialize_aws_json_1_1(
            value["period"]
        )
    )
    out["sizeInBytes"] = value["size_in_bytes"]
    import capo_ecr_public.types.creation_timestamp

    out["createdAt"] = capo_ecr_public.types.creation_timestamp.serialize_aws_json_1_1(
        value["created_at"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> PublisherReport:
    out: PublisherReport = {}  # type: ignore[typeddict-item]
    if data.get("reportId") is not None:
        out["report_id"] = data["reportId"]
    else:
        out["report_id"] = ""
    if data.get("reportType") is not None:
        import capo_ecr_public.types.publisher_report_type

        out["report_type"] = (
            capo_ecr_public.types.publisher_report_type.deserialize_aws_json_1_1(
                data["reportType"]
            )
        )
    else:
        import typing

        out["report_type"] = typing.cast(
            "capo_ecr_public.types.publisher_report_type.PublisherReportType", ""
        )
    if data.get("granularity") is not None:
        import capo_ecr_public.types.publisher_report_granularity

        out["granularity"] = (
            capo_ecr_public.types.publisher_report_granularity.deserialize_aws_json_1_1(
                data["granularity"]
            )
        )
    else:
        import typing

        out["granularity"] = typing.cast(
            "capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity",
            "",
        )
    if data.get("period") is not None:
        import capo_ecr_public.types.publisher_report_period

        out["period"] = (
            capo_ecr_public.types.publisher_report_period.deserialize_aws_json_1_1(
                data["period"]
            )
        )
    else:
        raise DeserializationError("PublisherReport.period required")
    if data.get("sizeInBytes") is not None:
        out["size_in_bytes"] = data["sizeInBytes"]
    else:
        out["size_in_bytes"] = 0
    if data.get("createdAt") is not None:
        import capo_ecr_public.types.creation_timestamp

        out["created_at"] = (
            capo_ecr_public.types.creation_timestamp.deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
