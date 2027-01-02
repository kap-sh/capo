"""Generated from Smithy shape ``com.amazonaws.iam#mfaDeviceListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.mfa_device

mfaDeviceListType: TypeAlias = list["capo_iam.types.mfa_device.MFADevice"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> mfaDeviceListType:
    import capo_iam.types.mfa_device

    out: mfaDeviceListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.mfa_device._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> mfaDeviceListType:
    import capo_iam.types.mfa_device

    out: mfaDeviceListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.mfa_device._deserialize_query(child))
    return out
