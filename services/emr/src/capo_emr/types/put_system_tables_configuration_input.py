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
def serialize_aws_json_1_1(value: PutSystemTablesConfigurationInput) -> dict:
    out: dict = {}
    if "platforms" in value:
        import capo_emr.types.system_tables_configuration_list

        out["Platforms"] = (
            capo_emr.types.system_tables_configuration_list.serialize_aws_json_1_1(
                value["platforms"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutSystemTablesConfigurationInput:
    out: PutSystemTablesConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("Platforms") is not None:
        import capo_emr.types.system_tables_configuration_list

        out["platforms"] = (
            capo_emr.types.system_tables_configuration_list.deserialize_aws_json_1_1(
                data["Platforms"]
            )
        )
    return out
