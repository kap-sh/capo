"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteAutomationRuleV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteAutomationRuleV2Request(TypedDict, closed=True):
    identifier: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the V2 automation rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAutomationRuleV2Request) -> dict:
    out: dict = {}
    return out
