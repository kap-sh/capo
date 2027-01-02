"""Generated from Smithy shape ``com.amazonaws.ivs#GetStreamKeyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.stream_key


class GetStreamKeyResponse(TypedDict, closed=True):
    stream_key: NotRequired["capo_ivs.types.stream_key.StreamKey"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStreamKeyResponse:
    out: GetStreamKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("streamKey") is not None:
        import capo_ivs.types.stream_key

        out["stream_key"] = capo_ivs.types.stream_key._deserialize_json(
            data["streamKey"]
        )
    return out


def _redact_sensitive(value: GetStreamKeyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "stream_key" in value:
        import capo_ivs.types.stream_key

        out["stream_key"] = capo_ivs.types.stream_key._redact_sensitive(
            value["stream_key"]
        )
    return out
