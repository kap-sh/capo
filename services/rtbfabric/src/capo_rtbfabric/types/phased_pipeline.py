"""Generated from Smithy shape ``com.amazonaws.rtbfabric#PhasedPipeline``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_phase_list


class PhasedPipeline(TypedDict, closed=True):
    phases: "capo_rtbfabric.types.flow_phase_list.FlowPhaseList"
    """<p>At most 8 modules in total across the phases; more fails with ValidationException.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PhasedPipeline) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.flow_phase_list

    out["phases"] = capo_rtbfabric.types.flow_phase_list._serialize_json(
        value["phases"]
    )
    return out


def _deserialize_json(data: dict) -> PhasedPipeline:
    out: PhasedPipeline = {}  # type: ignore[typeddict-item]
    if data.get("phases") is not None:
        import capo_rtbfabric.types.flow_phase_list

        out["phases"] = capo_rtbfabric.types.flow_phase_list._deserialize_json(
            data["phases"]
        )
    else:
        out["phases"] = []
    return out
