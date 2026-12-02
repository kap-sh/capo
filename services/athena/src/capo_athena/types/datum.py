"""Generated from Smithy shape ``com.amazonaws.athena#Datum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.datum_string


class Datum(TypedDict, closed=True):
    var_char_value: NotRequired["capo_athena.types.datum_string.datumString"]
    """<p>The value of the datum.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Datum) -> dict:
    out: dict = {}
    if "var_char_value" in value:
        out["VarCharValue"] = value["var_char_value"]
    return out


def deserialize_json(data: dict) -> Datum:
    out: Datum = {}  # type: ignore[typeddict-item]
    if data.get("VarCharValue") is not None:
        out["var_char_value"] = data["VarCharValue"]
    return out
