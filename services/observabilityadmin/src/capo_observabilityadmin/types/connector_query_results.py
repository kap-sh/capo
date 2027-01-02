"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#ConnectorQueryResults``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_observabilityadmin.errors import DeserializationError
from capo_observabilityadmin.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_observabilityadmin.types.azure_connector_query_results


class ConnectorQueryResultsAzureMember(TypedDict, closed=True):
    Azure: "capo_observabilityadmin.types.azure_connector_query_results.AzureConnectorQueryResults"


ConnectorQueryResults: TypeAlias = ConnectorQueryResultsAzureMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorQueryResults:
    if data.get("Azure") is not None:
        import capo_observabilityadmin.types.azure_connector_query_results

        return {
            "Azure": capo_observabilityadmin.types.azure_connector_query_results._deserialize_json(
                data["Azure"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ConnectorQueryResults: no recognized variant key")
