"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ComputeConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_neptune_graph.errors import DeserializationError, SerializationError
from capo_neptune_graph.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_session_configuration
    import capo_neptune_graph.types.provisioned_graph_configuration


class ComputeConfigurationProvisionedGraphMember(TypedDict, closed=True):
    provisionedGraph: "capo_neptune_graph.types.provisioned_graph_configuration.ProvisionedGraphConfiguration"


class ComputeConfigurationGraphSessionMember(TypedDict, closed=True):
    graphSession: (
        "capo_neptune_graph.types.graph_session_configuration.GraphSessionConfiguration"
    )


ComputeConfiguration: TypeAlias = (
    ComputeConfigurationProvisionedGraphMember
    | ComputeConfigurationGraphSessionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ComputeConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ComputeConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "provisionedGraph" in value:
        import capo_neptune_graph.types.provisioned_graph_configuration

        return {
            "provisionedGraph": capo_neptune_graph.types.provisioned_graph_configuration._serialize_json(
                value["provisionedGraph"]
            )
        }
    elif "graphSession" in value:
        import capo_neptune_graph.types.graph_session_configuration

        return {
            "graphSession": capo_neptune_graph.types.graph_session_configuration._serialize_json(
                value["graphSession"]
            )
        }
    else:
        raise SerializationError("ComputeConfiguration: no variant present")


def _deserialize_json(data: dict) -> ComputeConfiguration:
    if data.get("provisionedGraph") is not None:
        import capo_neptune_graph.types.provisioned_graph_configuration

        return {
            "provisionedGraph": capo_neptune_graph.types.provisioned_graph_configuration._deserialize_json(
                data["provisionedGraph"]
            )
        }
    elif data.get("graphSession") is not None:
        import capo_neptune_graph.types.graph_session_configuration

        return {
            "graphSession": capo_neptune_graph.types.graph_session_configuration._deserialize_json(
                data["graphSession"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ComputeConfiguration: no recognized variant key")
