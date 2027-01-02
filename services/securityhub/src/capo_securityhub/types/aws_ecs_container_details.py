"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsContainerDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_mount_point_list
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsEcsContainerDetails(TypedDict, closed=True):
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the container. </p>"""
    image: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The image used for the container. </p>"""
    mount_points: NotRequired[
        "capo_securityhub.types.aws_mount_point_list.AwsMountPointList"
    ]
    """<p>The mount points for data volumes in your container. </p>"""
    privileged: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>When this parameter is true, the container is given elevated privileges on the host container instance (similar to the root user). </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsContainerDetails) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "image" in value:
        out["Image"] = value["image"]
    if "mount_points" in value:
        import capo_securityhub.types.aws_mount_point_list

        out["MountPoints"] = (
            capo_securityhub.types.aws_mount_point_list._serialize_json(
                value["mount_points"]
            )
        )
    if "privileged" in value:
        out["Privileged"] = value["privileged"]
    return out


def _deserialize_json(data: dict) -> AwsEcsContainerDetails:
    out: AwsEcsContainerDetails = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Image") is not None:
        out["image"] = data["Image"]
    if data.get("MountPoints") is not None:
        import capo_securityhub.types.aws_mount_point_list

        out["mount_points"] = (
            capo_securityhub.types.aws_mount_point_list._deserialize_json(
                data["MountPoints"]
            )
        )
    if data.get("Privileged") is not None:
        out["privileged"] = data["Privileged"]
    return out
