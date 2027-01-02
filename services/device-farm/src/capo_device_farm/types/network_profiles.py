"""Generated from Smithy shape ``com.amazonaws.devicefarm#NetworkProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.network_profile

NetworkProfiles: TypeAlias = list[
    "capo_device_farm.types.network_profile.NetworkProfile"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NetworkProfiles:
    import capo_device_farm.types.network_profile

    out: NetworkProfiles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.network_profile._deserialize_aws_json_1_1(item)
        )
    return out
