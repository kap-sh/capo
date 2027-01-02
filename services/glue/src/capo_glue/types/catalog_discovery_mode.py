"""Generated from Smithy shape ``com.amazonaws.glue#CatalogDiscoveryMode``."""

from typing import Literal, TypeAlias, cast

"""<p>Whether business context and search is turned on for a Data Catalog.</p>"""
CatalogDiscoveryMode: TypeAlias = Literal[
    "OPTED_IN",
    "OPTED_OUT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogDiscoveryMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CatalogDiscoveryMode:
    return cast(CatalogDiscoveryMode, data)
