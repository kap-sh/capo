"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#Table``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.generic_string
    import capo_bcm_data_exports.types.table_name
    import capo_bcm_data_exports.types.table_property_description_list


class Table(TypedDict, closed=True):
    table_name: NotRequired["capo_bcm_data_exports.types.table_name.TableName"]
    """<p>The name of the table.</p>"""
    description: NotRequired["capo_bcm_data_exports.types.generic_string.GenericString"]
    """<p>The description for the table.</p>"""
    table_properties: NotRequired[
        "capo_bcm_data_exports.types.table_property_description_list.TablePropertyDescriptionList"
    ]
    """<p>The properties for the table.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Table:
    out: Table = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("TableProperties") is not None:
        import capo_bcm_data_exports.types.table_property_description_list

        out["table_properties"] = (
            capo_bcm_data_exports.types.table_property_description_list._deserialize_aws_json_1_1(
                data["TableProperties"]
            )
        )
    return out
