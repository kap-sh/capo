"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConfiguredTableAssociationAnalysisRuleList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.allowed_additional_analyses
    import capo_cleanrooms.types.allowed_result_receivers


class ConfiguredTableAssociationAnalysisRuleList(TypedDict, closed=True):
    allowed_result_receivers: NotRequired[
        "capo_cleanrooms.types.allowed_result_receivers.AllowedResultReceivers"
    ]
    """<p> The list of collaboration members who are allowed to receive results of queries run with this configured table.</p>"""
    allowed_additional_analyses: NotRequired[
        "capo_cleanrooms.types.allowed_additional_analyses.AllowedAdditionalAnalyses"
    ]
    """<p> The list of resources or wildcards (ARNs) that are allowed to perform additional analysis on query output.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConfiguredTableAssociationAnalysisRuleList) -> dict:
    out: dict = {}
    if "allowed_result_receivers" in value:
        import capo_cleanrooms.types.allowed_result_receivers

        out["allowedResultReceivers"] = (
            capo_cleanrooms.types.allowed_result_receivers._serialize_json(
                value["allowed_result_receivers"]
            )
        )
    if "allowed_additional_analyses" in value:
        import capo_cleanrooms.types.allowed_additional_analyses

        out["allowedAdditionalAnalyses"] = (
            capo_cleanrooms.types.allowed_additional_analyses._serialize_json(
                value["allowed_additional_analyses"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ConfiguredTableAssociationAnalysisRuleList:
    out: ConfiguredTableAssociationAnalysisRuleList = {}  # type: ignore[typeddict-item]
    if data.get("allowedResultReceivers") is not None:
        import capo_cleanrooms.types.allowed_result_receivers

        out["allowed_result_receivers"] = (
            capo_cleanrooms.types.allowed_result_receivers._deserialize_json(
                data["allowedResultReceivers"]
            )
        )
    if data.get("allowedAdditionalAnalyses") is not None:
        import capo_cleanrooms.types.allowed_additional_analyses

        out["allowed_additional_analyses"] = (
            capo_cleanrooms.types.allowed_additional_analyses._deserialize_json(
                data["allowedAdditionalAnalyses"]
            )
        )
    return out
