"""Generated from Smithy shape ``com.amazonaws.rds#AccountQuotaList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.account_quota

AccountQuotaList: TypeAlias = list["capo_rds.types.account_quota.AccountQuota"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AccountQuotaList:
    import capo_rds.types.account_quota

    out: AccountQuotaList = []
    for child in el.findall("AccountQuota"):
        out.append(capo_rds.types.account_quota._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AccountQuotaList:
    import capo_rds.types.account_quota

    out: AccountQuotaList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.account_quota._deserialize_query(child))
    return out
