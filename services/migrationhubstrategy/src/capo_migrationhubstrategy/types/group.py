"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#Group``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.group_name
    import capo_migrationhubstrategy.types.string


class Group(TypedDict, closed=True):
    name: NotRequired["capo_migrationhubstrategy.types.group_name.GroupName"]
    """<p> The key of the specific import group. </p>"""
    value: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> The value of the specific import group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Group) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "value" in value:
        out["value"] = value["value"]
    return out
