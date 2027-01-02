"""Generated from Smithy shape ``com.amazonaws.medialive#MulticastSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_multicast_source


class MulticastSettings(TypedDict, closed=True):
    sources: NotRequired[
        "capo_medialive.types.__list_of_multicast_source.__listOfMulticastSource"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MulticastSettings:
    out: MulticastSettings = {}  # type: ignore[typeddict-item]
    if data.get("sources") is not None:
        import capo_medialive.types.__list_of_multicast_source

        out["sources"] = (
            capo_medialive.types.__list_of_multicast_source._deserialize_json(
                data["sources"]
            )
        )
    return out
