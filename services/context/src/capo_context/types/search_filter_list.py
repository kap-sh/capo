"""Generated from Smithy shape ``com.amazonaws.context#SearchFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.search_filter

SearchFilterList: TypeAlias = list["capo_context.types.search_filter.SearchFilter"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SearchFilterList) -> list:
    import capo_context.types.search_filter

    out: list = []
    for item in value:
        out.append(capo_context.types.search_filter._serialize_cbor(item))
    return out


def _redact_sensitive(value: SearchFilterList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
