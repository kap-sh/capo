"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ApplicationPreferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.management_preference


class ApplicationPreferences(TypedDict, closed=True):
    management_preference: NotRequired[
        "capo_migrationhubstrategy.types.management_preference.ManagementPreference"
    ]
    """<p> Application preferences that you specify to prefer managed environment. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationPreferences) -> dict:
    out: dict = {}
    if "management_preference" in value:
        import capo_migrationhubstrategy.types.management_preference

        out["managementPreference"] = (
            capo_migrationhubstrategy.types.management_preference._serialize_json(
                value["management_preference"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ApplicationPreferences:
    out: ApplicationPreferences = {}  # type: ignore[typeddict-item]
    if data.get("managementPreference") is not None:
        import capo_migrationhubstrategy.types.management_preference

        out["management_preference"] = (
            capo_migrationhubstrategy.types.management_preference._deserialize_json(
                data["managementPreference"]
            )
        )
    return out
