"""Generated from Smithy shape ``com.amazonaws.context#SearchFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.search_filter

SearchFilterList: TypeAlias = list["capo_context.types.search_filter.SearchFilter"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SearchFilterList) -> list:
    import capo_context.types.search_filter

    out: list = []
    for item in value:
        out.append(capo_context.types.search_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SearchFilterList:
    import capo_context.types.search_filter

    out: SearchFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.search_filter.deserialize_cbor(item))
    return out


def redact_sensitive(value: SearchFilterList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
