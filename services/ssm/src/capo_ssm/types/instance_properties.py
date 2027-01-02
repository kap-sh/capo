"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceProperties``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_property

InstanceProperties: TypeAlias = list[
    "capo_ssm.types.instance_property.InstanceProperty"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceProperties:
    import capo_ssm.types.instance_property

    out: InstanceProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.instance_property._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: InstanceProperties) -> list[Any]:
    import capo_ssm.types.instance_property

    return [capo_ssm.types.instance_property._redact_sensitive(item) for item in value]
