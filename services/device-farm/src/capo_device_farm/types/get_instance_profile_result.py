"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetInstanceProfileResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.instance_profile


class GetInstanceProfileResult(TypedDict, closed=True):
    instance_profile: NotRequired[
        "capo_device_farm.types.instance_profile.InstanceProfile"
    ]
    """<p>An object that contains information about an instance profile.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetInstanceProfileResult:
    out: GetInstanceProfileResult = {}  # type: ignore[typeddict-item]
    if data.get("instanceProfile") is not None:
        import capo_device_farm.types.instance_profile

        out["instance_profile"] = (
            capo_device_farm.types.instance_profile._deserialize_aws_json_1_1(
                data["instanceProfile"]
            )
        )
    return out
