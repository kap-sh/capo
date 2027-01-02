"""Generated from Smithy shape ``com.amazonaws.rds#TenantDatabasePendingModifiedValues``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.sensitive_string
    import capo_rds.types.string


class TenantDatabasePendingModifiedValues(TypedDict, closed=True):
    master_user_password: NotRequired["capo_rds.types.sensitive_string.SensitiveString"]
    """<p>The master password for the tenant database.</p>"""
    tenant_db_name: NotRequired["capo_rds.types.string.String"]
    """<p>The name of the tenant database.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TenantDatabasePendingModifiedValues:
    out: TenantDatabasePendingModifiedValues = {}  # type: ignore[typeddict-item]
    child_master_user_password = el.find("MasterUserPassword")
    if child_master_user_password is not None:
        out["master_user_password"] = str(child_master_user_password.text or "")
    child_tenant_db_name = el.find("TenantDBName")
    if child_tenant_db_name is not None:
        out["tenant_db_name"] = str(child_tenant_db_name.text or "")
    return out


def _redact_sensitive(value: TenantDatabasePendingModifiedValues) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "master_user_password" in value:
        out["master_user_password"] = "*** Sensitive Data Redacted ***"
    return out
