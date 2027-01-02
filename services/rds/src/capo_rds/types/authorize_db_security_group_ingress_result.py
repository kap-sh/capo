"""Generated from Smithy shape ``com.amazonaws.rds#AuthorizeDBSecurityGroupIngressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_security_group


class AuthorizeDBSecurityGroupIngressResult(TypedDict, closed=True):
    db_security_group: NotRequired["capo_rds.types.db_security_group.DBSecurityGroup"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AuthorizeDBSecurityGroupIngressResult:
    out: AuthorizeDBSecurityGroupIngressResult = {}  # type: ignore[typeddict-item]
    child_db_security_group = el.find("DBSecurityGroup")
    if child_db_security_group is not None:
        import capo_rds.types.db_security_group

        out["db_security_group"] = capo_rds.types.db_security_group._deserialize_query(
            child_db_security_group
        )
    return out
