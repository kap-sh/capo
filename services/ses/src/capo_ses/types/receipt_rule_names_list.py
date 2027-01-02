"""Generated from Smithy shape ``com.amazonaws.ses#ReceiptRuleNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ses.types.receipt_rule_name

ReceiptRuleNamesList: TypeAlias = list[
    "capo_ses.types.receipt_rule_name.ReceiptRuleName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ReceiptRuleNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ReceiptRuleNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
