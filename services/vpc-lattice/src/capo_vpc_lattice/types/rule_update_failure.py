"""Generated from Smithy shape ``com.amazonaws.vpclattice#RuleUpdateFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.failure_code
    import capo_vpc_lattice.types.failure_message
    import capo_vpc_lattice.types.rule_identifier


class RuleUpdateFailure(TypedDict, closed=True):
    rule_identifier: NotRequired[
        "capo_vpc_lattice.types.rule_identifier.RuleIdentifier"
    ]
    """<p>The ID or ARN of the rule.</p>"""
    failure_code: NotRequired["capo_vpc_lattice.types.failure_code.FailureCode"]
    """<p>The failure code.</p>"""
    failure_message: NotRequired[
        "capo_vpc_lattice.types.failure_message.FailureMessage"
    ]
    """<p>The failure message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleUpdateFailure:
    out: RuleUpdateFailure = {}  # type: ignore[typeddict-item]
    if data.get("ruleIdentifier") is not None:
        out["rule_identifier"] = data["ruleIdentifier"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out
