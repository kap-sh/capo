"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PublisherReportPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.publisher_report_date


class PublisherReportPeriod(TypedDict, closed=True):
    start_date: "capo_ecr_public.types.publisher_report_date.PublisherReportDate"
    """<p>The first date of the period, in UTC, in the format <code>YYYY-MM-DD</code>. For example, <code>2026-10-01</code>.</p>"""
    end_date: "capo_ecr_public.types.publisher_report_date.PublisherReportDate"
    """<p>The last date of the period, in UTC, in the format <code>YYYY-MM-DD</code>. For example, <code>2026-10-31</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PublisherReportPeriod) -> dict:
    out: dict = {}
    out["startDate"] = value["start_date"]
    out["endDate"] = value["end_date"]
    return out


def deserialize_aws_json_1_1(data: dict) -> PublisherReportPeriod:
    out: PublisherReportPeriod = {}  # type: ignore[typeddict-item]
    if data.get("startDate") is not None:
        out["start_date"] = data["startDate"]
    else:
        out["start_date"] = ""
    if data.get("endDate") is not None:
        out["end_date"] = data["endDate"]
    else:
        out["end_date"] = ""
    return out
