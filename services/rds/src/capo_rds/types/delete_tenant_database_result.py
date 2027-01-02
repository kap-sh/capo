"""Generated from Smithy shape ``com.amazonaws.rds#DeleteTenantDatabaseResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.tenant_database


class DeleteTenantDatabaseResult(TypedDict, closed=True):
    tenant_database: NotRequired["capo_rds.types.tenant_database.TenantDatabase"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteTenantDatabaseResult:
    out: DeleteTenantDatabaseResult = {}  # type: ignore[typeddict-item]
    child_tenant_database = el.find("TenantDatabase")
    if child_tenant_database is not None:
        import capo_rds.types.tenant_database

        out["tenant_database"] = capo_rds.types.tenant_database._deserialize_query(
            child_tenant_database
        )
    return out


def _redact_sensitive(value: DeleteTenantDatabaseResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tenant_database" in value:
        import capo_rds.types.tenant_database

        out["tenant_database"] = capo_rds.types.tenant_database._redact_sensitive(
            value["tenant_database"]
        )
    return out
