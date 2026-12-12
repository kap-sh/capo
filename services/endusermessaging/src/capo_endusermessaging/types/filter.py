"""Generated from Smithy shape ``com.amazonaws.endusermessaging#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.filter_name
    import capo_endusermessaging.types.filter_value_list


class Filter(TypedDict, closed=True):
    name: "capo_endusermessaging.types.filter_name.FilterName"
    """<p>The name of the filter. Each list operation documents the names that it supports.</p>"""
    values: "capo_endusermessaging.types.filter_value_list.FilterValueList"
    """<p>The values to filter on.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Filter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_endusermessaging.types.filter_value_list

    out["values"] = capo_endusermessaging.types.filter_value_list.serialize_json(
        value["values"]
    )
    return out


def deserialize_json(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("values") is not None:
        import capo_endusermessaging.types.filter_value_list

        out["values"] = capo_endusermessaging.types.filter_value_list.deserialize_json(
            data["values"]
        )
    else:
        out["values"] = []
    return out
