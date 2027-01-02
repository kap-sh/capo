"""Generated from Smithy shape ``com.amazonaws.medialive#SrtSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_srt_caller_source_request
    import capo_medialive.types.srt_listener_settings_request


class SrtSettingsRequest(TypedDict, closed=True):
    srt_caller_sources: NotRequired[
        "capo_medialive.types.__list_of_srt_caller_source_request.__listOfSrtCallerSourceRequest"
    ]
    srt_listener_settings: NotRequired[
        "capo_medialive.types.srt_listener_settings_request.SrtListenerSettingsRequest"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: SrtSettingsRequest) -> dict:
    out: dict = {}
    if "srt_caller_sources" in value:
        import capo_medialive.types.__list_of_srt_caller_source_request

        out["srtCallerSources"] = (
            capo_medialive.types.__list_of_srt_caller_source_request._serialize_json(
                value["srt_caller_sources"]
            )
        )
    if "srt_listener_settings" in value:
        import capo_medialive.types.srt_listener_settings_request

        out["srtListenerSettings"] = (
            capo_medialive.types.srt_listener_settings_request._serialize_json(
                value["srt_listener_settings"]
            )
        )
    return out
