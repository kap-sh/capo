"""Generated from Smithy shape ``com.amazonaws.vpclattice#GetRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.listener_identifier
    import capo_vpc_lattice.types.rule_identifier
    import capo_vpc_lattice.types.service_identifier


class GetRuleRequest(TypedDict, closed=True):
    service_identifier: "capo_vpc_lattice.types.service_identifier.ServiceIdentifier"
    """<p>The ID or ARN of the service.</p>"""
    listener_identifier: "capo_vpc_lattice.types.listener_identifier.ListenerIdentifier"
    """<p>The ID or ARN of the listener.</p>"""
    rule_identifier: "capo_vpc_lattice.types.rule_identifier.RuleIdentifier"
    """<p>The ID or ARN of the listener rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRuleRequest) -> dict:
    out: dict = {}
    return out
