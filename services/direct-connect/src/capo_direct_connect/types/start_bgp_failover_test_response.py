"""Generated from Smithy shape ``com.amazonaws.directconnect#StartBgpFailoverTestResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.virtual_interface_test_history


class StartBgpFailoverTestResponse(TypedDict, closed=True):
    virtual_interface_test: NotRequired[
        "capo_direct_connect.types.virtual_interface_test_history.VirtualInterfaceTestHistory"
    ]
    """<p>Information about the virtual interface failover test.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartBgpFailoverTestResponse:
    out: StartBgpFailoverTestResponse = {}  # type: ignore[typeddict-item]
    if data.get("virtualInterfaceTest") is not None:
        import capo_direct_connect.types.virtual_interface_test_history

        out["virtual_interface_test"] = (
            capo_direct_connect.types.virtual_interface_test_history._deserialize_aws_json_1_1(
                data["virtualInterfaceTest"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StartBgpFailoverTestResponse:
    out: StartBgpFailoverTestResponse = {}  # type: ignore[typeddict-item]
    if data.get("virtualInterfaceTest") is not None:
        import capo_direct_connect.types.virtual_interface_test_history

        out["virtual_interface_test"] = (
            capo_direct_connect.types.virtual_interface_test_history._deserialize_cbor(
                data["virtualInterfaceTest"]
            )
        )
    return out
