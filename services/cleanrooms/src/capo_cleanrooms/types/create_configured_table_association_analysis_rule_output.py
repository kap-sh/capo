"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CreateConfiguredTableAssociationAnalysisRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association_analysis_rule


class CreateConfiguredTableAssociationAnalysisRuleOutput(TypedDict, closed=True):
    analysis_rule: "capo_cleanrooms.types.configured_table_association_analysis_rule.ConfiguredTableAssociationAnalysisRule"
    """<p>The analysis rule for the conﬁgured table association. In the console, the <code>ConfiguredTableAssociationAnalysisRule</code> is referred to as the <i>collaboration analysis rule</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConfiguredTableAssociationAnalysisRuleOutput:
    out: CreateConfiguredTableAssociationAnalysisRuleOutput = {}  # type: ignore[typeddict-item]
    if data.get("analysisRule") is not None:
        import capo_cleanrooms.types.configured_table_association_analysis_rule

        out["analysis_rule"] = (
            capo_cleanrooms.types.configured_table_association_analysis_rule._deserialize_json(
                data["analysisRule"]
            )
        )
    else:
        raise DeserializationError(
            "CreateConfiguredTableAssociationAnalysisRuleOutput.analysis_rule required"
        )
    return out
