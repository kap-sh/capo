"""Generated from Smithy shape ``com.amazonaws.devicefarm#UpdateNetworkProfileResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.network_profile


class UpdateNetworkProfileResult(TypedDict, closed=True):
    network_profile: NotRequired[
        "capo_device_farm.types.network_profile.NetworkProfile"
    ]
    """<p>A list of the available network profiles.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateNetworkProfileResult:
    out: UpdateNetworkProfileResult = {}  # type: ignore[typeddict-item]
    if data.get("networkProfile") is not None:
        import capo_device_farm.types.network_profile

        out["network_profile"] = (
            capo_device_farm.types.network_profile._deserialize_aws_json_1_1(
                data["networkProfile"]
            )
        )
    return out
