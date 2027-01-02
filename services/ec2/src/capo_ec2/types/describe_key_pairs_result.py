"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeKeyPairsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.key_pair_list


class DescribeKeyPairsResult(TypedDict, closed=True):
    key_pairs: NotRequired["capo_ec2.types.key_pair_list.KeyPairList"]
    """<p>Information about the key pairs.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeKeyPairsResult:
    out: DescribeKeyPairsResult = {}  # type: ignore[typeddict-item]
    child_key_pairs = el.find("keySet")
    if child_key_pairs is not None:
        import capo_ec2.types.key_pair_list

        out["key_pairs"] = capo_ec2.types.key_pair_list._deserialize_ec2_query(
            child_key_pairs
        )
    return out
