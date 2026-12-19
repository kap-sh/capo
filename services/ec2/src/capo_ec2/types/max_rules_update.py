"""Generated from Smithy shape ``com.amazonaws.ec2#MaxRulesUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.max_rules_update_status_code
    import capo_ec2.types.string


class MaxRulesUpdate(TypedDict, closed=True):
    value: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The requested <code>MaxRules</code> value. This value isn't present if the update removes <code>MaxRules</code> from the security group, or if you set <code>MaxRules</code> when you created the security group.</p>"""
    status: NotRequired[
        "capo_ec2.types.max_rules_update_status_code.MaxRulesUpdateStatusCode"
    ]
    """<p>The status of the update can be one of the following:</p> <ul> <li> <p> <code>modify-in-progress</code>: The update is in progress.</p> </li> <li> <p> <code>modify-complete</code>: The update succeeded.</p> </li> <li> <p> <code>modify-failed</code>: The update failed. For the reason, see <code>message</code>.</p> </li> </ul>"""
    message: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason that the update failed. This value is present only if the status is <code>modify-failed</code>.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: MaxRulesUpdate, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))
    if "status" in value:
        import capo_ec2.types.max_rules_update_status_code

        capo_ec2.types.max_rules_update_status_code.serialize_ec2_query(
            value["status"], pairs, f"{key_prefix}Status"
        )
    if "message" in value:
        pairs.append((f"{key_prefix}Message", str(value["message"])))


def deserialize_ec2_query(el: Element) -> MaxRulesUpdate:
    out: MaxRulesUpdate = {}  # type: ignore[typeddict-item]
    child_value = el.find("value")
    if child_value is not None:
        out["value"] = int(child_value.text or "")
    child_status = el.find("status")
    if child_status is not None:
        import capo_ec2.types.max_rules_update_status_code

        out["status"] = (
            capo_ec2.types.max_rules_update_status_code.deserialize_ec2_query(
                child_status
            )
        )
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out
