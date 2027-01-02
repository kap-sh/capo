"""Generated from Smithy shape ``com.amazonaws.rds#ResyncIntegrationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.integration_identifier
    import capo_rds.types.table_identifier_list


class ResyncIntegrationMessage(TypedDict, closed=True):
    integration_identifier: (
        "capo_rds.types.integration_identifier.IntegrationIdentifier"
    )
    """<p>The unique identifier of the integration to resynchronize.</p>"""
    tables: NotRequired["capo_rds.types.table_identifier_list.TableIdentifierList"]
    """<p>The tables to resynchronize. Each entry is <code>database.schema.table</code>, <code>database.schema.*</code>, or <code>database.*.*</code>. You can specify up to 99 entries. Specify either <code>Tables</code> or <code>FullResync</code>, but not both.</p>"""
    full_resync: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to resynchronize all tables in the integration. Specify either <code>FullResync</code> or <code>Tables</code>, but not both.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResyncIntegrationMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}IntegrationIdentifier", str(value["integration_identifier"]))
    )
    if "tables" in value:
        import capo_rds.types.table_identifier_list

        capo_rds.types.table_identifier_list._serialize_query(
            value["tables"], pairs, f"{key_prefix}Tables"
        )
    if "full_resync" in value:
        pairs.append(
            (f"{key_prefix}FullResync", "true" if value["full_resync"] else "false")
        )
