"""Generated from Smithy shape ``com.amazonaws.backupgateway#PutBandwidthRateLimitScheduleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_gateway.types.bandwidth_rate_limit_intervals
    import capo_backup_gateway.types.gateway_arn


class PutBandwidthRateLimitScheduleInput(TypedDict, closed=True):
    gateway_arn: "capo_backup_gateway.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway. Use the <a href="https://docs.aws.amazon.com/aws-backup/latest/devguide/API_BGW_ListGateways.html"> <code>ListGateways</code> </a> operation to return a list of gateways for your account and Amazon Web Services Region.</p>"""
    bandwidth_rate_limit_intervals: "capo_backup_gateway.types.bandwidth_rate_limit_intervals.BandwidthRateLimitIntervals"
    """<p>An array containing bandwidth rate limit schedule intervals for a gateway. When no bandwidth rate limit intervals have been scheduled, the array is empty.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutBandwidthRateLimitScheduleInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    import capo_backup_gateway.types.bandwidth_rate_limit_intervals

    out["BandwidthRateLimitIntervals"] = (
        capo_backup_gateway.types.bandwidth_rate_limit_intervals._serialize_aws_json_1_0(
            value["bandwidth_rate_limit_intervals"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutBandwidthRateLimitScheduleInput) -> dict:
    out: dict = {}
    out["GatewayArn"] = value["gateway_arn"]
    import capo_backup_gateway.types.bandwidth_rate_limit_intervals

    out["BandwidthRateLimitIntervals"] = (
        capo_backup_gateway.types.bandwidth_rate_limit_intervals._serialize_cbor(
            value["bandwidth_rate_limit_intervals"]
        )
    )
    return out
