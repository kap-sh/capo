"""Generated from Smithy shape ``com.amazonaws.kafka#VpcConnectivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.vpc_connectivity_client_authentication


class VpcConnectivity(TypedDict, closed=True):
    client_authentication: NotRequired[
        "capo_kafka.types.vpc_connectivity_client_authentication.VpcConnectivityClientAuthentication"
    ]
    """<p>Includes all client authentication information for VPC connectivity.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConnectivity) -> dict:
    out: dict = {}
    if "client_authentication" in value:
        import capo_kafka.types.vpc_connectivity_client_authentication

        out["clientAuthentication"] = (
            capo_kafka.types.vpc_connectivity_client_authentication._serialize_json(
                value["client_authentication"]
            )
        )
    return out


def _deserialize_json(data: dict) -> VpcConnectivity:
    out: VpcConnectivity = {}  # type: ignore[typeddict-item]
    if data.get("clientAuthentication") is not None:
        import capo_kafka.types.vpc_connectivity_client_authentication

        out["client_authentication"] = (
            capo_kafka.types.vpc_connectivity_client_authentication._deserialize_json(
                data["clientAuthentication"]
            )
        )
    return out
