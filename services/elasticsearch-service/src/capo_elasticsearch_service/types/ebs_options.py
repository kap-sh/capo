"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#EBSOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.boolean
    import capo_elasticsearch_service.types.integer_class
    import capo_elasticsearch_service.types.volume_type


class EBSOptions(TypedDict, closed=True):
    ebs_enabled: NotRequired["capo_elasticsearch_service.types.boolean.Boolean"]
    """<p>Specifies whether EBS-based storage is enabled.</p>"""
    volume_type: NotRequired["capo_elasticsearch_service.types.volume_type.VolumeType"]
    """<p> Specifies the volume type for EBS-based storage.</p>"""
    volume_size: NotRequired[
        "capo_elasticsearch_service.types.integer_class.IntegerClass"
    ]
    """<p> Integer to specify the size of an EBS volume.</p>"""
    iops: NotRequired["capo_elasticsearch_service.types.integer_class.IntegerClass"]
    """<p>Specifies the IOPS for Provisioned IOPS And GP3 EBS volume (SSD).</p>"""
    throughput: NotRequired[
        "capo_elasticsearch_service.types.integer_class.IntegerClass"
    ]
    """<p>Specifies the Throughput for GP3 EBS volume (SSD).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EBSOptions) -> dict:
    out: dict = {}
    if "ebs_enabled" in value:
        out["EBSEnabled"] = value["ebs_enabled"]
    if "volume_type" in value:
        import capo_elasticsearch_service.types.volume_type

        out["VolumeType"] = (
            capo_elasticsearch_service.types.volume_type._serialize_json(
                value["volume_type"]
            )
        )
    if "volume_size" in value:
        out["VolumeSize"] = value["volume_size"]
    if "iops" in value:
        out["Iops"] = value["iops"]
    if "throughput" in value:
        out["Throughput"] = value["throughput"]
    return out


def _deserialize_json(data: dict) -> EBSOptions:
    out: EBSOptions = {}  # type: ignore[typeddict-item]
    if data.get("EBSEnabled") is not None:
        out["ebs_enabled"] = data["EBSEnabled"]
    if data.get("VolumeType") is not None:
        import capo_elasticsearch_service.types.volume_type

        out["volume_type"] = (
            capo_elasticsearch_service.types.volume_type._deserialize_json(
                data["VolumeType"]
            )
        )
    if data.get("VolumeSize") is not None:
        out["volume_size"] = data["VolumeSize"]
    if data.get("Iops") is not None:
        out["iops"] = data["Iops"]
    if data.get("Throughput") is not None:
        out["throughput"] = data["Throughput"]
    return out
