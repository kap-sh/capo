"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#CreateScheduledReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.client_token
    import capo_bcm_dashboards.types.resource_tag_list
    import capo_bcm_dashboards.types.scheduled_report_input


class CreateScheduledReportRequest(TypedDict, closed=True):
    scheduled_report: (
        "capo_bcm_dashboards.types.scheduled_report_input.ScheduledReportInput"
    )
    """<p>The configuration for the scheduled report, including the dashboard to report on, the schedule, and the execution role that the service will use to generate the dashboard snapshot.</p>"""
    resource_tags: NotRequired[
        "capo_bcm_dashboards.types.resource_tag_list.ResourceTagList"
    ]
    """<p>The tags to apply to the scheduled report resource for organization and management.</p>"""
    client_token: NotRequired["capo_bcm_dashboards.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateScheduledReportRequest) -> dict:
    out: dict = {}
    import capo_bcm_dashboards.types.scheduled_report_input

    out["scheduledReport"] = (
        capo_bcm_dashboards.types.scheduled_report_input._serialize_aws_json_1_0(
            value["scheduled_report"]
        )
    )
    if "resource_tags" in value:
        import capo_bcm_dashboards.types.resource_tag_list

        out["resourceTags"] = (
            capo_bcm_dashboards.types.resource_tag_list._serialize_aws_json_1_0(
                value["resource_tags"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
