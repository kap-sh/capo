"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAnalysisRulePolicyV1``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError, SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_rule_aggregation
    import capo_cleanrooms.types.analysis_rule_custom
    import capo_cleanrooms.types.analysis_rule_list


class ConfiguredTableAnalysisRulePolicyV1ListMember(TypedDict, closed=True):
    list: "capo_cleanrooms.types.analysis_rule_list.AnalysisRuleList"


class ConfiguredTableAnalysisRulePolicyV1AggregationMember(TypedDict, closed=True):
    aggregation: (
        "capo_cleanrooms.types.analysis_rule_aggregation.AnalysisRuleAggregation"
    )


class ConfiguredTableAnalysisRulePolicyV1CustomMember(TypedDict, closed=True):
    custom: "capo_cleanrooms.types.analysis_rule_custom.AnalysisRuleCustom"


ConfiguredTableAnalysisRulePolicyV1: TypeAlias = (
    ConfiguredTableAnalysisRulePolicyV1ListMember
    | ConfiguredTableAnalysisRulePolicyV1AggregationMember
    | ConfiguredTableAnalysisRulePolicyV1CustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ConfiguredTableAnalysisRulePolicyV1) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConfiguredTableAnalysisRulePolicyV1: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "list" in value:
        import capo_cleanrooms.types.analysis_rule_list

        return {
            "list": capo_cleanrooms.types.analysis_rule_list._serialize_json(
                value["list"]
            )
        }
    elif "aggregation" in value:
        import capo_cleanrooms.types.analysis_rule_aggregation

        return {
            "aggregation": capo_cleanrooms.types.analysis_rule_aggregation._serialize_json(
                value["aggregation"]
            )
        }
    elif "custom" in value:
        import capo_cleanrooms.types.analysis_rule_custom

        return {
            "custom": capo_cleanrooms.types.analysis_rule_custom._serialize_json(
                value["custom"]
            )
        }
    else:
        raise SerializationError(
            "ConfiguredTableAnalysisRulePolicyV1: no variant present"
        )


def _deserialize_json(data: dict) -> ConfiguredTableAnalysisRulePolicyV1:
    if data.get("list") is not None:
        import capo_cleanrooms.types.analysis_rule_list

        return {
            "list": capo_cleanrooms.types.analysis_rule_list._deserialize_json(
                data["list"]
            )
        }
    elif data.get("aggregation") is not None:
        import capo_cleanrooms.types.analysis_rule_aggregation

        return {
            "aggregation": capo_cleanrooms.types.analysis_rule_aggregation._deserialize_json(
                data["aggregation"]
            )
        }
    elif data.get("custom") is not None:
        import capo_cleanrooms.types.analysis_rule_custom

        return {
            "custom": capo_cleanrooms.types.analysis_rule_custom._deserialize_json(
                data["custom"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ConfiguredTableAnalysisRulePolicyV1: no recognized variant key"
        )
