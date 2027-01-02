"""Generated from Smithy shape ``com.amazonaws.connectcases#TemplateCaseRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.template_rule

TemplateCaseRuleList: TypeAlias = list[
    "capo_connectcases.types.template_rule.TemplateRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateCaseRuleList) -> list:
    import capo_connectcases.types.template_rule

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.template_rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TemplateCaseRuleList:
    import capo_connectcases.types.template_rule

    out: TemplateCaseRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connectcases.types.template_rule._deserialize_json(item))
    return out
