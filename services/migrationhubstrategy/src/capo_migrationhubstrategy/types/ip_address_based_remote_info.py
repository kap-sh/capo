"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#IPAddressBasedRemoteInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.auth_type
    import capo_migrationhubstrategy.types.os_type
    import capo_migrationhubstrategy.types.string


class IPAddressBasedRemoteInfo(TypedDict, closed=True):
    ip_address_configuration_time_stamp: NotRequired[
        "capo_migrationhubstrategy.types.string.String"
    ]
    """<p>The time stamp of the configuration.</p>"""
    auth_type: NotRequired["capo_migrationhubstrategy.types.auth_type.AuthType"]
    """<p>The type of authorization.</p>"""
    os_type: NotRequired["capo_migrationhubstrategy.types.os_type.OSType"]
    """<p>The type of the operating system.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IPAddressBasedRemoteInfo:
    out: IPAddressBasedRemoteInfo = {}  # type: ignore[typeddict-item]
    if data.get("ipAddressConfigurationTimeStamp") is not None:
        out["ip_address_configuration_time_stamp"] = data[
            "ipAddressConfigurationTimeStamp"
        ]
    if data.get("authType") is not None:
        out["auth_type"] = data["authType"]
    if data.get("osType") is not None:
        out["os_type"] = data["osType"]
    return out
