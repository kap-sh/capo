"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteCodeSigningConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.code_signing_config_arn


class DeleteCodeSigningConfigRequest(TypedDict, closed=True):
    code_signing_config_arn: (
        "capo_lambda.types.code_signing_config_arn.CodeSigningConfigArn"
    )
    """<p>The The Amazon Resource Name (ARN) of the code signing configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCodeSigningConfigRequest) -> dict:
    out: dict = {}
    return out
