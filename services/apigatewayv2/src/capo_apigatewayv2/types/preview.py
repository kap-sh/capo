"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#Preview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.preview_status
    import capo_apigatewayv2.types.status_exception


class Preview(TypedDict, closed=True):
    preview_status: NotRequired["capo_apigatewayv2.types.preview_status.PreviewStatus"]
    """<p>The status of the preview.</p>"""
    preview_url: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>The URL of the preview.</p>"""
    status_exception: NotRequired[
        "capo_apigatewayv2.types.status_exception.StatusException"
    ]
    """<p>The status exception information.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Preview:
    out: Preview = {}  # type: ignore[typeddict-item]
    if data.get("previewStatus") is not None:
        import capo_apigatewayv2.types.preview_status

        out["preview_status"] = (
            capo_apigatewayv2.types.preview_status._deserialize_json(
                data["previewStatus"]
            )
        )
    if data.get("previewUrl") is not None:
        out["preview_url"] = data["previewUrl"]
    if data.get("statusException") is not None:
        import capo_apigatewayv2.types.status_exception

        out["status_exception"] = (
            capo_apigatewayv2.types.status_exception._deserialize_json(
                data["statusException"]
            )
        )
    return out
