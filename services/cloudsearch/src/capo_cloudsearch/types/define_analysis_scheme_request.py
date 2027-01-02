"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DefineAnalysisSchemeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.analysis_scheme
    import capo_cloudsearch.types.domain_name


class DefineAnalysisSchemeRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    analysis_scheme: "capo_cloudsearch.types.analysis_scheme.AnalysisScheme"


# --- awsQuery ser/de ---
def _serialize_query(
    value: DefineAnalysisSchemeRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    import capo_cloudsearch.types.analysis_scheme

    capo_cloudsearch.types.analysis_scheme._serialize_query(
        value["analysis_scheme"], pairs, f"{key_prefix}AnalysisScheme"
    )
