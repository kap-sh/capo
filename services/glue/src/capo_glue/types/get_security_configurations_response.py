"""Generated from Smithy shape ``com.amazonaws.glue#GetSecurityConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.security_configuration_list


class GetSecurityConfigurationsResponse(TypedDict, closed=True):
    security_configurations: NotRequired[
        "capo_glue.types.security_configuration_list.SecurityConfigurationList"
    ]
    """<p>A list of security configurations.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if there are more security configurations to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSecurityConfigurationsResponse:
    out: GetSecurityConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityConfigurations") is not None:
        import capo_glue.types.security_configuration_list

        out["security_configurations"] = (
            capo_glue.types.security_configuration_list._deserialize_aws_json_1_1(
                data["SecurityConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
