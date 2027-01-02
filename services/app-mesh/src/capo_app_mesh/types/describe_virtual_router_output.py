"""Generated from Smithy shape ``com.amazonaws.appmesh#DescribeVirtualRouterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_app_mesh.errors import DeserializationError

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_router_data


class DescribeVirtualRouterOutput(TypedDict, closed=True):
    virtual_router: "capo_app_mesh.types.virtual_router_data.VirtualRouterData"
    """<p>The full description of your virtual router.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVirtualRouterOutput:
    out: DescribeVirtualRouterOutput = {}  # type: ignore[typeddict-item]
    if data.get("virtualRouter") is not None:
        import capo_app_mesh.types.virtual_router_data

        out["virtual_router"] = (
            capo_app_mesh.types.virtual_router_data._deserialize_json(
                data["virtualRouter"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeVirtualRouterOutput.virtual_router required"
        )
    return out
