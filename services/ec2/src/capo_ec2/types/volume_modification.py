"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeModification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.integer
    import capo_ec2.types.long
    import capo_ec2.types.multi_availability_zone_volume_configuration
    import capo_ec2.types.operator_response
    import capo_ec2.types.string
    import capo_ec2.types.trim_on_attach
    import capo_ec2.types.volume_modification_state
    import capo_ec2.types.volume_type


class VolumeModification(TypedDict, closed=True):
    volume_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the volume.</p>"""
    modification_state: NotRequired[
        "capo_ec2.types.volume_modification_state.VolumeModificationState"
    ]
    """<p>The current modification state.</p>"""
    status_message: NotRequired["capo_ec2.types.string.String"]
    """<p>A status message about the modification progress or failure.</p>"""
    target_size: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The target size of the volume, in GiB.</p>"""
    target_iops: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The target IOPS rate of the volume.</p>"""
    target_volume_type: NotRequired["capo_ec2.types.volume_type.VolumeType"]
    """<p>The target EBS volume type of the volume.</p>"""
    target_throughput: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The target throughput of the volume, in MiB/s.</p>"""
    target_multi_attach_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>The target setting for Amazon EBS Multi-Attach.</p>"""
    original_size: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The original size of the volume, in GiB.</p>"""
    original_iops: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The original IOPS rate of the volume.</p>"""
    original_volume_type: NotRequired["capo_ec2.types.volume_type.VolumeType"]
    """<p>The original EBS volume type of the volume.</p>"""
    original_throughput: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The original throughput of the volume, in MiB/s.</p>"""
    original_multi_attach_enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>The original setting for Amazon EBS Multi-Attach.</p>"""
    progress: NotRequired["capo_ec2.types.long.Long"]
    """<p>The modification progress, from 0 to 100 percent complete.</p>"""
    start_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The modification start time.</p>"""
    end_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The modification completion or failure time.</p>"""
    operator: NotRequired["capo_ec2.types.operator_response.OperatorResponse"]
    """<p>The service provider that manages the resource.</p>"""
    original_multi_availability_zone_configuration: NotRequired[
        "capo_ec2.types.multi_availability_zone_volume_configuration.MultiAvailabilityZoneVolumeConfiguration"
    ]
    """<p>The Multi-Availability Zone configuration of the volume before the modification.</p>"""
    target_multi_availability_zone_configuration: NotRequired[
        "capo_ec2.types.multi_availability_zone_volume_configuration.MultiAvailabilityZoneVolumeConfiguration"
    ]
    """<p>The Multi-Availability Zone configuration that the volume is being modified to.</p>"""
    target_trim_on_attach: NotRequired["capo_ec2.types.trim_on_attach.TrimOnAttach"]
    """<p>The <code>TrimOnAttach</code> setting that the volume is being modified to.</p>"""
    original_trim_on_attach: NotRequired["capo_ec2.types.trim_on_attach.TrimOnAttach"]
    """<p>The <code>TrimOnAttach</code> setting of the volume before the modification.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VolumeModification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "volume_id" in value:
        pairs.append((f"{key_prefix}VolumeId", str(value["volume_id"])))
    if "modification_state" in value:
        import capo_ec2.types.volume_modification_state

        capo_ec2.types.volume_modification_state.serialize_ec2_query(
            value["modification_state"], pairs, f"{key_prefix}ModificationState"
        )
    if "status_message" in value:
        pairs.append((f"{key_prefix}StatusMessage", str(value["status_message"])))
    if "target_size" in value:
        pairs.append((f"{key_prefix}TargetSize", str(value["target_size"])))
    if "target_iops" in value:
        pairs.append((f"{key_prefix}TargetIops", str(value["target_iops"])))
    if "target_volume_type" in value:
        import capo_ec2.types.volume_type

        capo_ec2.types.volume_type.serialize_ec2_query(
            value["target_volume_type"], pairs, f"{key_prefix}TargetVolumeType"
        )
    if "target_throughput" in value:
        pairs.append((f"{key_prefix}TargetThroughput", str(value["target_throughput"])))
    if "target_multi_attach_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}TargetMultiAttachEnabled",
                "true" if value["target_multi_attach_enabled"] else "false",
            )
        )
    if "original_size" in value:
        pairs.append((f"{key_prefix}OriginalSize", str(value["original_size"])))
    if "original_iops" in value:
        pairs.append((f"{key_prefix}OriginalIops", str(value["original_iops"])))
    if "original_volume_type" in value:
        import capo_ec2.types.volume_type

        capo_ec2.types.volume_type.serialize_ec2_query(
            value["original_volume_type"], pairs, f"{key_prefix}OriginalVolumeType"
        )
    if "original_throughput" in value:
        pairs.append(
            (f"{key_prefix}OriginalThroughput", str(value["original_throughput"]))
        )
    if "original_multi_attach_enabled" in value:
        pairs.append(
            (
                f"{key_prefix}OriginalMultiAttachEnabled",
                "true" if value["original_multi_attach_enabled"] else "false",
            )
        )
    if "progress" in value:
        pairs.append((f"{key_prefix}Progress", str(value["progress"])))
    if "start_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time.serialize_ec2_query(
            value["start_time"], pairs, f"{key_prefix}StartTime"
        )
    if "end_time" in value:
        import capo_ec2.types.date_time

        capo_ec2.types.date_time.serialize_ec2_query(
            value["end_time"], pairs, f"{key_prefix}EndTime"
        )
    if "operator" in value:
        import capo_ec2.types.operator_response

        capo_ec2.types.operator_response.serialize_ec2_query(
            value["operator"], pairs, f"{key_prefix}Operator"
        )
    if "original_multi_availability_zone_configuration" in value:
        import capo_ec2.types.multi_availability_zone_volume_configuration

        capo_ec2.types.multi_availability_zone_volume_configuration.serialize_ec2_query(
            value["original_multi_availability_zone_configuration"],
            pairs,
            f"{key_prefix}OriginalMultiAvailabilityZoneConfiguration",
        )
    if "target_multi_availability_zone_configuration" in value:
        import capo_ec2.types.multi_availability_zone_volume_configuration

        capo_ec2.types.multi_availability_zone_volume_configuration.serialize_ec2_query(
            value["target_multi_availability_zone_configuration"],
            pairs,
            f"{key_prefix}TargetMultiAvailabilityZoneConfiguration",
        )
    if "target_trim_on_attach" in value:
        import capo_ec2.types.trim_on_attach

        capo_ec2.types.trim_on_attach.serialize_ec2_query(
            value["target_trim_on_attach"], pairs, f"{key_prefix}TargetTrimOnAttach"
        )
    if "original_trim_on_attach" in value:
        import capo_ec2.types.trim_on_attach

        capo_ec2.types.trim_on_attach.serialize_ec2_query(
            value["original_trim_on_attach"], pairs, f"{key_prefix}OriginalTrimOnAttach"
        )


