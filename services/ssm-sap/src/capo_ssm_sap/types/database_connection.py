"""Generated from Smithy shape ``com.amazonaws.ssmsap#DatabaseConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.database_connection_method
    import capo_ssm_sap.types.ssm_sap_arn


class DatabaseConnection(TypedDict, closed=True):
    database_connection_method: NotRequired[
        "capo_ssm_sap.types.database_connection_method.DatabaseConnectionMethod"
    ]
    """<p>The method of connection.</p>"""
    database_arn: NotRequired["capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"]
    """<p>The Amazon Resource Name of the connected SAP HANA database.</p>"""
    connection_ip: NotRequired["str"]
    """<p>The IP address for connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatabaseConnection:
    out: DatabaseConnection = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseConnectionMethod") is not None:
        import capo_ssm_sap.types.database_connection_method

        out["database_connection_method"] = (
            capo_ssm_sap.types.database_connection_method._deserialize_json(
                data["DatabaseConnectionMethod"]
            )
        )
    if data.get("DatabaseArn") is not None:
        out["database_arn"] = data["DatabaseArn"]
    if data.get("ConnectionIp") is not None:
        out["connection_ip"] = data["ConnectionIp"]
    return out
