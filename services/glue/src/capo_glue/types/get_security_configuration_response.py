"""Generated from Smithy shape ``com.amazonaws.glue#GetSecurityConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.security_configuration


class GetSecurityConfigurationResponse(TypedDict, closed=True):
    security_configuration: NotRequired[
        "capo_glue.types.security_configuration.SecurityConfiguration"
    ]
    """<p>The requested security configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSecurityConfigurationResponse:
    out: GetSecurityConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityConfiguration") is not None:
        import capo_glue.types.security_configuration

        out["security_configuration"] = (
            capo_glue.types.security_configuration._deserialize_aws_json_1_1(
                data["SecurityConfiguration"]
            )
        )
    return out
