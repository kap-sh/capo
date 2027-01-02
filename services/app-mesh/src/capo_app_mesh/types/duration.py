"""Generated from Smithy shape ``com.amazonaws.appmesh#Duration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_app_mesh.types.duration_unit
    import capo_app_mesh.types.duration_value


class Duration(TypedDict, closed=True):
    value: NotRequired["capo_app_mesh.types.duration_value.DurationValue"]
    """<p>A number of time units.</p>"""
    unit: NotRequired["capo_app_mesh.types.duration_unit.DurationUnit"]
    """<p>A unit of time.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Duration) -> dict:
    out: dict = {}
    if "value" in value:
        out["value"] = value["value"]
    if "unit" in value:
        out["unit"] = value["unit"]
    return out


def _deserialize_json(data: dict) -> Duration:
    out: Duration = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    return out
