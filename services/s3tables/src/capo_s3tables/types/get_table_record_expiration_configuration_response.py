"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableRecordExpirationConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3tables.errors import DeserializationError

if TYPE_CHECKING:
    import capo_s3tables.types.table_record_expiration_configuration_value


class GetTableRecordExpirationConfigurationResponse(TypedDict, closed=True):
    configuration: "capo_s3tables.types.table_record_expiration_configuration_value.TableRecordExpirationConfigurationValue"
    """<p>The record expiration configuration for the table, including the status and retention settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTableRecordExpirationConfigurationResponse:
    out: GetTableRecordExpirationConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_s3tables.types.table_record_expiration_configuration_value

        out["configuration"] = (
            capo_s3tables.types.table_record_expiration_configuration_value._deserialize_json(
                data["configuration"]
            )
        )
    else:
        raise DeserializationError(
            "GetTableRecordExpirationConfigurationResponse.configuration required"
        )
    return out
