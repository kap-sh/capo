"""Generated from Smithy shape ``com.amazonaws.qconnect#GetQuickResponseResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.quick_response_data


class GetQuickResponseResponse(TypedDict, closed=True):
    quick_response: NotRequired[
        "capo_qconnect.types.quick_response_data.QuickResponseData"
    ]
    """<p>The quick response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetQuickResponseResponse:
    out: GetQuickResponseResponse = {}  # type: ignore[typeddict-item]
    if data.get("quickResponse") is not None:
        import capo_qconnect.types.quick_response_data

        out["quick_response"] = (
            capo_qconnect.types.quick_response_data._deserialize_json(
                data["quickResponse"]
            )
        )
    return out


def _redact_sensitive(value: GetQuickResponseResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "quick_response" in value:
        import capo_qconnect.types.quick_response_data

        out["quick_response"] = (
            capo_qconnect.types.quick_response_data._redact_sensitive(
                value["quick_response"]
            )
        )
    return out
