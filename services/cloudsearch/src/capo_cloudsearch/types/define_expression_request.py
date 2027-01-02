"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DefineExpressionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name
    import capo_cloudsearch.types.expression


class DefineExpressionRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    expression: "capo_cloudsearch.types.expression.Expression"


# --- awsQuery ser/de ---
def _serialize_query(
    value: DefineExpressionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    import capo_cloudsearch.types.expression

    capo_cloudsearch.types.expression._serialize_query(
        value["expression"], pairs, f"{key_prefix}Expression"
    )
