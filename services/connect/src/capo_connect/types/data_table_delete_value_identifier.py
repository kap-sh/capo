"""Generated from Smithy shape ``com.amazonaws.connect#DataTableDeleteValueIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_table_lock_version
    import capo_connect.types.data_table_name
    import capo_connect.types.primary_values_set


class DataTableDeleteValueIdentifier(TypedDict, closed=True):
    primary_values: NotRequired[
        "capo_connect.types.primary_values_set.PrimaryValuesSet"
    ]
    """<p>The identifier's primary values.</p>"""
    attribute_name: "capo_connect.types.data_table_name.DataTableName"
    """<p>The identifier's attribute name.</p>"""
    lock_version: "capo_connect.types.data_table_lock_version.DataTableLockVersion"
    """<p>The identifier's lock version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableDeleteValueIdentifier) -> dict:
    out: dict = {}
    if "primary_values" in value:
        import capo_connect.types.primary_values_set

        out["PrimaryValues"] = capo_connect.types.primary_values_set._serialize_json(
            value["primary_values"]
        )
    out["AttributeName"] = value["attribute_name"]
    import capo_connect.types.data_table_lock_version

    out["LockVersion"] = capo_connect.types.data_table_lock_version._serialize_json(
        value["lock_version"]
    )
    return out
