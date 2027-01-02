"""Generated from Smithy shape ``com.amazonaws.glue#ManagedCrawlerDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.crawler_provisioning_status
    import capo_glue.types.error_detail
    import capo_glue.types.resource_arn_string


class ManagedCrawlerDetails(TypedDict, closed=True):
    crawler_arn: NotRequired["capo_glue.types.resource_arn_string.ResourceArnString"]
    """<p>The ARN of the managed crawler.</p>"""
    status: "capo_glue.types.crawler_provisioning_status.CrawlerProvisioningStatus"
    """<p>The provisioning status of the managed crawler: <code>PROVISIONING</code>, <code>PROVISIONED</code>, or <code>FAILED</code>.</p>"""
    error: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>The error that occurred when provisioning the managed crawler failed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedCrawlerDetails) -> dict:
    out: dict = {}
    if "crawler_arn" in value:
        out["CrawlerArn"] = value["crawler_arn"]
    import capo_glue.types.crawler_provisioning_status

    out["Status"] = capo_glue.types.crawler_provisioning_status._serialize_aws_json_1_1(
        value["status"]
    )
    if "error" in value:
        import capo_glue.types.error_detail

        out["Error"] = capo_glue.types.error_detail._serialize_aws_json_1_1(
            value["error"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ManagedCrawlerDetails:
    out: ManagedCrawlerDetails = {}  # type: ignore[typeddict-item]
    if data.get("CrawlerArn") is not None:
        out["crawler_arn"] = data["CrawlerArn"]
    if data.get("Status") is not None:
        import capo_glue.types.crawler_provisioning_status

        out["status"] = (
            capo_glue.types.crawler_provisioning_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_glue.types.crawler_provisioning_status.CrawlerProvisioningStatus", ""
        )
    if data.get("Error") is not None:
        import capo_glue.types.error_detail

        out["error"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["Error"]
        )
    return out
