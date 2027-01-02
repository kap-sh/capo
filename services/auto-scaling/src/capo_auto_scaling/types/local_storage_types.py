"""Generated from Smithy shape ``com.amazonaws.autoscaling#LocalStorageTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.local_storage_type

LocalStorageTypes: TypeAlias = list[
    "capo_auto_scaling.types.local_storage_type.LocalStorageType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LocalStorageTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.local_storage_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.local_storage_type._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> LocalStorageTypes:
    import capo_auto_scaling.types.local_storage_type

    out: LocalStorageTypes = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.local_storage_type._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: LocalStorageTypes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.local_storage_type

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.local_storage_type._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> LocalStorageTypes:
    import capo_auto_scaling.types.local_storage_type

    out: LocalStorageTypes = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.local_storage_type._deserialize_query(child))
    return out
