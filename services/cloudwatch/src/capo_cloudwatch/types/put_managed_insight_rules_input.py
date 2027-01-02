"""Generated from Smithy shape ``com.amazonaws.cloudwatch#PutManagedInsightRulesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.managed_rules


class PutManagedInsightRulesInput(TypedDict, closed=True):
    managed_rules: NotRequired["capo_cloudwatch.types.managed_rules.ManagedRules"]
    """<p> A list of <code>ManagedRules</code> to enable. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutManagedInsightRulesInput) -> dict:
    out: dict = {}
    if "managed_rules" in value:
        import capo_cloudwatch.types.managed_rules

        out["ManagedRules"] = (
            capo_cloudwatch.types.managed_rules._serialize_aws_json_1_0(
                value["managed_rules"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: PutManagedInsightRulesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "managed_rules" in value:
        import capo_cloudwatch.types.managed_rules

        capo_cloudwatch.types.managed_rules._serialize_query(
            value["managed_rules"], pairs, f"{key_prefix}ManagedRules"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PutManagedInsightRulesInput) -> dict:
    out: dict = {}
    if "managed_rules" in value:
        import capo_cloudwatch.types.managed_rules

        out["ManagedRules"] = capo_cloudwatch.types.managed_rules._serialize_cbor(
            value["managed_rules"]
        )
    return out
