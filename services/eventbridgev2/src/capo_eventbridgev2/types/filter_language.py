"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#FilterLanguage``."""

from typing import Literal, TypeAlias, cast

"""<p>Language used for filter pattern matching.</p>"""
FilterLanguage: TypeAlias = Literal["EVENT_BRIDGE_PATTERN",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterLanguage) -> str:
    return value


def _deserialize_cbor(data: str) -> FilterLanguage:
    return cast(FilterLanguage, data)
