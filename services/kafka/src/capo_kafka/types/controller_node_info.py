"""Generated from Smithy shape ``com.amazonaws.kafka#ControllerNodeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string


class ControllerNodeInfo(TypedDict, closed=True):
    endpoints: NotRequired["capo_kafka.types.__list_of__string.__listOf__string"]
    """<p>Endpoints for accessing the Controller.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ControllerNodeInfo:
    out: ControllerNodeInfo = {}  # type: ignore[typeddict-item]
    if data.get("endpoints") is not None:
        import capo_kafka.types.__list_of__string

        out["endpoints"] = capo_kafka.types.__list_of__string._deserialize_json(
            data["endpoints"]
        )
    return out
