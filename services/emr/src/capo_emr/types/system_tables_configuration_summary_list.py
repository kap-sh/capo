"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesConfigurationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.system_tables_configuration_summary

SystemTablesConfigurationSummaryList: TypeAlias = list[
    "capo_emr.types.system_tables_configuration_summary.SystemTablesConfigurationSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTablesConfigurationSummaryList) -> list:
    import capo_emr.types.system_tables_configuration_summary

    out: list = []
    for item in value:
        out.append(
            capo_emr.types.system_tables_configuration_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> SystemTablesConfigurationSummaryList:
    import capo_emr.types.system_tables_configuration_summary

    out: SystemTablesConfigurationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.system_tables_configuration_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out
