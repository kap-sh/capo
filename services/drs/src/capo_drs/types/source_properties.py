"""Generated from Smithy shape ``com.amazonaws.drs#SourceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.cpus
    import capo_drs.types.disks
    import capo_drs.types.ec2_instance_type
    import capo_drs.types.identification_hints
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.network_interfaces
    import capo_drs.types.os
    import capo_drs.types.positive_integer
    import capo_drs.types.source_server_architecture


class SourceProperties(TypedDict, closed=True):
    last_updated_date_time: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>The date and time the Source Properties were last updated on.</p>"""
    recommended_instance_type: NotRequired[
        "capo_drs.types.ec2_instance_type.EC2InstanceType"
    ]
    """<p>The recommended EC2 instance type that will be used when recovering the Source Server.</p>"""
    identification_hints: NotRequired[
        "capo_drs.types.identification_hints.IdentificationHints"
    ]
    """<p>Hints used to uniquely identify a machine.</p>"""
    network_interfaces: NotRequired[
        "capo_drs.types.network_interfaces.NetworkInterfaces"
    ]
    """<p>An array of network interfaces.</p>"""
    disks: NotRequired["capo_drs.types.disks.Disks"]
    """<p>An array of disks.</p>"""
    cpus: NotRequired["capo_drs.types.cpus.Cpus"]
    """<p>An array of CPUs.</p>"""
    ram_bytes: "capo_drs.types.positive_integer.PositiveInteger"
    """<p>The amount of RAM in bytes.</p>"""
    os: NotRequired["capo_drs.types.os.OS"]
    """<p>Operating system.</p>"""
    supports_nitro_instances: NotRequired["bool"]
    """<p>Are EC2 nitro instance types supported when recovering the Source Server.</p>"""
    architecture: NotRequired[
        "capo_drs.types.source_server_architecture.SourceServerArchitecture"
    ]
    """<p>The architecture of the Source Server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceProperties:
    out: SourceProperties = {}  # type: ignore[typeddict-item]
    if data.get("lastUpdatedDateTime") is not None:
        out["last_updated_date_time"] = data["lastUpdatedDateTime"]
    if data.get("recommendedInstanceType") is not None:
        out["recommended_instance_type"] = data["recommendedInstanceType"]
    if data.get("identificationHints") is not None:
        import capo_drs.types.identification_hints

        out["identification_hints"] = (
            capo_drs.types.identification_hints._deserialize_json(
                data["identificationHints"]
            )
        )
    if data.get("networkInterfaces") is not None:
        import capo_drs.types.network_interfaces

        out["network_interfaces"] = capo_drs.types.network_interfaces._deserialize_json(
            data["networkInterfaces"]
        )
    if data.get("disks") is not None:
        import capo_drs.types.disks

        out["disks"] = capo_drs.types.disks._deserialize_json(data["disks"])
    if data.get("cpus") is not None:
        import capo_drs.types.cpus

        out["cpus"] = capo_drs.types.cpus._deserialize_json(data["cpus"])
    if data.get("ramBytes") is not None:
        out["ram_bytes"] = data["ramBytes"]
    else:
        out["ram_bytes"] = 0
    if data.get("os") is not None:
        import capo_drs.types.os

        out["os"] = capo_drs.types.os._deserialize_json(data["os"])
    if data.get("supportsNitroInstances") is not None:
        out["supports_nitro_instances"] = data["supportsNitroInstances"]
    if data.get("architecture") is not None:
        out["architecture"] = data["architecture"]
    return out
