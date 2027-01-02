"""Generated from Smithy shape ``com.amazonaws.mgn#SourceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.cpus
    import capo_mgn.types.disks
    import capo_mgn.types.ec2_instance_type
    import capo_mgn.types.identification_hints
    import capo_mgn.types.iso8601_datetime_string
    import capo_mgn.types.network_interfaces
    import capo_mgn.types.os
    import capo_mgn.types.positive_integer


class SourceProperties(TypedDict, closed=True):
    last_updated_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Source server last update date and time.</p>"""
    recommended_instance_type: NotRequired[
        "capo_mgn.types.ec2_instance_type.EC2InstanceType"
    ]
    """<p>Source server recommended instance type.</p>"""
    identification_hints: NotRequired[
        "capo_mgn.types.identification_hints.IdentificationHints"
    ]
    """<p>Source server identification hints.</p>"""
    network_interfaces: NotRequired[
        "capo_mgn.types.network_interfaces.NetworkInterfaces"
    ]
    """<p>Source server network interfaces.</p>"""
    disks: NotRequired["capo_mgn.types.disks.Disks"]
    """<p>Source Server disks.</p>"""
    cpus: NotRequired["capo_mgn.types.cpus.Cpus"]
    """<p>Source Server CPUs.</p>"""
    ram_bytes: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Source server RAM in bytes.</p>"""
    os: NotRequired["capo_mgn.types.os.OS"]
    """<p>Source server OS.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceProperties:
    out: SourceProperties = {}  # type: ignore[typeddict-item]
    if data.get("lastUpdatedDateTime") is not None:
        out["last_updated_date_time"] = data["lastUpdatedDateTime"]
    if data.get("recommendedInstanceType") is not None:
        out["recommended_instance_type"] = data["recommendedInstanceType"]
    if data.get("identificationHints") is not None:
        import capo_mgn.types.identification_hints

        out["identification_hints"] = (
            capo_mgn.types.identification_hints._deserialize_json(
                data["identificationHints"]
            )
        )
    if data.get("networkInterfaces") is not None:
        import capo_mgn.types.network_interfaces

        out["network_interfaces"] = capo_mgn.types.network_interfaces._deserialize_json(
            data["networkInterfaces"]
        )
    if data.get("disks") is not None:
        import capo_mgn.types.disks

        out["disks"] = capo_mgn.types.disks._deserialize_json(data["disks"])
    if data.get("cpus") is not None:
        import capo_mgn.types.cpus

        out["cpus"] = capo_mgn.types.cpus._deserialize_json(data["cpus"])
    if data.get("ramBytes") is not None:
        out["ram_bytes"] = data["ramBytes"]
    else:
        out["ram_bytes"] = 0
    if data.get("os") is not None:
        import capo_mgn.types.os

        out["os"] = capo_mgn.types.os._deserialize_json(data["os"])
    return out
