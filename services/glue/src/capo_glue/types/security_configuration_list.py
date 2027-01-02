"""Generated from Smithy shape ``com.amazonaws.glue#SecurityConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.security_configuration

SecurityConfigurationList: TypeAlias = list[
    "capo_glue.types.security_configuration.SecurityConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityConfigurationList:
    import capo_glue.types.security_configuration

    out: SecurityConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.security_configuration._deserialize_aws_json_1_1(item)
        )
    return out
