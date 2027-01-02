"""Generated from Smithy shape ``com.amazonaws.securityhub#PropagatingVgwSetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class PropagatingVgwSetDetails(TypedDict, closed=True):
    gateway_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The ID of the virtual private gateway. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PropagatingVgwSetDetails) -> dict:
    out: dict = {}
    if "gateway_id" in value:
        out["GatewayId"] = value["gateway_id"]
    return out


def _deserialize_json(data: dict) -> PropagatingVgwSetDetails:
    out: PropagatingVgwSetDetails = {}  # type: ignore[typeddict-item]
    if data.get("GatewayId") is not None:
        out["gateway_id"] = data["GatewayId"]
    return out
