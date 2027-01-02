"""Generated from Smithy shape ``com.amazonaws.securityhub#ListSecurityControlDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.security_control_definitions


class ListSecurityControlDefinitionsResponse(TypedDict, closed=True):
    security_control_definitions: NotRequired[
        "capo_securityhub.types.security_control_definitions.SecurityControlDefinitions"
    ]
    """<p> An array of controls that apply to the specified standard. </p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p> A pagination parameter that's included in the response only if it was included in the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityControlDefinitionsResponse:
    out: ListSecurityControlDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SecurityControlDefinitions") is not None:
        import capo_securityhub.types.security_control_definitions

        out["security_control_definitions"] = (
            capo_securityhub.types.security_control_definitions._deserialize_json(
                data["SecurityControlDefinitions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
