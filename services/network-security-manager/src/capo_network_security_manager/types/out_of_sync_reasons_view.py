"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#OutOfSyncReasonsView``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_network_security_manager.errors import (
    DeserializationError,
)
from capo_network_security_manager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_network_security_manager.types.not_visible_marker
    import capo_network_security_manager.types.out_of_sync_reasons


class OutOfSyncReasonsViewReasonsMember(TypedDict, closed=True):
    reasons: "capo_network_security_manager.types.out_of_sync_reasons.OutOfSyncReasons"


class OutOfSyncReasonsViewNotVisibleMember(TypedDict, closed=True):
    notVisible: (
        "capo_network_security_manager.types.not_visible_marker.NotVisibleMarker"
    )


OutOfSyncReasonsView: TypeAlias = (
    OutOfSyncReasonsViewReasonsMember
    | OutOfSyncReasonsViewNotVisibleMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OutOfSyncReasonsView:
    if data.get("reasons") is not None:
        import capo_network_security_manager.types.out_of_sync_reasons

        return {
            "reasons": capo_network_security_manager.types.out_of_sync_reasons._deserialize_json(
                data["reasons"]
            )
        }
    elif data.get("notVisible") is not None:
        import capo_network_security_manager.types.not_visible_marker

        return {
            "notVisible": capo_network_security_manager.types.not_visible_marker._deserialize_json(
                data["notVisible"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OutOfSyncReasonsView: no recognized variant key")
