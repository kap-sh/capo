"""Generated from Smithy shape ``com.amazonaws.xray#IndexingRuleValue``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_xray.errors import DeserializationError
from capo_xray.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_xray.types.probabilistic_rule_value


class IndexingRuleValueProbabilisticMember(TypedDict, closed=True):
    Probabilistic: "capo_xray.types.probabilistic_rule_value.ProbabilisticRuleValue"


IndexingRuleValue: TypeAlias = IndexingRuleValueProbabilisticMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndexingRuleValue:
    if data.get("Probabilistic") is not None:
        import capo_xray.types.probabilistic_rule_value

        return {
            "Probabilistic": capo_xray.types.probabilistic_rule_value._deserialize_json(
                data["Probabilistic"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IndexingRuleValue: no recognized variant key")
