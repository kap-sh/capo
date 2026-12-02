"""Generated from Smithy shape ``com.amazonaws.emr#GetSystemTablesConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_configuration_summary_list


class GetSystemTablesConfigurationOutput(TypedDict, closed=True):
    configurations: NotRequired[
        "capo_emr.types.system_tables_configuration_summary_list.SystemTablesConfigurationSummaryList"
    ]
    """<p>The system tables configuration of every platform, or of the platform that you requested. A platform that has never been configured has a <code>Mode</code> of <code>NONE</code>, and each of its tables is <code>DISABLED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetSystemTablesConfigurationOutput) -> dict:
    out: dict = {}
    if "configurations" in value:
        import capo_emr.types.system_tables_configuration_summary_list

        out["Configurations"] = (
            capo_emr.types.system_tables_configuration_summary_list.serialize_aws_json_1_1(
                value["configurations"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetSystemTablesConfigurationOutput:
    out: GetSystemTablesConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("Configurations") is not None:
        import capo_emr.types.system_tables_configuration_summary_list

        out["configurations"] = (
            capo_emr.types.system_tables_configuration_summary_list.deserialize_aws_json_1_1(
                data["Configurations"]
            )
        )
    return out
