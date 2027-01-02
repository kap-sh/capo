"""Generated from Smithy shape ``com.amazonaws.securityhub#GetConfigurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class GetConfigurationPolicyRequest(TypedDict, closed=True):
    identifier: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p> The Amazon Resource Name (ARN) or universally unique identifier (UUID) of the configuration policy. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetConfigurationPolicyRequest) -> dict:
    out: dict = {}
    return out
