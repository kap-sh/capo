"""Generated from Smithy shape ``com.amazonaws.appmesh#VirtualGatewayClientPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.virtual_gateway_client_policy_tls


class VirtualGatewayClientPolicy(TypedDict, closed=True):
    tls: NotRequired[
        "capo_app_mesh.types.virtual_gateway_client_policy_tls.VirtualGatewayClientPolicyTls"
    ]
    """<p>A reference to an object that represents a Transport Layer Security (TLS) client policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VirtualGatewayClientPolicy) -> dict:
    out: dict = {}
    if "tls" in value:
        import capo_app_mesh.types.virtual_gateway_client_policy_tls

        out["tls"] = (
            capo_app_mesh.types.virtual_gateway_client_policy_tls._serialize_json(
                value["tls"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VirtualGatewayClientPolicy:
    out: VirtualGatewayClientPolicy = {}  # type: ignore[typeddict-item]
    if data.get("tls") is not None:
        import capo_app_mesh.types.virtual_gateway_client_policy_tls

        out["tls"] = (
            capo_app_mesh.types.virtual_gateway_client_policy_tls._deserialize_json(
                data["tls"]
            )
        )
    return out
