"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ThemeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme_values_list


class ThemeValue(TypedDict, closed=True):
    value: NotRequired["str"]
    """<p>The value of a theme property.</p>"""
    children: NotRequired[
        "capo_amplifyuibuilder.types.theme_values_list.ThemeValuesList"
    ]
    """<p>A list of key-value pairs that define the theme's properties.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ThemeValue) -> dict:
    out: dict = {}
    if "value" in value:
        out["value"] = value["value"]
    if "children" in value:
        import capo_amplifyuibuilder.types.theme_values_list

        out["children"] = capo_amplifyuibuilder.types.theme_values_list._serialize_json(
            value["children"]
        )
    return out


def _deserialize_json(data: dict) -> ThemeValue:
    out: ThemeValue = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("children") is not None:
        import capo_amplifyuibuilder.types.theme_values_list

        out["children"] = (
            capo_amplifyuibuilder.types.theme_values_list._deserialize_json(
                data["children"]
            )
        )
    return out
