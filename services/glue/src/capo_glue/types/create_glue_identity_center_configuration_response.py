"""Generated from Smithy shape ``com.amazonaws.glue#CreateGlueIdentityCenterConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.application_arn


class CreateGlueIdentityCenterConfigurationResponse(TypedDict, closed=True):
    application_arn: NotRequired["capo_glue.types.application_arn.ApplicationArn"]
    """<p>The Amazon Resource Name (ARN) of the Identity Center application that was created for the Glue configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> CreateGlueIdentityCenterConfigurationResponse:
    out: CreateGlueIdentityCenterConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationArn") is not None:
        out["application_arn"] = data["ApplicationArn"]
    return out
