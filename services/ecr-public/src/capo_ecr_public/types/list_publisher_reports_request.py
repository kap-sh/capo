"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ListPublisherReportsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.max_results
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.publisher_report_granularity
    import capo_ecr_public.types.publisher_report_type


class ListPublisherReportsRequest(TypedDict, closed=True):
    report_type: NotRequired[
        "capo_ecr_public.types.publisher_report_type.PublisherReportType"
    ]
    """<p>The type of report to list. If you don't specify a type, reports of all types are listed. Valid values:</p> <ul> <li> <p> <code>SUMMARY</code>: The number of pulls and version checks for each image.</p> </li> <li> <p> <code>TRENDS</code>: The same counts for each image, broken down by the country, cloud provider, client, domain and company of the puller.</p> </li> </ul>"""
    granularity: NotRequired[
        "capo_ecr_public.types.publisher_report_granularity.PublisherReportGranularity"
    ]
    """<p>The time period that each report covers. If you don't specify a granularity, reports of all granularities are listed. Valid values:</p> <ul> <li> <p> <code>WEEKLY</code>: Each report covers one week, from Monday to Sunday.</p> </li> <li> <p> <code>MONTHLY</code>: Each report covers one calendar month.</p> </li> </ul>"""
    max_results: NotRequired["capo_ecr_public.types.max_results.MaxResults"]
    """<p>The maximum number of results that <code>ListPublisherReports</code> returns in paginated output. When you use this parameter, <code>ListPublisherReports</code> returns only <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. To see the remaining results, send another <code>ListPublisherReports</code> request with the returned <code>nextToken</code> value. You can specify a value between 1 and 1000. If you don't use this parameter, <code>ListPublisherReports</code> returns up to 100 results and a <code>nextToken</code> value, if applicable. A page can contain fewer than <code>maxResults</code> reports, so use <code>nextToken</code> to check for more.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value that's returned from a previous paginated <code>ListPublisherReports</code> request. Pagination continues from the end of the previous results. You must specify the same <code>reportType</code> and <code>granularity</code> values as the request that returned the token; otherwise, the request fails with <code>InvalidParameterException</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListPublisherReportsRequest) -> dict:
    out: dict = {}
    if "report_type" in value:
        import capo_ecr_public.types.publisher_report_type

        out["reportType"] = (
            capo_ecr_public.types.publisher_report_type.serialize_aws_json_1_1(
                value["report_type"]
            )
        )
    if "granularity" in value:
        import capo_ecr_public.types.publisher_report_granularity

        out["granularity"] = (
            capo_ecr_public.types.publisher_report_granularity.serialize_aws_json_1_1(
                value["granularity"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListPublisherReportsRequest:
    out: ListPublisherReportsRequest = {}  # type: ignore[typeddict-item]
    if data.get("reportType") is not None:
        import capo_ecr_public.types.publisher_report_type

        out["report_type"] = (
            capo_ecr_public.types.publisher_report_type.deserialize_aws_json_1_1(
                data["reportType"]
            )
        )
    if data.get("granularity") is not None:
        import capo_ecr_public.types.publisher_report_granularity

        out["granularity"] = (
            capo_ecr_public.types.publisher_report_granularity.deserialize_aws_json_1_1(
                data["granularity"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
