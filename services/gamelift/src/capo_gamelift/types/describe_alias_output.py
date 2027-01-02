"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeAliasOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.alias


class DescribeAliasOutput(TypedDict, closed=True):
    alias: NotRequired["capo_gamelift.types.alias.Alias"]
    """<p>The requested alias resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAliasOutput:
    out: DescribeAliasOutput = {}  # type: ignore[typeddict-item]
    if data.get("Alias") is not None:
        import capo_gamelift.types.alias

        out["alias"] = capo_gamelift.types.alias._deserialize_aws_json_1_1(
            data["Alias"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeAliasOutput:
    out: DescribeAliasOutput = {}  # type: ignore[typeddict-item]
    if data.get("Alias") is not None:
        import capo_gamelift.types.alias

        out["alias"] = capo_gamelift.types.alias._deserialize_cbor(data["Alias"])
    return out
