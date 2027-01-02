"""Generated from Smithy shape ``com.amazonaws.emr#SecurityConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.security_configuration_summary

SecurityConfigurationList: TypeAlias = list[
    "capo_emr.types.security_configuration_summary.SecurityConfigurationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityConfigurationList:
    import capo_emr.types.security_configuration_summary

    out: SecurityConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.security_configuration_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
