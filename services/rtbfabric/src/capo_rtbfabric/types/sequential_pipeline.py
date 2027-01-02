"""Generated from Smithy shape ``com.amazonaws.rtbfabric#SequentialPipeline``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.flow_module_list


class SequentialPipeline(TypedDict, closed=True):
    modules: "capo_rtbfabric.types.flow_module_list.FlowModuleList"
    """<p>In execution order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SequentialPipeline) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.flow_module_list

    out["modules"] = capo_rtbfabric.types.flow_module_list._serialize_json(
        value["modules"]
    )
    return out


def _deserialize_json(data: dict) -> SequentialPipeline:
    out: SequentialPipeline = {}  # type: ignore[typeddict-item]
    if data.get("modules") is not None:
        import capo_rtbfabric.types.flow_module_list

        out["modules"] = capo_rtbfabric.types.flow_module_list._deserialize_json(
            data["modules"]
        )
    else:
        out["modules"] = []
    return out
