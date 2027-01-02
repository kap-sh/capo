"""Generated from Smithy shape ``com.amazonaws.connect#DescribeContactFlowModuleAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module_alias_info


class DescribeContactFlowModuleAliasResponse(TypedDict, closed=True):
    contact_flow_module_alias: NotRequired[
        "capo_connect.types.contact_flow_module_alias_info.ContactFlowModuleAliasInfo"
    ]
    """<p>Information about the flow module alias.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeContactFlowModuleAliasResponse:
    out: DescribeContactFlowModuleAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModuleAlias") is not None:
        import capo_connect.types.contact_flow_module_alias_info

        out["contact_flow_module_alias"] = (
            capo_connect.types.contact_flow_module_alias_info._deserialize_json(
                data["ContactFlowModuleAlias"]
            )
        )
    return out
