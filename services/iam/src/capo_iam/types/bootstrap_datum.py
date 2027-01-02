"""Generated from Smithy shape ``com.amazonaws.iam#BootstrapDatum``."""

import base64
from typing import TypeAlias

from capo_iam._protocol.xml import Element

BootstrapDatum: TypeAlias = bytes


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> BootstrapDatum:
    return base64.b64decode(text)


def _deserialize_query(el: Element) -> BootstrapDatum:
    return _from_query_text(el.text or "")
