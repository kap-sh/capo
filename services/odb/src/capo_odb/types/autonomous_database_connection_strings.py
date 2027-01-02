"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseConnectionStrings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.database_connection_string_map
    import capo_odb.types.database_connection_string_profile_list


class AutonomousDatabaseConnectionStrings(TypedDict, closed=True):
    all_connection_strings: NotRequired[
        "capo_odb.types.database_connection_string_map.DatabaseConnectionStringMap"
    ]
    """<p>The list of all connection strings that you can use to connect to the Autonomous Database.</p>"""
    dedicated: NotRequired["str"]
    """<p>The connection string for connecting to the Autonomous Database with a dedicated service.</p>"""
    high: NotRequired["str"]
    """<p>The connection string for the high-priority database service.</p>"""
    medium: NotRequired["str"]
    """<p>The connection string for the medium-priority database service.</p>"""
    low: NotRequired["str"]
    """<p>The connection string for the low-priority database service.</p>"""
    profiles: NotRequired[
        "capo_odb.types.database_connection_string_profile_list.DatabaseConnectionStringProfileList"
    ]
    """<p>The list of connection string profiles for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseConnectionStrings:
    out: AutonomousDatabaseConnectionStrings = {}  # type: ignore[typeddict-item]
    if data.get("allConnectionStrings") is not None:
        import capo_odb.types.database_connection_string_map

        out["all_connection_strings"] = (
            capo_odb.types.database_connection_string_map._deserialize_aws_json_1_0(
                data["allConnectionStrings"]
            )
        )
    if data.get("dedicated") is not None:
        out["dedicated"] = data["dedicated"]
    if data.get("high") is not None:
        out["high"] = data["high"]
    if data.get("medium") is not None:
        out["medium"] = data["medium"]
    if data.get("low") is not None:
        out["low"] = data["low"]
    if data.get("profiles") is not None:
        import capo_odb.types.database_connection_string_profile_list

        out["profiles"] = (
            capo_odb.types.database_connection_string_profile_list._deserialize_aws_json_1_0(
                data["profiles"]
            )
        )
    return out
