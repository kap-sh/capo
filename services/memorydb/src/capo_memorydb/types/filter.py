"""Generated from Smithy shape ``com.amazonaws.memorydb#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.filter_name
    import capo_memorydb.types.filter_value_list


class Filter(TypedDict, closed=True):
    name: "capo_memorydb.types.filter_name.FilterName"
    """<p>The property being filtered. For example, UserName.</p>"""
    values: "capo_memorydb.types.filter_value_list.FilterValueList"
    """<p>The property values to filter on. For example, "user-123".</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filter) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_memorydb.types.filter_value_list

    out["Values"] = capo_memorydb.types.filter_value_list._serialize_aws_json_1_1(
        value["values"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Filter) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_memorydb.types.filter_value_list

    out["Values"] = capo_memorydb.types.filter_value_list._serialize_cbor(
        value["values"]
    )
    return out
