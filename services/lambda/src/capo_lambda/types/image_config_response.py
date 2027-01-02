"""Generated from Smithy shape ``com.amazonaws.lambda#ImageConfigResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.image_config
    import capo_lambda.types.image_config_error


class ImageConfigResponse(TypedDict, closed=True):
    image_config: NotRequired["capo_lambda.types.image_config.ImageConfig"]
    """<p>Configuration values that override the container image Dockerfile.</p>"""
    error: NotRequired["capo_lambda.types.image_config_error.ImageConfigError"]
    """<p>Error response to <code>GetFunctionConfiguration</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImageConfigResponse:
    out: ImageConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("ImageConfig") is not None:
        import capo_lambda.types.image_config

        out["image_config"] = capo_lambda.types.image_config._deserialize_json(
            data["ImageConfig"]
        )
    if data.get("Error") is not None:
        import capo_lambda.types.image_config_error

        out["error"] = capo_lambda.types.image_config_error._deserialize_json(
            data["Error"]
        )
    return out


def _redact_sensitive(value: ImageConfigResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "error" in value:
        import capo_lambda.types.image_config_error

        out["error"] = capo_lambda.types.image_config_error._redact_sensitive(
            value["error"]
        )
    return out
