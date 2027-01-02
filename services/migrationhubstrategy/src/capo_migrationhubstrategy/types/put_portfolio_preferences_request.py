"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#PutPortfolioPreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_mode
    import capo_migrationhubstrategy.types.application_preferences
    import capo_migrationhubstrategy.types.database_preferences
    import capo_migrationhubstrategy.types.prioritize_business_goals


class PutPortfolioPreferencesRequest(TypedDict, closed=True):
    prioritize_business_goals: NotRequired[
        "capo_migrationhubstrategy.types.prioritize_business_goals.PrioritizeBusinessGoals"
    ]
    """<p> The rank of the business goals based on priority. </p>"""
    application_preferences: NotRequired[
        "capo_migrationhubstrategy.types.application_preferences.ApplicationPreferences"
    ]
    """<p> The transformation preferences for non-database applications. </p>"""
    database_preferences: NotRequired[
        "capo_migrationhubstrategy.types.database_preferences.DatabasePreferences"
    ]
    """<p> The transformation preferences for database applications. </p>"""
    application_mode: NotRequired[
        "capo_migrationhubstrategy.types.application_mode.ApplicationMode"
    ]
    """<p>The classification for application component types.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutPortfolioPreferencesRequest) -> dict:
    out: dict = {}
    if "prioritize_business_goals" in value:
        import capo_migrationhubstrategy.types.prioritize_business_goals

        out["prioritizeBusinessGoals"] = (
            capo_migrationhubstrategy.types.prioritize_business_goals._serialize_json(
                value["prioritize_business_goals"]
            )
        )
    if "application_preferences" in value:
        import capo_migrationhubstrategy.types.application_preferences

        out["applicationPreferences"] = (
            capo_migrationhubstrategy.types.application_preferences._serialize_json(
                value["application_preferences"]
            )
        )
    if "database_preferences" in value:
        import capo_migrationhubstrategy.types.database_preferences

        out["databasePreferences"] = (
            capo_migrationhubstrategy.types.database_preferences._serialize_json(
                value["database_preferences"]
            )
        )
    if "application_mode" in value:
        out["applicationMode"] = value["application_mode"]
    return out
