"""Generated from Smithy shape ``com.amazonaws.connect#DescribeContactFlowModuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module


class DescribeContactFlowModuleResponse(TypedDict, closed=True):
    contact_flow_module: NotRequired[
        "capo_connect.types.contact_flow_module.ContactFlowModule"
    ]
    """<p>Information about the flow module.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeContactFlowModuleResponse:
    out: DescribeContactFlowModuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModule") is not None:
        import capo_connect.types.contact_flow_module

        out["contact_flow_module"] = (
            capo_connect.types.contact_flow_module._deserialize_json(
                data["ContactFlowModule"]
            )
        )
    return out
