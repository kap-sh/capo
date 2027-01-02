"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#GetPortfolioPreferencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_mode
    import capo_migrationhubstrategy.types.application_preferences
    import capo_migrationhubstrategy.types.database_preferences
    import capo_migrationhubstrategy.types.prioritize_business_goals


class GetPortfolioPreferencesResponse(TypedDict, closed=True):
    prioritize_business_goals: NotRequired[
        "capo_migrationhubstrategy.types.prioritize_business_goals.PrioritizeBusinessGoals"
    ]
    """<p> The rank of business goals based on priority. </p>"""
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
def _deserialize_json(data: dict) -> GetPortfolioPreferencesResponse:
    out: GetPortfolioPreferencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("prioritizeBusinessGoals") is not None:
        import capo_migrationhubstrategy.types.prioritize_business_goals

        out["prioritize_business_goals"] = (
            capo_migrationhubstrategy.types.prioritize_business_goals._deserialize_json(
                data["prioritizeBusinessGoals"]
            )
        )
    if data.get("applicationPreferences") is not None:
        import capo_migrationhubstrategy.types.application_preferences

        out["application_preferences"] = (
            capo_migrationhubstrategy.types.application_preferences._deserialize_json(
                data["applicationPreferences"]
            )
        )
    if data.get("databasePreferences") is not None:
        import capo_migrationhubstrategy.types.database_preferences

        out["database_preferences"] = (
            capo_migrationhubstrategy.types.database_preferences._deserialize_json(
                data["databasePreferences"]
            )
        )
    if data.get("applicationMode") is not None:
        out["application_mode"] = data["applicationMode"]
    return out
