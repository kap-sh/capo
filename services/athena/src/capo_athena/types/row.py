"""Generated from Smithy shape ``com.amazonaws.athena#Row``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.datum_list


class Row(TypedDict, closed=True):
    data: NotRequired["capo_athena.types.datum_list.datumList"]
    """<p>The data that populates a row in a query result table.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Row) -> dict:
    out: dict = {}
    if "data" in value:
        import capo_athena.types.datum_list

        out["Data"] = capo_athena.types.datum_list.serialize_json(value["data"])
    return out


def deserialize_json(data: dict) -> Row:
    out: Row = {}  # type: ignore[typeddict-item]
    if data.get("Data") is not None:
        import capo_athena.types.datum_list

        out["data"] = capo_athena.types.datum_list.deserialize_json(data["Data"])
    return out
