"""Generated from Smithy shape ``com.amazonaws.inspector2#MachineImageDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.architecture
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.non_empty_string
    import capo_inspector2.types.platform
    import capo_inspector2.types.provider_account_id


class MachineImageDetails(TypedDict, closed=True):
    machine_image_id: "capo_inspector2.types.non_empty_string.NonEmptyString"
    """<p>The ID of the machine image, for example <code>ami-0abcdef1234567890</code>.</p>"""
    name: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The name of the machine image.</p>"""
    owner_account_id: NotRequired[
        "capo_inspector2.types.provider_account_id.ProviderAccountId"
    ]
    """<p>The ID of the account that owns the machine image.</p>"""
    platform: NotRequired["capo_inspector2.types.platform.Platform"]
    """<p>The operating system platform of the machine image.</p>"""
    architecture: NotRequired["capo_inspector2.types.architecture.Architecture"]
    """<p>The CPU architecture of the machine image, for example <code>x86_64</code> or <code>arm64</code>.</p>"""
    creation_date: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The date and time that the machine image was created.</p>"""
    state: NotRequired["capo_inspector2.types.non_empty_string.NonEmptyString"]
    """<p>The state of the machine image, for example <code>available</code>, <code>pending</code>, or <code>deregistered</code>.</p>"""
    is_public: NotRequired["bool"]
    """<p>Indicates whether the machine image is shared publicly.</p>"""
    root_device_type: NotRequired[
        "capo_inspector2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The root device type of the machine image, either <code>ebs</code> or <code>instance-store</code>.</p>"""
    virtualization_type: NotRequired[
        "capo_inspector2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The virtualization type of the machine image, either <code>hvm</code> or <code>paravirtual</code>.</p>"""
    source_resource_id: NotRequired[
        "capo_inspector2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ID of the Amazon EC2 instance that the machine image was created from, if available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MachineImageDetails:
    out: MachineImageDetails = {}  # type: ignore[typeddict-item]
    if data.get("machineImageId") is not None:
        out["machine_image_id"] = data["machineImageId"]
    else:
        out["machine_image_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("ownerAccountId") is not None:
        out["owner_account_id"] = data["ownerAccountId"]
    if data.get("platform") is not None:
        out["platform"] = data["platform"]
    if data.get("architecture") is not None:
        out["architecture"] = data["architecture"]
    if data.get("creationDate") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["creation_date"] = (
            capo_inspector2.types.date_time_timestamp._deserialize_json(
                data["creationDate"]
            )
        )
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("isPublic") is not None:
        out["is_public"] = data["isPublic"]
    if data.get("rootDeviceType") is not None:
        out["root_device_type"] = data["rootDeviceType"]
    if data.get("virtualizationType") is not None:
        out["virtualization_type"] = data["virtualizationType"]
    if data.get("sourceResourceId") is not None:
        out["source_resource_id"] = data["sourceResourceId"]
    return out
