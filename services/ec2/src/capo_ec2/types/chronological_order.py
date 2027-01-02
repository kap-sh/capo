"""Generated from Smithy shape ``com.amazonaws.ec2#ChronologicalOrder``."""

from typing import Literal, TypeAlias

"""<p>The chronological order for returning results.</p>"""
ChronologicalOrder: TypeAlias = Literal[
    "forward",
    "reverse",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: ChronologicalOrder) -> str:
    return value


def _serialize_ec2_query(
    value: ChronologicalOrder, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
