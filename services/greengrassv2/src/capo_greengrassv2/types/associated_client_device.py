"""Generated from Smithy shape ``com.amazonaws.greengrassv2#AssociatedClientDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.io_t_thing_name
    import capo_greengrassv2.types.timestamp


class AssociatedClientDevice(TypedDict, closed=True):
    thing_name: NotRequired["capo_greengrassv2.types.io_t_thing_name.IoTThingName"]
    """<p>The name of the IoT thing that represents the associated client device.</p>"""
    association_timestamp: NotRequired["capo_greengrassv2.types.timestamp.Timestamp"]
    """<p>The time that the client device was associated, expressed in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociatedClientDevice:
    out: AssociatedClientDevice = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("associationTimestamp") is not None:
        import capo_greengrassv2.types.timestamp

        out["association_timestamp"] = (
            capo_greengrassv2.types.timestamp._deserialize_json(
                data["associationTimestamp"]
            )
        )
    return out
