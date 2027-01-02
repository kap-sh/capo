"""Generated from Smithy shape ``com.amazonaws.context#DataSourceReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError

if TYPE_CHECKING:
    import capo_context.types.connection_type
    import capo_context.types.data_source_location


class DataSourceReference(TypedDict, closed=True):
    type: "capo_context.types.connection_type.ConnectionType"
    """<p>The kind of data source.</p> <p>Valid values:</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog, or an AWS Glue connection that fronts a federated AWS data source.</p> </li> <li> <p> <code>BEDROCK_KNOWLEDGE_BASE</code> - An Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATABRICKS</code> - A Databricks third-party catalog.</p> </li> <li> <p> <code>SNOWFLAKE</code> - A Snowflake third-party catalog.</p> </li> </ul>"""
    location: "capo_context.types.data_source_location.DataSourceLocation"
    """<p>Where the data source lives. For this scope, an AWS ARN only.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataSourceReference) -> dict:
    out: dict = {}
    import capo_context.types.connection_type

    out["type"] = capo_context.types.connection_type._serialize_cbor(value["type"])
    import capo_context.types.data_source_location

    out["location"] = capo_context.types.data_source_location._serialize_cbor(
        value["location"]
    )
    return out


def _deserialize_cbor(data: dict) -> DataSourceReference:
    out: DataSourceReference = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_context.types.connection_type

        out["type"] = capo_context.types.connection_type._deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast(
            "capo_context.types.connection_type.ConnectionType", ""
        )
    if data.get("location") is not None:
        import capo_context.types.data_source_location

        out["location"] = capo_context.types.data_source_location._deserialize_cbor(
            data["location"]
        )
    else:
        raise DeserializationError("DataSourceReference.location required")
    return out
