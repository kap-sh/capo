"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ConnectorQuery``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_observabilityadmin.errors import SerializationError
from capo_observabilityadmin.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_observabilityadmin.types.azure_connector_query


class ConnectorQueryAzureMember(TypedDict, closed=True):
    Azure: "capo_observabilityadmin.types.azure_connector_query.AzureConnectorQuery"


ConnectorQuery: TypeAlias = ConnectorQueryAzureMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorQuery) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConnectorQuery: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Azure" in value:
        import capo_observabilityadmin.types.azure_connector_query

        return {
            "Azure": capo_observabilityadmin.types.azure_connector_query._serialize_json(
                value["Azure"]
            )
        }
    else:
        raise SerializationError("ConnectorQuery: no variant present")
