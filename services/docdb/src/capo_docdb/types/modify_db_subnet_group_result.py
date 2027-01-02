"""Generated from Smithy shape ``com.amazonaws.docdb#ModifyDBSubnetGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.db_subnet_group


class ModifyDBSubnetGroupResult(TypedDict, closed=True):
    db_subnet_group: NotRequired["capo_docdb.types.db_subnet_group.DBSubnetGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyDBSubnetGroupResult:
    out: ModifyDBSubnetGroupResult = {}  # type: ignore[typeddict-item]
    child_db_subnet_group = el.find("DBSubnetGroup")
    if child_db_subnet_group is not None:
        import capo_docdb.types.db_subnet_group

        out["db_subnet_group"] = capo_docdb.types.db_subnet_group._deserialize_query(
            child_db_subnet_group
        )
    return out
