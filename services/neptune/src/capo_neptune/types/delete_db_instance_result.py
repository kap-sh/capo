"""Generated from Smithy shape ``com.amazonaws.neptune#DeleteDBInstanceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_instance


class DeleteDBInstanceResult(TypedDict, closed=True):
    db_instance: NotRequired["capo_neptune.types.db_instance.DBInstance"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DeleteDBInstanceResult:
    out: DeleteDBInstanceResult = {}  # type: ignore[typeddict-item]
    child_db_instance = el.find("DBInstance")
    if child_db_instance is not None:
        import capo_neptune.types.db_instance

        out["db_instance"] = capo_neptune.types.db_instance._deserialize_query(
            child_db_instance
        )
    return out
