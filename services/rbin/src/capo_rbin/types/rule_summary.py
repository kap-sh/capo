"""Generated from Smithy shape ``com.amazonaws.rbin#RuleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.description
    import capo_rbin.types.lock_state
    import capo_rbin.types.retention_period
    import capo_rbin.types.rule_arn
    import capo_rbin.types.rule_identifier


class RuleSummary(TypedDict, closed=True):
    identifier: NotRequired["capo_rbin.types.rule_identifier.RuleIdentifier"]
    """<p>The unique ID of the retention rule.</p>"""
    description: NotRequired["capo_rbin.types.description.Description"]
    """<p>The retention rule description.</p>"""
    retention_period: NotRequired["capo_rbin.types.retention_period.RetentionPeriod"]
    """<p>Information about the retention period for which the retention rule is to retain resources.</p>"""
    lock_state: NotRequired["capo_rbin.types.lock_state.LockState"]
    """<p>[Region-level retention rules only] The lock state for the retention rule.</p> <ul> <li> <p> <code>locked</code> - The retention rule is locked and can't be modified or deleted.</p> </li> <li> <p> <code>pending_unlock</code> - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.</p> </li> <li> <p> <code>unlocked</code> - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.</p> </li> <li> <p> <code>null</code> - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the <code>locked</code> and <code>unlocked</code> states only; it can never transition back to <code>null</code>.</p> </li> </ul>"""
    rule_arn: NotRequired["capo_rbin.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the retention rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RuleSummary:
    out: RuleSummary = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RetentionPeriod") is not None:
        import capo_rbin.types.retention_period

        out["retention_period"] = capo_rbin.types.retention_period._deserialize_json(
            data["RetentionPeriod"]
        )
    if data.get("LockState") is not None:
        import capo_rbin.types.lock_state

        out["lock_state"] = capo_rbin.types.lock_state._deserialize_json(
            data["LockState"]
        )
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    return out
