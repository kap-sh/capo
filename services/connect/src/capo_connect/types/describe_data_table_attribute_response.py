"""Generated from Smithy shape ``com.amazonaws.connect#DescribeDataTableAttributeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.data_table_attribute


class DescribeDataTableAttributeResponse(TypedDict, closed=True):
    attribute: "capo_connect.types.data_table_attribute.DataTableAttribute"
    """<p>The complete attribute information including configuration, validation rules, lock version, and metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDataTableAttributeResponse:
    out: DescribeDataTableAttributeResponse = {}  # type: ignore[typeddict-item]
    if data.get("Attribute") is not None:
        import capo_connect.types.data_table_attribute

        out["attribute"] = capo_connect.types.data_table_attribute._deserialize_json(
            data["Attribute"]
        )
    else:
        raise DeserializationError(
            "DescribeDataTableAttributeResponse.attribute required"
        )
    return out
