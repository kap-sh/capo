"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ConfigurableAction``."""

from typing import Literal, TypeAlias, cast

"""<p>A capability that you can turn on when you attach a version, such as FILTER or OBSERVE. Each capability needs a minimum permission.</p>"""
ConfigurableAction: TypeAlias = Literal[
    "FILTER",
    "ENRICH_REQUEST_EXT",
    "ENRICH_REQUEST_HEADERS",
    "OBSERVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConfigurableAction) -> str:
    return value


def _deserialize_json(data: str) -> ConfigurableAction:
    return cast(ConfigurableAction, data)