def deserialize_ec2_query(el: Element) -> VolumeModification:
    out: VolumeModification = {}  # type: ignore[typeddict-item]
    child_volume_id = el.find("volumeId")
    if child_volume_id is not None:
        out["volume_id"] = str(child_volume_id.text or "")
    child_modification_state = el.find("modificationState")
    if child_modification_state is not None:
        import capo_ec2.types.volume_modification_state

        out["modification_state"] = (
            capo_ec2.types.volume_modification_state.deserialize_ec2_query(
                child_modification_state
            )
        )
    child_status_message = el.find("statusMessage")
    if child_status_message is not None:
        out["status_message"] = str(child_status_message.text or "")
    child_target_size = el.find("targetSize")
    if child_target_size is not None:
        out["target_size"] = int(child_target_size.text or "")
    child_target_iops = el.find("targetIops")
    if child_target_iops is not None:
        out["target_iops"] = int(child_target_iops.text or "")
    child_target_volume_type = el.find("targetVolumeType")
    if child_target_volume_type is not None:
        import capo_ec2.types.volume_type

        out["target_volume_type"] = capo_ec2.types.volume_type.deserialize_ec2_query(
            child_target_volume_type
        )
    child_target_throughput = el.find("targetThroughput")
    if child_target_throughput is not None:
        out["target_throughput"] = int(child_target_throughput.text or "")
    child_target_multi_attach_enabled = el.find("targetMultiAttachEnabled")
    if child_target_multi_attach_enabled is not None:
        out["target_multi_attach_enabled"] = (
            child_target_multi_attach_enabled.text or ""
        ).lower() == "true"
    child_original_size = el.find("originalSize")
    if child_original_size is not None:
        out["original_size"] = int(child_original_size.text or "")
    child_original_iops = el.find("originalIops")
    if child_original_iops is not None:
        out["original_iops"] = int(child_original_iops.text or "")
    child_original_volume_type = el.find("originalVolumeType")
    if child_original_volume_type is not None:
        import capo_ec2.types.volume_type

        out["original_volume_type"] = capo_ec2.types.volume_type.deserialize_ec2_query(
            child_original_volume_type
        )
    child_original_throughput = el.find("originalThroughput")
    if child_original_throughput is not None:
        out["original_throughput"] = int(child_original_throughput.text or "")
    child_original_multi_attach_enabled = el.find("originalMultiAttachEnabled")
    if child_original_multi_attach_enabled is not None:
        out["original_multi_attach_enabled"] = (
            child_original_multi_attach_enabled.text or ""
        ).lower() == "true"
    child_progress = el.find("progress")
    if child_progress is not None:
        out["progress"] = int(child_progress.text or "")
    child_start_time = el.find("startTime")
    if child_start_time is not None:
        import capo_ec2.types.date_time

        out["start_time"] = capo_ec2.types.date_time.deserialize_ec2_query(
            child_start_time
        )
    child_end_time = el.find("endTime")
    if child_end_time is not None:
        import capo_ec2.types.date_time

        out["end_time"] = capo_ec2.types.date_time.deserialize_ec2_query(child_end_time)
    child_operator = el.find("operator")
    if child_operator is not None:
        import capo_ec2.types.operator_response

        out["operator"] = capo_ec2.types.operator_response.deserialize_ec2_query(
            child_operator
        )
    child_original_multi_availability_zone_configuration = el.find(
        "originalMultiAvailabilityZoneConfiguration"
    )
    if child_original_multi_availability_zone_configuration is not None:
        import capo_ec2.types.multi_availability_zone_volume_configuration

        out["original_multi_availability_zone_configuration"] = (
            capo_ec2.types.multi_availability_zone_volume_configuration.deserialize_ec2_query(
                child_original_multi_availability_zone_configuration
            )
        )
    child_target_multi_availability_zone_configuration = el.find(
        "targetMultiAvailabilityZoneConfiguration"
    )
    if child_target_multi_availability_zone_configuration is not None:
        import capo_ec2.types.multi_availability_zone_volume_configuration

        out["target_multi_availability_zone_configuration"] = (
            capo_ec2.types.multi_availability_zone_volume_configuration.deserialize_ec2_query(
                child_target_multi_availability_zone_configuration
            )
        )
    child_target_trim_on_attach = el.find("targetTrimOnAttach")
    if child_target_trim_on_attach is not None:
        import capo_ec2.types.trim_on_attach

        out["target_trim_on_attach"] = (
            capo_ec2.types.trim_on_attach.deserialize_ec2_query(
                child_target_trim_on_attach
            )
        )
    child_original_trim_on_attach = el.find("originalTrimOnAttach")
    if child_original_trim_on_attach is not None:
        import capo_ec2.types.trim_on_attach

        out["original_trim_on_attach"] = (
            capo_ec2.types.trim_on_attach.deserialize_ec2_query(
                child_original_trim_on_attach
            )
        )
    return out
