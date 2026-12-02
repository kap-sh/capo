"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_route_53._protocol.xml import Element, SubElement
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.health_check_source_config
    import capo_route_53.types.health_check_source_id
    import capo_route_53.types.health_check_source_status
    import capo_route_53.types.health_check_source_status_reason
    import capo_route_53.types.health_check_source_status_reason_code


class HealthCheckSource(TypedDict, closed=True):
    health_check_source_id: (
        "capo_route_53.types.health_check_source_id.HealthCheckSourceId"
    )
    """<p>The ID of the health check source. Route 53 assigns this ID when it creates the source.</p>"""
    health_check_source_status: (
        "capo_route_53.types.health_check_source_status.HealthCheckSourceStatus"
    )
    """<p>The current status of the health check source. The health check source status can have one of the following values:</p> <ul> <li> <p> <code>CREATE_PENDING</code> - Route 53 accepted the request to create the source and hasn't started creating it. You can't use the source in a health check until its status is <code>CREATE_COMPLETED</code>.</p> </li> <li> <p> <code>CREATE_IN_PROGRESS</code> - Route 53 is creating the source. You can't use the source in a health check until its status is <code>CREATE_COMPLETED</code>.</p> </li> <li> <p> <code>CREATE_COMPLETED</code> - The source is ready to use.</p> </li> <li> <p> <code>CREATE_FAILED</code> - Route 53 couldn't create the source. <code>StatusReasonCode</code> and <code>StatusReason</code> explain why.</p> </li> <li> <p> <code>DELETE_PENDING</code> - Route 53 accepted the request to delete the source and hasn't started deleting it.</p> </li> <li> <p> <code>DELETE_IN_PROGRESS</code> - Route 53 is deleting the source.</p> </li> <li> <p> <code>DELETE_COMPLETED</code> - Route 53 has deleted the source. You can't retrieve a health check source in this status: <code>GetHealthCheckSource</code> returns <code>NoSuchHealthCheckSource</code>.</p> </li> <li> <p> <code>DELETE_FAILED</code> - Route 53 couldn't delete the source. <code>StatusReasonCode</code> and <code>StatusReason</code> explain why.</p> </li> </ul> <p>If the status is <code>CREATE_FAILED</code>, fix the cause that <code>StatusReasonCode</code> indicates, and then either retry <code>CreateHealthCheckSource</code> with the same <code>CallerReference</code> and settings, or delete the source and create a new one. If the status is <code>DELETE_FAILED</code>, retry the <code>DeleteHealthCheckSource</code> request.</p>"""
    health_check_source_config: (
        "capo_route_53.types.health_check_source_config.HealthCheckSourceConfig"
    )
    """<p>The virtual private cloud (VPC), subnets, and security groups for the health check source.</p>"""
    status_reason_code: NotRequired[
        "capo_route_53.types.health_check_source_status_reason_code.HealthCheckSourceStatusReasonCode"
    ]
    """<p>A code that indicates why the health check source has a status of <code>CREATE_FAILED</code> or <code>DELETE_FAILED</code>. Route 53 returns this member only when the status is one of those values. The code can have one of the following values:</p> <ul> <li> <p> <code>INSUFFICIENT_SUBNET_IPS</code> - One of the specified subnets doesn't have enough free private IP addresses. Check the available IP addresses in each subnet, and delete network interfaces that you don't need.</p> </li> <li> <p> <code>EC2_LIMIT_EXCEEDED</code> - Your account reached an Amazon virtual private cloud (VPC) quota for network interfaces or security groups. Delete network interfaces that you don't need, specify fewer security groups, or request a quota increase.</p> </li> <li> <p> <code>INVALID_SUBNET</code> - One of the specified subnets doesn't exist or isn't valid, or an <code>AvailabilityZoneId</code> doesn't match the Availability Zone of its subnet. Check that each subnet ID is correct, that the subnet exists, and that each <code>AvailabilityZoneId</code> matches its subnet.</p> </li> <li> <p> <code>INVALID_SECURITY_GROUP</code> - One of the specified security groups doesn't exist or isn't valid. Check that each security group ID is correct and that the security group exists.</p> </li> <li> <p> <code>INVALID_CONFIGURATION</code> - The combination of VPC, subnets, and security groups isn't valid. Check that <code>VpcId</code> is correct and exists, that each subnet is in that VPC, and that the security groups for each subnet are in the same VPC as that subnet.</p> </li> <li> <p> <code>SLR_MISSING_OR_NOT_ASSUMABLE</code> - Route 53 couldn't assume its service-linked role in your account. In IAM, check that the service-linked role for Route 53 private endpoint health checks exists and that no deletion task for it is in progress.</p> </li> <li> <p> <code>INTERNAL_ERROR</code> - Route 53 encountered an internal error. Contact Amazon Web Services Support and provide the health check source ID.</p> </li> </ul>"""
    status_reason: NotRequired[
        "capo_route_53.types.health_check_source_status_reason.HealthCheckSourceStatusReason"
    ]
    """<p>A description of why the health check source has a status of <code>CREATE_FAILED</code> or <code>DELETE_FAILED</code>, and what you can do about it. The text corresponds to the value of <code>StatusReasonCode</code>. Route 53 returns this member only when <code>StatusReasonCode</code> is present.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: HealthCheckSource, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "HealthCheckSourceId").text = str(value["health_check_source_id"])
    import capo_route_53.types.health_check_source_status

    capo_route_53.types.health_check_source_status.serialize_xml(
        value["health_check_source_status"], el, "HealthCheckSourceStatus"
    )
    import capo_route_53.types.health_check_source_config

    capo_route_53.types.health_check_source_config.serialize_xml(
        value["health_check_source_config"], el, "HealthCheckSourceConfig"
    )
    if "status_reason_code" in value:
        import capo_route_53.types.health_check_source_status_reason_code

        capo_route_53.types.health_check_source_status_reason_code.serialize_xml(
            value["status_reason_code"], el, "StatusReasonCode"
        )
    if "status_reason" in value:
        SubElement(el, "StatusReason").text = str(value["status_reason"])


def deserialize_xml(el: Element) -> HealthCheckSource:
    out: HealthCheckSource = {}  # type: ignore[typeddict-item]
    child_health_check_source_id = el.find("HealthCheckSourceId")
    if child_health_check_source_id is not None:
        out["health_check_source_id"] = str(child_health_check_source_id.text or "")
    else:
        out["health_check_source_id"] = ""
    child_health_check_source_status = el.find("HealthCheckSourceStatus")
    if child_health_check_source_status is not None:
        import capo_route_53.types.health_check_source_status

        out["health_check_source_status"] = (
            capo_route_53.types.health_check_source_status.deserialize_xml(
                child_health_check_source_status
            )
        )
    else:
        import typing

        out["health_check_source_status"] = typing.cast(
            "capo_route_53.types.health_check_source_status.HealthCheckSourceStatus", ""
        )
    child_health_check_source_config = el.find("HealthCheckSourceConfig")
    if child_health_check_source_config is not None:
        import capo_route_53.types.health_check_source_config

        out["health_check_source_config"] = (
            capo_route_53.types.health_check_source_config.deserialize_xml(
                child_health_check_source_config
            )
        )
    else:
        raise DeserializationError(
            "HealthCheckSource.health_check_source_config required"
        )
    child_status_reason_code = el.find("StatusReasonCode")
    if child_status_reason_code is not None:
        import capo_route_53.types.health_check_source_status_reason_code

        out["status_reason_code"] = (
            capo_route_53.types.health_check_source_status_reason_code.deserialize_xml(
                child_status_reason_code
            )
        )
    child_status_reason = el.find("StatusReason")
    if child_status_reason is not None:
        out["status_reason"] = str(child_status_reason.text or "")
    return out
