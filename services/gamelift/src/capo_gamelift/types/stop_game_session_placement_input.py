"""Generated from Smithy shape ``com.amazonaws.gamelift#StopGameSessionPlacementInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.id_string_model


class StopGameSessionPlacementInput(TypedDict, closed=True):
    placement_id: NotRequired["capo_gamelift.types.id_string_model.IdStringModel"]
    """<p>A unique identifier for a game session placement to stop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopGameSessionPlacementInput) -> dict:
    out: dict = {}
    if "placement_id" in value:
        out["PlacementId"] = value["placement_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopGameSessionPlacementInput) -> dict:
    out: dict = {}
    if "placement_id" in value:
        out["PlacementId"] = value["placement_id"]
    return out
