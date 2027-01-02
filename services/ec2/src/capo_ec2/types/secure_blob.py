"""Generated from Smithy shape ``com.amazonaws.ec2#SecureBlob``."""

import base64
from typing import TypeAlias

from capo_ec2._protocol.xml import Element

SecureBlob: TypeAlias = bytes


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SecureBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def _from_ec2_query_text(text: str) -> SecureBlob:
    return base64.b64decode(text)


def _serialize_ec2_query(
    value: SecureBlob, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> SecureBlob:
    return _from_ec2_query_text(el.text or "")
