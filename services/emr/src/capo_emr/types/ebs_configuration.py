"""Generated from Smithy shape ``com.amazonaws.emr#EbsConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean_object
    import capo_emr.types.ebs_block_device_config_list


class EbsConfiguration(TypedDict, closed=True):
    ebs_block_device_configs: NotRequired[
        "capo_emr.types.ebs_block_device_config_list.EbsBlockDeviceConfigList"
    ]
    """<p>An array of Amazon EBS volume specifications attached to a cluster instance.</p>"""
    ebs_optimized: NotRequired["capo_emr.types.boolean_object.BooleanObject"]
    """<p>Indicates whether an Amazon EBS volume is EBS-optimized. The default is false. You should explicitly set this value to true to enable the Amazon EBS-optimized setting for an EC2 instance.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EbsConfiguration) -> dict:
    out: dict = {}
    if "ebs_block_device_configs" in value:
        import capo_emr.types.ebs_block_device_config_list

        out["EbsBlockDeviceConfigs"] = (
            capo_emr.types.ebs_block_device_config_list._serialize_aws_json_1_1(
                value["ebs_block_device_configs"]
            )
        )
    if "ebs_optimized" in value:
        out["EbsOptimized"] = value["ebs_optimized"]
    return out
