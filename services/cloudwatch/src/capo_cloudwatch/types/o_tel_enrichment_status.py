"""Generated from Smithy shape ``com.amazonaws.cloudwatch#OTelEnrichmentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

"""<p>The status of OTel enrichment for the account.</p>"""
OTelEnrichmentStatus: TypeAlias = Literal[
    "Running",
    "Stopped",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> OTelEnrichmentStatus:
    return cast(OTelEnrichmentStatus, data)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> OTelEnrichmentStatus:
    return cast(OTelEnrichmentStatus, text)


def _deserialize_query(el: Element) -> OTelEnrichmentStatus:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> OTelEnrichmentStatus:
    return cast(OTelEnrichmentStatus, data)
