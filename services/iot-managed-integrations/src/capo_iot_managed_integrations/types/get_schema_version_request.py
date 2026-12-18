"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetSchemaVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.schema_version_format
    import capo_iot_managed_integrations.types.schema_version_type
    import capo_iot_managed_integrations.types.schema_versioned_id


class GetSchemaVersionRequest(TypedDict, closed=True):
    type: "capo_iot_managed_integrations.types.schema_version_type.SchemaVersionType"
    """<p>The type of schema version.</p>"""
    schema_versioned_id: (
        "capo_iot_managed_integrations.types.schema_versioned_id.SchemaVersionedId"
    )
    """<p>Schema id with a version specified. If the version is missing, it defaults to latest version.</p>"""
    format: NotRequired[
        "capo_iot_managed_integrations.types.schema_version_format.SchemaVersionFormat"
    ]
    """<p>The format of the schema version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSchemaVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSchemaVersionRequest:
    out: GetSchemaVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_iot_managed_integrations.types.schema_version_type

        out["type"] = (
            capo_iot_managed_integrations.types.schema_version_type.deserialize_json(
                data["Type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_iot_managed_integrations.types.schema_version_type.SchemaVersionType",
            "",
        )
    if data.get("SchemaVersionedId") is not None:
        out["schema_versioned_id"] = data["SchemaVersionedId"]
    else:
        out["schema_versioned_id"] = ""
    if data.get("Format") is not None:
        import capo_iot_managed_integrations.types.schema_version_format

        out["format"] = (
            capo_iot_managed_integrations.types.schema_version_format.deserialize_json(
                data["Format"]
            )
        )
    return out
