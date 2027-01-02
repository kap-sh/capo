"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#TablePropertyDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.generic_string
    import capo_bcm_data_exports.types.generic_string_list


class TablePropertyDescription(TypedDict, closed=True):
    name: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The name of the table.</p>"""
    valid_values: NotRequired[
        "capo_bcm_data_exports.types.generic_string_list.GenericStringList"
    ]
    """<p>The valid values for the table.</p>"""
    default_value: NotRequired[
        "capo_bcm_data_exports.types.generic_string.GenericString"
    ]
    """<p>The default value for the table.</p>"""
    description: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The description for the table.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TablePropertyDescription:
    out: TablePropertyDescription = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ValidValues") is not None:
        import capo_bcm_data_exports.types.generic_string_list

        out["valid_values"] = (
            capo_bcm_data_exports.types.generic_string_list._deserialize_aws_json_1_1(
                data["ValidValues"]
            )
        )
    if data.get("DefaultValue") is not None:
        out["default_value"] = data["DefaultValue"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
