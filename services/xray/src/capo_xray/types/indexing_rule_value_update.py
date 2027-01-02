"""Generated from Smithy shape ``com.amazonaws.xray#IndexingRuleValueUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_xray.errors import SerializationError
from capo_xray.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_xray.types.probabilistic_rule_value_update


class IndexingRuleValueUpdateProbabilisticMember(TypedDict, closed=True):
    Probabilistic: (
        "capo_xray.types.probabilistic_rule_value_update.ProbabilisticRuleValueUpdate"
    )


IndexingRuleValueUpdate: TypeAlias = (
    IndexingRuleValueUpdateProbabilisticMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IndexingRuleValueUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IndexingRuleValueUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Probabilistic" in value:
        import capo_xray.types.probabilistic_rule_value_update

        return {
            "Probabilistic": capo_xray.types.probabilistic_rule_value_update._serialize_json(
                value["Probabilistic"]
            )
        }
    else:
        raise SerializationError("IndexingRuleValueUpdate: no variant present")
