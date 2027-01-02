"""Generated from Smithy shape ``com.amazonaws.codepipeline#ListRuleTypesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.aws_region_name
    import capo_codepipeline.types.rule_owner


class ListRuleTypesInput(TypedDict, closed=True):
    rule_owner_filter: NotRequired["capo_codepipeline.types.rule_owner.RuleOwner"]
    """<p>The rule owner to filter on.</p>"""
    region_filter: NotRequired["capo_codepipeline.types.aws_region_name.AWSRegionName"]
    """<p>The rule Region to filter on.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListRuleTypesInput) -> dict:
    out: dict = {}
    if "rule_owner_filter" in value:
        import capo_codepipeline.types.rule_owner

        out["ruleOwnerFilter"] = (
            capo_codepipeline.types.rule_owner._serialize_aws_json_1_1(
                value["rule_owner_filter"]
            )
        )
    if "region_filter" in value:
        out["regionFilter"] = value["region_filter"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListRuleTypesInput) -> dict:
    out: dict = {}
    if "rule_owner_filter" in value:
        import capo_codepipeline.types.rule_owner

        out["ruleOwnerFilter"] = capo_codepipeline.types.rule_owner._serialize_cbor(
            value["rule_owner_filter"]
        )
    if "region_filter" in value:
        out["regionFilter"] = value["region_filter"]
    return out
