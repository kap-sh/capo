"""Generated from Smithy shape ``com.amazonaws.directconnect#CreateTransitVirtualInterfaceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.virtual_interface


class CreateTransitVirtualInterfaceResult(TypedDict, closed=True):
    virtual_interface: NotRequired[
        "capo_direct_connect.types.virtual_interface.VirtualInterface"
    ]
    """<p>Information about a virtual interface.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTransitVirtualInterfaceResult:
    out: CreateTransitVirtualInterfaceResult = {}  # type: ignore[typeddict-item]
    if data.get("virtualInterface") is not None:
        import capo_direct_connect.types.virtual_interface

        out["virtual_interface"] = (
            capo_direct_connect.types.virtual_interface._deserialize_aws_json_1_1(
                data["virtualInterface"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateTransitVirtualInterfaceResult:
    out: CreateTransitVirtualInterfaceResult = {}  # type: ignore[typeddict-item]
    if data.get("virtualInterface") is not None:
        import capo_direct_connect.types.virtual_interface

        out["virtual_interface"] = (
            capo_direct_connect.types.virtual_interface._deserialize_cbor(
                data["virtualInterface"]
            )
        )
    return out
