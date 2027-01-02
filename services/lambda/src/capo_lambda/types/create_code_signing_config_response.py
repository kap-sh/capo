"""Generated from Smithy shape ``com.amazonaws.lambda#CreateCodeSigningConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.code_signing_config


class CreateCodeSigningConfigResponse(TypedDict, closed=True):
    code_signing_config: "capo_lambda.types.code_signing_config.CodeSigningConfig"
    """<p>The code signing configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCodeSigningConfigResponse:
    out: CreateCodeSigningConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("CodeSigningConfig") is not None:
        import capo_lambda.types.code_signing_config

        out["code_signing_config"] = (
            capo_lambda.types.code_signing_config._deserialize_json(
                data["CodeSigningConfig"]
            )
        )
    else:
        raise DeserializationError(
            "CreateCodeSigningConfigResponse.code_signing_config required"
        )
    return out
