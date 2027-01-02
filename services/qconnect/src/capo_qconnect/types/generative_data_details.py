"""Generated from Smithy shape ``com.amazonaws.qconnect#GenerativeDataDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_qconnect.types.data_summary_list
    import capo_qconnect.types.ranking_data
    import capo_qconnect.types.sensitive_string


class GenerativeDataDetails(TypedDict, closed=True):
    completion: "capo_qconnect.types.sensitive_string.SensitiveString"
    """<p>The LLM response.</p>"""
    references: "capo_qconnect.types.data_summary_list.DataSummaryList"
    """<p>The references used to generative the LLM response.</p>"""
    ranking_data: "capo_qconnect.types.ranking_data.RankingData"
    """<p>Details about the generative content ranking data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerativeDataDetails:
    out: GenerativeDataDetails = {}  # type: ignore[typeddict-item]
    if data.get("completion") is not None:
        out["completion"] = data["completion"]
    else:
        out["completion"] = ""
    if data.get("references") is not None:
        import capo_qconnect.types.data_summary_list

        out["references"] = capo_qconnect.types.data_summary_list._deserialize_json(
            data["references"]
        )
    else:
        out["references"] = []
    if data.get("rankingData") is not None:
        import capo_qconnect.types.ranking_data

        out["ranking_data"] = capo_qconnect.types.ranking_data._deserialize_json(
            data["rankingData"]
        )
    else:
        raise DeserializationError("GenerativeDataDetails.ranking_data required")
    return out


def _redact_sensitive(value: GenerativeDataDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "completion" in value:
        out["completion"] = "*** Sensitive Data Redacted ***"
    if "references" in value:
        import capo_qconnect.types.data_summary_list

        out["references"] = capo_qconnect.types.data_summary_list._redact_sensitive(
            value["references"]
        )
    return out
