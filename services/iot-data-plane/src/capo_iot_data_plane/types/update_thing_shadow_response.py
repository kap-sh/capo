"""Generated from Smithy shape ``com.amazonaws.iotdataplane#UpdateThingShadowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_data_plane.types.json_document


class UpdateThingShadowResponse(TypedDict, closed=True):
    payload: NotRequired["capo_iot_data_plane.types.json_document.JsonDocument"]
    """<p>The state information, in JSON format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateThingShadowResponse:
    out: UpdateThingShadowResponse = {}  # type: ignore[typeddict-item]
    if data.get("payload") is not None:
        import capo_iot_data_plane.types.json_document

        out["payload"] = capo_iot_data_plane.types.json_document._deserialize_json(
            data["payload"]
        )
    return out
