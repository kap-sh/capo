"""Generated from Smithy shape ``com.amazonaws.athena#Classification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.name_string
    import capo_athena.types.parameters_map


class Classification(TypedDict, closed=True):
    name: NotRequired["capo_athena.types.name_string.NameString"]
    """<p>The name of the configuration classification.</p>"""
    properties: NotRequired["capo_athena.types.parameters_map.ParametersMap"]
    """<p>A set of properties specified within a configuration classification.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Classification) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "properties" in value:
        import capo_athena.types.parameters_map

        out["Properties"] = capo_athena.types.parameters_map._serialize_json(
            value["properties"]
        )
    return out


def _deserialize_json(data: dict) -> Classification:
    out: Classification = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Properties") is not None:
        import capo_athena.types.parameters_map

        out["properties"] = capo_athena.types.parameters_map._deserialize_json(
            data["Properties"]
        )
    return out
