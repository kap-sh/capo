"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DefineSuggesterRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name
    import capo_cloudsearch.types.suggester


class DefineSuggesterRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    suggester: "capo_cloudsearch.types.suggester.Suggester"


# --- awsQuery ser/de ---
def _serialize_query(
    value: DefineSuggesterRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    import capo_cloudsearch.types.suggester

    capo_cloudsearch.types.suggester._serialize_query(
        value["suggester"], pairs, f"{key_prefix}Suggester"
    )
