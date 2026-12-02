"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ListPublisherReportsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.next_token
    import capo_ecr_public.types.publisher_report_list


class ListPublisherReportsResponse(TypedDict, closed=True):
    reports: "capo_ecr_public.types.publisher_report_list.PublisherReportList"
    """<p>A list of publisher reports.</p>"""
    next_token: NotRequired["capo_ecr_public.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListPublisherReports</code> request. When the results of a <code>ListPublisherReports</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. If there are no more results to return, this value is <code>null</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListPublisherReportsResponse) -> dict:
    out: dict = {}
    import capo_ecr_public.types.publisher_report_list

    out["reports"] = capo_ecr_public.types.publisher_report_list.serialize_aws_json_1_1(
        value["reports"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListPublisherReportsResponse:
    out: ListPublisherReportsResponse = {}  # type: ignore[typeddict-item]
    if data.get("reports") is not None:
        import capo_ecr_public.types.publisher_report_list

        out["reports"] = (
            capo_ecr_public.types.publisher_report_list.deserialize_aws_json_1_1(
                data["reports"]
            )
        )
    else:
        out["reports"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
