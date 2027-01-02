"""Generated from Smithy shape ``com.amazonaws.dlm#Exclusions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.exclude_boot_volumes
    import capo_dlm.types.exclude_tags_list
    import capo_dlm.types.exclude_volume_types_list


class Exclusions(TypedDict, closed=True):
    exclude_boot_volumes: NotRequired[
        "capo_dlm.types.exclude_boot_volumes.ExcludeBootVolumes"
    ]
    """<p> <b>[Default and MultiAvailabilityZone policies for EBS snapshots only]</b> Indicates whether to exclude volumes that are attached to instances as the boot volume. If you exclude boot volumes, only volumes attached as data (non-boot) volumes will be backed up by the policy. To exclude boot volumes, specify <code>true</code>.</p>"""
    exclude_volume_types: NotRequired[
        "capo_dlm.types.exclude_volume_types_list.ExcludeVolumeTypesList"
    ]
    """<p> <b>[Default and MultiAvailabilityZone policies for EBS snapshots only]</b> Specifies the volume types to exclude. Volumes of the specified types will not be targeted by the policy.</p>"""
    exclude_tags: NotRequired["capo_dlm.types.exclude_tags_list.ExcludeTagsList"]
    """<p> <b>[Default and MultiAvailabilityZone policies only]</b> Specifies the tags of the volumes or instances to exclude. Resources that have any of the specified tags are not targeted by the policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Exclusions) -> dict:
    out: dict = {}
    if "exclude_boot_volumes" in value:
        out["ExcludeBootVolumes"] = value["exclude_boot_volumes"]
    if "exclude_volume_types" in value:
        import capo_dlm.types.exclude_volume_types_list

        out["ExcludeVolumeTypes"] = (
            capo_dlm.types.exclude_volume_types_list._serialize_json(
                value["exclude_volume_types"]
            )
        )
    if "exclude_tags" in value:
        import capo_dlm.types.exclude_tags_list

        out["ExcludeTags"] = capo_dlm.types.exclude_tags_list._serialize_json(
            value["exclude_tags"]
        )
    return out


def _deserialize_json(data: dict) -> Exclusions:
    out: Exclusions = {}  # type: ignore[typeddict-item]
    if data.get("ExcludeBootVolumes") is not None:
        out["exclude_boot_volumes"] = data["ExcludeBootVolumes"]
    if data.get("ExcludeVolumeTypes") is not None:
        import capo_dlm.types.exclude_volume_types_list

        out["exclude_volume_types"] = (
            capo_dlm.types.exclude_volume_types_list._deserialize_json(
                data["ExcludeVolumeTypes"]
            )
        )
    if data.get("ExcludeTags") is not None:
        import capo_dlm.types.exclude_tags_list

        out["exclude_tags"] = capo_dlm.types.exclude_tags_list._deserialize_json(
            data["ExcludeTags"]
        )
    return out
