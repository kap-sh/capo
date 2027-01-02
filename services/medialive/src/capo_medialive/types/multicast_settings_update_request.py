"""Generated from Smithy shape ``com.amazonaws.medialive#MulticastSettingsUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_multicast_source_update_request


class MulticastSettingsUpdateRequest(TypedDict, closed=True):
    sources: NotRequired[
        "capo_medialive.types.__list_of_multicast_source_update_request.__listOfMulticastSourceUpdateRequest"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: MulticastSettingsUpdateRequest) -> dict:
    out: dict = {}
    if "sources" in value:
        import capo_medialive.types.__list_of_multicast_source_update_request

        out["sources"] = (
            capo_medialive.types.__list_of_multicast_source_update_request._serialize_json(
                value["sources"]
            )
        )
    return out
