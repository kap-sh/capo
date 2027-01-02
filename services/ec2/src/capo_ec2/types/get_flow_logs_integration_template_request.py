"""Generated from Smithy shape ``com.amazonaws.ec2#GetFlowLogsIntegrationTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.integrate_services
    import capo_ec2.types.string
    import capo_ec2.types.vpc_flow_log_id


class GetFlowLogsIntegrationTemplateRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    flow_log_id: NotRequired["capo_ec2.types.vpc_flow_log_id.VpcFlowLogId"]
    """<p>The ID of the flow log.</p>"""
    config_delivery_s3_destination_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>To store the CloudFormation template in Amazon S3, specify the location in Amazon S3.</p>"""
    integrate_services: NotRequired[
        "capo_ec2.types.integrate_services.IntegrateServices"
    ]
    """<p>Information about the service integration.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: GetFlowLogsIntegrationTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "flow_log_id" in value:
        pairs.append((f"{key_prefix}FlowLogId", str(value["flow_log_id"])))
    if "config_delivery_s3_destination_arn" in value:
        pairs.append(
            (
                f"{key_prefix}ConfigDeliveryS3DestinationArn",
                str(value["config_delivery_s3_destination_arn"]),
            )
        )
    if "integrate_services" in value:
        import capo_ec2.types.integrate_services

        capo_ec2.types.integrate_services._serialize_ec2_query(
            value["integrate_services"], pairs, f"{key_prefix}IntegrateService"
        )
