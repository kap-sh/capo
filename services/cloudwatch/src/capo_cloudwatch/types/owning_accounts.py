"""Generated from Smithy shape ``com.amazonaws.cloudwatch#OwningAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.account_id

OwningAccounts: TypeAlias = list["capo_cloudwatch.types.account_id.AccountId"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OwningAccounts:
    return [item for item in data if item is not None]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OwningAccounts:
    out: OwningAccounts = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> OwningAccounts:
    out: OwningAccounts = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OwningAccounts:
    return [item for item in data if item is not None]
