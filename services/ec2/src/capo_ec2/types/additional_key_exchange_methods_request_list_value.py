"""Generated from Smithy shape ``com.amazonaws.ec2#AdditionalKeyExchangeMethodsRequestListValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer


class AdditionalKeyExchangeMethodsRequestListValue(TypedDict, closed=True):
    value: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The key exchange method number.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AdditionalKeyExchangeMethodsRequestListValue,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))
