"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleetConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_fleet_config

InstanceFleetConfigList: TypeAlias = list[
    "capo_emr.types.instance_fleet_config.InstanceFleetConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceFleetConfigList) -> list:
    import capo_emr.types.instance_fleet_config

    out: list = []
    for item in value:
        out.append(capo_emr.types.instance_fleet_config._serialize_aws_json_1_1(item))
    return out
