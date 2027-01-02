"""Generated from Smithy shape ``com.amazonaws.ses#SetActiveReceiptRuleSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule_set_name


class SetActiveReceiptRuleSetRequest(TypedDict, closed=True):
    rule_set_name: NotRequired[
        "capo_ses.types.receipt_rule_set_name.ReceiptRuleSetName"
    ]
    """<p>The name of the receipt rule set to make active. Setting this value to null disables all email receiving.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SetActiveReceiptRuleSetRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "rule_set_name" in value:
        pairs.append((f"{key_prefix}RuleSetName", str(value["rule_set_name"])))
