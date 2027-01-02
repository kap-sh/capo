"""Generated from Smithy shape ``com.amazonaws.rbin#LockRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.lock_configuration
    import capo_rbin.types.rule_identifier


class LockRuleRequest(TypedDict, closed=True):
    identifier: "capo_rbin.types.rule_identifier.RuleIdentifier"
    """<p>The unique ID of the retention rule.</p>"""
    lock_configuration: "capo_rbin.types.lock_configuration.LockConfiguration"
    """<p>Information about the retention rule lock configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LockRuleRequest) -> dict:
    out: dict = {}
    import capo_rbin.types.lock_configuration

    out["LockConfiguration"] = capo_rbin.types.lock_configuration._serialize_json(
        value["lock_configuration"]
    )
    return out
