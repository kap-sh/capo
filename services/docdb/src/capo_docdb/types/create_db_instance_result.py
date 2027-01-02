"""Generated from Smithy shape ``com.amazonaws.docdb#CreateDBInstanceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.db_instance


class CreateDBInstanceResult(TypedDict, closed=True):
    db_instance: NotRequired["capo_docdb.types.db_instance.DBInstance"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateDBInstanceResult:
    out: CreateDBInstanceResult = {}  # type: ignore[typeddict-item]
    child_db_instance = el.find("DBInstance")
    if child_db_instance is not None:
        import capo_docdb.types.db_instance

        out["db_instance"] = capo_docdb.types.db_instance._deserialize_query(
            child_db_instance
        )
    return out
