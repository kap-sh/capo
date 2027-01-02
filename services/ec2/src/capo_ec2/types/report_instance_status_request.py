"""Generated from Smithy shape ``com.amazonaws.ec2#ReportInstanceStatusRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.instance_id_string_list
    import capo_ec2.types.reason_codes_list
    import capo_ec2.types.report_instance_status_request_description
    import capo_ec2.types.report_status_type


class ReportInstanceStatusRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    instances: NotRequired[
        "capo_ec2.types.instance_id_string_list.InstanceIdStringList"
    ]
    """<p>The instances.</p>"""
    status: NotRequired["capo_ec2.types.report_status_type.ReportStatusType"]
    """<p>The status of all instances listed.</p>"""
    start_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time at which the reported instance health state began.</p>"""
    end_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time at which the reported instance health state ended.</p>"""
    reason_codes: NotRequired["capo_ec2.types.reason_codes_list.ReasonCodesList"]
    """<p>The reason codes that describe the health state of your instance.</p> <ul> <li> <p> <code>instance-stuck-in-state</code>: My instance is stuck in a state.</p> </li> <li> <p> <code>unresponsive</code>: My instance is unresponsive.</p> </li> <li> <p> <code>not-accepting-credentials</code>: My instance is not accepting my credentials.</p> </li> <li> <p> <code>password-not-available</code>: A password is not available for my instance.</p> </li> <li> <p> <code>performance-network</code>: My instance is experiencing performance problems that I believe are network related.</p> </li> <li> <p> <code>performance-instance-store</code>: My instance is experiencing performance problems that I believe are related to the instance stores.</p> </li> <li> <p> <code>performance-ebs-volume</code>: My instance is experiencing performance problems that I believe are related to an EBS volume.</p> </li> <li> <p> <code>performance-other</code>: My instance is experiencing performance problems.</p> </li> <li> <p> <code>other</code>: [explain using the description parameter]</p> </li> </ul>"""
    description: NotRequired[
        "capo_ec2.types.report_instance_status_request_description.ReportInstanceStatusRequestDescription"
    ]
    """<p>Descriptive text about the health state of your instance.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReportInstanceStatusRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "instances" in value:
        import capo_ec2.types.instance_id_string_list

        capo_ec2.types.instance_id_string_list._serialize_ec2_query(
            value["instances"], pairs, f"{key_prefix}InstanceId"
        )
    if "status" in value:
        import capo_ec2.types.report_status_type

        capo_ec2.types.report_status_type._serialize_ec2_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "start_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time._serialize_ec2_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time._serialize_ec2_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "reason_codes" in value:
        import capo_ec2.types.reason_codes_list

        capo_ec2.types.reason_codes_list._serialize_ec2_query(
            value["reason_codes"], pairs, f"{key_prefix}ReasonCode"
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))


def _redact_sensitive(value: ReportInstanceStatusRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
