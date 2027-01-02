"""Generated from Smithy shape ``com.amazonaws.connect#DeleteDataTableAttributeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.data_table_lock_version


class DeleteDataTableAttributeResponse(TypedDict, closed=True):
    lock_version: "capo_connect.types.data_table_lock_version.DataTableLockVersion"
    """<p>The updated lock version of the data table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteDataTableAttributeResponse:
    out: DeleteDataTableAttributeResponse = {}  # type: ignore[typeddict-item]
    if data.get("LockVersion") is not None:
        import capo_connect.types.data_table_lock_version

        out["lock_version"] = (
            capo_connect.types.data_table_lock_version._deserialize_json(
                data["LockVersion"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteDataTableAttributeResponse.lock_version required"
        )
    return out
