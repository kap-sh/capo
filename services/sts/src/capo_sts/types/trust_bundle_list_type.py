"""Generated from Smithy shape ``com.amazonaws.sts#trustBundleListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.trust_bundle_entry

trustBundleListType: TypeAlias = list[
    "capo_sts.types.trust_bundle_entry.TrustBundleEntry"
]


# --- awsQuery ser/de ---
def serialize_query(
    value: trustBundleListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.trust_bundle_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.trust_bundle_entry.serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def deserialize_query(el: Element) -> trustBundleListType:
    import capo_sts.types.trust_bundle_entry

    out: trustBundleListType = []
    for child in el.findall("member"):
        out.append(capo_sts.types.trust_bundle_entry.deserialize_query(child))
    return out


def serialize_query_flat(
    value: trustBundleListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.trust_bundle_entry

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.trust_bundle_entry.serialize_query(item, pairs, f"{prefix}.{n}")


def deserialize_query_flat(parent: Element, tag: str) -> trustBundleListType:
    import capo_sts.types.trust_bundle_entry

    out: trustBundleListType = []
    for child in parent.findall(tag):
        out.append(capo_sts.types.trust_bundle_entry.deserialize_query(child))
    return out
