"""Generated from Smithy shape ``com.amazonaws.redshift#AccountsWithRestoreAccessList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.account_with_restore_access

AccountsWithRestoreAccessList: TypeAlias = list[
    "capo_redshift.types.account_with_restore_access.AccountWithRestoreAccess"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AccountsWithRestoreAccessList:
    import capo_redshift.types.account_with_restore_access

    out: AccountsWithRestoreAccessList = []
    for child in el.findall("AccountWithRestoreAccess"):
        out.append(
            capo_redshift.types.account_with_restore_access._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AccountsWithRestoreAccessList:
    import capo_redshift.types.account_with_restore_access

    out: AccountsWithRestoreAccessList = []
    for child in parent.findall(tag):
        out.append(
            capo_redshift.types.account_with_restore_access._deserialize_query(child)
        )
    return out
