"""Generated from Smithy shape ``com.amazonaws.xray#AnomalousService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.service_id


class AnomalousService(TypedDict, closed=True):
    service_id: NotRequired["capo_xray.types.service_id.ServiceId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalousService:
    out: AnomalousService = {}  # type: ignore[typeddict-item]
    if data.get("ServiceId") is not None:
        import capo_xray.types.service_id

        out["service_id"] = capo_xray.types.service_id._deserialize_json(
            data["ServiceId"]
        )
    return out
