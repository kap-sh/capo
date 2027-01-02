"""Generated from Smithy shape ``com.amazonaws.ec2#CreateApplicationStatusCheckRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.aggregation_status_enum
    import capo_ec2.types.boolean
    import capo_ec2.types.health_check_path_request_list
    import capo_ec2.types.initialization_grace_period_seconds
    import capo_ec2.types.integer
    import capo_ec2.types.ip_scope_enum
    import capo_ec2.types.ip_version_enum
    import capo_ec2.types.network_protocol_enum
    import capo_ec2.types.port_number
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateApplicationStatusCheckRequest(TypedDict, closed=True):
    health_check_paths: NotRequired[
        "capo_ec2.types.health_check_path_request_list.HealthCheckPathRequestList"
    ]
    """<p>The health check paths to use for the application status check. Health check paths define the network path from a source subnet to one or more destination subnets for cross-Availability Zone or Availability Zone to Local Zone health checking. If omitted, health checks are performed in the same subnet as the instance.</p>"""
    aggregation: NotRequired[
        "capo_ec2.types.aggregation_status_enum.AggregationStatusEnum"
    ]
    """<p>The aggregation setting for the application status check. When set to <code>included</code>, the result of this check contributes to the instance-level application status reported by <code>DescribeApplicationStatus</code>. When set to <code>excluded</code>, the check runs independently and does not affect the instance-level status. Valid values: <code>included</code> | <code>excluded</code>.</p>"""
    protocol: NotRequired["capo_ec2.types.network_protocol_enum.NetworkProtocolEnum"]
    """<p>The protocol to use for the health check. Valid values: <code>http</code> | <code>https</code>.</p>"""
    port: NotRequired["capo_ec2.types.port_number.PortNumber"]
    """<p>The port to use for the health check. Valid values: 1 to 65535.</p>"""
    path: NotRequired["capo_ec2.types.string.String"]
    """<p>The URL path to use for the health check HTTP request (for example, <code>/health</code> or <code>/status</code>).</p>"""
    device_index: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The index of the network device to use for the health check. The value must be greater than or equal to 0.</p>"""
    ip_version: NotRequired["capo_ec2.types.ip_version_enum.IpVersionEnum"]
    """<p>The IP version to use for the health check. Valid values: <code>ipv4</code> and <code>ipv6</code>.</p>"""
    ip_scope: NotRequired["capo_ec2.types.ip_scope_enum.IpScopeEnum"]
    """<p>The IP scope to use for the health check. Valid value: <code>private</code>.</p>"""
    interval: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The interval, in seconds, between health checks. Valid value: 60.</p>"""
    timeout: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The amount of time, in seconds, to wait for a health check response before considering it failed. Valid values: 1 to 30. The value must be less than <code>Interval</code>.</p>"""
    failure_threshold: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of consecutive failed health checks before the application status is considered impaired. The value must be greater than 0.</p>"""
    success_threshold: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of consecutive successful health checks before the application status is considered healthy. The value must be greater than 0.</p>"""
    status_code_matcher: NotRequired["capo_ec2.types.string.String"]
    """<p>The HTTP status codes that indicate a successful health check response. Specify a comma-separated list of individual status codes or ranges, for example, <code>200,202,300-399</code>. For a range, the first value must be less than the second value. Maximum length: 64 characters. Default: <code>200</code>.</p>"""
    initialization_grace_period_seconds: NotRequired[
        "capo_ec2.types.initialization_grace_period_seconds.InitializationGracePeriodSeconds"
    ]
    """<p>The number of seconds to wait before starting health checks after an instance is launched. Valid values: 1 to 600.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to apply to the application status check.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token, the service ignores the request but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateApplicationStatusCheckRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "health_check_paths" in value:
        import capo_ec2.types.health_check_path_request_list

        capo_ec2.types.health_check_path_request_list._serialize_ec2_query(
            value["health_check_paths"], pairs, f"{key_prefix}HealthCheckPath"
        )
    if "aggregation" in value:
        import capo_ec2.types.aggregation_status_enum

        capo_ec2.types.aggregation_status_enum._serialize_ec2_query(
            value["aggregation"], pairs, f"{key_prefix}Aggregation"
        )
    if "protocol" in value:
        import capo_ec2.types.network_protocol_enum

        capo_ec2.types.network_protocol_enum._serialize_ec2_query(
            value["protocol"], pairs, f"{key_prefix}Protocol"
        )
    if "port" in value:
        pairs.append((f"{key_prefix}Port", str(value["port"])))
    if "path" in value:
        pairs.append((f"{key_prefix}Path", str(value["path"])))
    if "device_index" in value:
        pairs.append((f"{key_prefix}DeviceIndex", str(value["device_index"])))
    if "ip_version" in value:
        import capo_ec2.types.ip_version_enum

        capo_ec2.types.ip_version_enum._serialize_ec2_query(
            value["ip_version"], pairs, f"{key_prefix}IpVersion"
        )
    if "ip_scope" in value:
        import capo_ec2.types.ip_scope_enum

        capo_ec2.types.ip_scope_enum._serialize_ec2_query(
            value["ip_scope"], pairs, f"{key_prefix}IpScope"
        )
    if "interval" in value:
        pairs.append((f"{key_prefix}Interval", str(value["interval"])))
    if "timeout" in value:
        pairs.append((f"{key_prefix}Timeout", str(value["timeout"])))
    if "failure_threshold" in value:
        pairs.append((f"{key_prefix}FailureThreshold", str(value["failure_threshold"])))
    if "success_threshold" in value:
        pairs.append((f"{key_prefix}SuccessThreshold", str(value["success_threshold"])))
    if "status_code_matcher" in value:
        pairs.append(
            (f"{key_prefix}StatusCodeMatcher", str(value["status_code_matcher"]))
        )
    if "initialization_grace_period_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}InitializationGracePeriodSeconds",
                str(value["initialization_grace_period_seconds"]),
            )
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
