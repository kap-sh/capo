"""Generated from Smithy shape ``com.amazonaws.ssmsap#Host``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.host_role


class Host(TypedDict, closed=True):
    host_name: NotRequired["str"]
    """<p>The name of the Dedicated Host.</p>"""
    host_ip: NotRequired["str"]
    """<p>The IP address of the Dedicated Host. </p>"""
    ec2_instance_id: NotRequired["str"]
    """<p>The ID of Amazon EC2 instance.</p>"""
    instance_id: NotRequired["str"]
    """<p>The instance ID of the instance on the Dedicated Host.</p>"""
    host_role: NotRequired["capo_ssm_sap.types.host_role.HostRole"]
    """<p>The role of the Dedicated Host.</p>"""
    os_version: NotRequired["str"]
    """<p>The version of the operating system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Host:
    out: Host = {}  # type: ignore[typeddict-item]
    if data.get("HostName") is not None:
        out["host_name"] = data["HostName"]
    if data.get("HostIp") is not None:
        out["host_ip"] = data["HostIp"]
    if data.get("EC2InstanceId") is not None:
        out["ec2_instance_id"] = data["EC2InstanceId"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("HostRole") is not None:
        import capo_ssm_sap.types.host_role

        out["host_role"] = capo_ssm_sap.types.host_role._deserialize_json(
            data["HostRole"]
        )
    if data.get("OsVersion") is not None:
        out["os_version"] = data["OsVersion"]
    return out
