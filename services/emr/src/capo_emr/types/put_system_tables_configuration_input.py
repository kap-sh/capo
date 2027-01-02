"""Generated from Smithy shape ``com.amazonaws.emr#PutSystemTablesConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_configuration_list


class PutSystemTablesConfigurationInput(TypedDict, closed=True):
    platforms: NotRequired[
        "capo_emr.types.system_tables_configuration_list.SystemTablesConfigurationList"
    ]
    """<p>The system tables configuration to apply to each platform. Specify each platform at most once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutSystemTablesConfigurationInput) -> dict:
    out: dict = {}
    if "platforms" in value:
        import capo_emr.types.system_tables_configuration_list

        out["Platforms"] = (
            capo_emr.types.system_tables_configuration_list._serialize_aws_json_1_1(
                value["platforms"]
            )
        )
    return out
