"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FlowPipeline``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError, SerializationError
from capo_rtbfabric.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_rtbfabric.types.phased_pipeline
    import capo_rtbfabric.types.sequential_pipeline


class FlowPipelineSequentialMember(TypedDict, closed=True):
    sequential: "capo_rtbfabric.types.sequential_pipeline.SequentialPipeline"


class FlowPipelinePhasedMember(TypedDict, closed=True):
    phased: "capo_rtbfabric.types.phased_pipeline.PhasedPipeline"


FlowPipeline: TypeAlias = (
    FlowPipelineSequentialMember | FlowPipelinePhasedMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: FlowPipeline) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FlowPipeline: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sequential" in value:
        import capo_rtbfabric.types.sequential_pipeline

        return {
            "sequential": capo_rtbfabric.types.sequential_pipeline._serialize_json(
                value["sequential"]
            )
        }
    elif "phased" in value:
        import capo_rtbfabric.types.phased_pipeline

        return {
            "phased": capo_rtbfabric.types.phased_pipeline._serialize_json(
                value["phased"]
            )
        }
    else:
        raise SerializationError("FlowPipeline: no variant present")


def _deserialize_json(data: dict) -> FlowPipeline:
    if data.get("sequential") is not None:
        import capo_rtbfabric.types.sequential_pipeline

        return {
            "sequential": capo_rtbfabric.types.sequential_pipeline._deserialize_json(
                data["sequential"]
            )
        }
    elif data.get("phased") is not None:
        import capo_rtbfabric.types.phased_pipeline

        return {
            "phased": capo_rtbfabric.types.phased_pipeline._deserialize_json(
                data["phased"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FlowPipeline: no recognized variant key")
