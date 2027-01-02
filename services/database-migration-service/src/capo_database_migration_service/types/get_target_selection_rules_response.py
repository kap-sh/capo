"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#GetTargetSelectionRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class GetTargetSelectionRulesResponse(TypedDict, closed=True):
    target_selection_rules: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The JSON string representing the counterpart selection rules in the target.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTargetSelectionRulesResponse:
    out: GetTargetSelectionRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TargetSelectionRules") is not None:
        out["target_selection_rules"] = data["TargetSelectionRules"]
    return out
