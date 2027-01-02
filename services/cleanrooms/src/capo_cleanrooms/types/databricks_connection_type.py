"""Generated from Smithy shape ``com.amazonaws.cleanrooms#DatabricksConnectionType``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError, SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.databricks_delta_sharing_connection


class DatabricksConnectionTypeDeltaSharingMember(TypedDict, closed=True):
    deltaSharing: "capo_cleanrooms.types.databricks_delta_sharing_connection.DatabricksDeltaSharingConnection"


DatabricksConnectionType: TypeAlias = (
    DatabricksConnectionTypeDeltaSharingMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DatabricksConnectionType) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DatabricksConnectionType: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "deltaSharing" in value:
        import capo_cleanrooms.types.databricks_delta_sharing_connection

        return {
            "deltaSharing": capo_cleanrooms.types.databricks_delta_sharing_connection._serialize_json(
                value["deltaSharing"]
            )
        }
    else:
        raise SerializationError("DatabricksConnectionType: no variant present")


def _deserialize_json(data: dict) -> DatabricksConnectionType:
    if data.get("deltaSharing") is not None:
        import capo_cleanrooms.types.databricks_delta_sharing_connection

        return {
            "deltaSharing": capo_cleanrooms.types.databricks_delta_sharing_connection._deserialize_json(
                data["deltaSharing"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DatabricksConnectionType: no recognized variant key"
        )
