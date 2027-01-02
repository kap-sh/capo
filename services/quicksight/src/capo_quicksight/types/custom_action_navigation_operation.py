"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomActionNavigationOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.local_navigation_configuration


class CustomActionNavigationOperation(TypedDict, closed=True):
    local_navigation_configuration: NotRequired[
        "capo_quicksight.types.local_navigation_configuration.LocalNavigationConfiguration"
    ]
    """<p>The configuration that chooses the navigation target.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomActionNavigationOperation) -> dict:
    out: dict = {}
    if "local_navigation_configuration" in value:
        import capo_quicksight.types.local_navigation_configuration

        out["LocalNavigationConfiguration"] = (
            capo_quicksight.types.local_navigation_configuration._serialize_json(
                value["local_navigation_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CustomActionNavigationOperation:
    out: CustomActionNavigationOperation = {}  # type: ignore[typeddict-item]
    if data.get("LocalNavigationConfiguration") is not None:
        import capo_quicksight.types.local_navigation_configuration

        out["local_navigation_configuration"] = (
            capo_quicksight.types.local_navigation_configuration._deserialize_json(
                data["LocalNavigationConfiguration"]
            )
        )
    return out
