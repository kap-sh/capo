"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAssociationAnalysisRulePolicy``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError, SerializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1


class ConfiguredTableAssociationAnalysisRulePolicyV1Member(TypedDict, closed=True):
    v1: "capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1.ConfiguredTableAssociationAnalysisRulePolicyV1"


ConfiguredTableAssociationAnalysisRulePolicy: TypeAlias = (
    ConfiguredTableAssociationAnalysisRulePolicyV1Member | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ConfiguredTableAssociationAnalysisRulePolicy) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConfiguredTableAssociationAnalysisRulePolicy: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "v1" in value:
        import capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1

        return {
            "v1": capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1._serialize_json(
                value["v1"]
            )
        }
    else:
        raise SerializationError(
            "ConfiguredTableAssociationAnalysisRulePolicy: no variant present"
        )


def _deserialize_json(data: dict) -> ConfiguredTableAssociationAnalysisRulePolicy:
    if data.get("v1") is not None:
        import capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1

        return {
            "v1": capo_cleanrooms.types.configured_table_association_analysis_rule_policy_v1._deserialize_json(
                data["v1"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ConfiguredTableAssociationAnalysisRulePolicy: no recognized variant key"
        )
