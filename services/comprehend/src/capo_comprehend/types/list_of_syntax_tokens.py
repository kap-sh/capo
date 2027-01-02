"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfSyntaxTokens``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.syntax_token

ListOfSyntaxTokens: TypeAlias = list["capo_comprehend.types.syntax_token.SyntaxToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfSyntaxTokens:
    import capo_comprehend.types.syntax_token

    out: ListOfSyntaxTokens = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.syntax_token._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfSyntaxTokens:
    import capo_comprehend.types.syntax_token

    out: ListOfSyntaxTokens = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.syntax_token._deserialize_cbor(item))
    return out
