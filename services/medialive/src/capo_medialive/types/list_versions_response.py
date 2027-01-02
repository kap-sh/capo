"""Generated from Smithy shape ``com.amazonaws.medialive#ListVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_channel_engine_version_response


class ListVersionsResponse(TypedDict, closed=True):
    versions: NotRequired[
        "capo_medialive.types.__list_of_channel_engine_version_response.__listOfChannelEngineVersionResponse"
    ]
    """List of engine versions that are available for this AWS account."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVersionsResponse:
    out: ListVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("versions") is not None:
        import capo_medialive.types.__list_of_channel_engine_version_response

        out["versions"] = (
            capo_medialive.types.__list_of_channel_engine_version_response._deserialize_json(
                data["versions"]
            )
        )
    return out
