"""Generated from Smithy shape ``com.amazonaws.securitylake#AwsLogSourceConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.aws_log_source_configuration

AwsLogSourceConfigurationList: TypeAlias = list[
    "capo_securitylake.types.aws_log_source_configuration.AwsLogSourceConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsLogSourceConfigurationList) -> list:
    import capo_securitylake.types.aws_log_source_configuration

    out: list = []
    for item in value:
        out.append(
            capo_securitylake.types.aws_log_source_configuration._serialize_json(item)
        )
    return out
