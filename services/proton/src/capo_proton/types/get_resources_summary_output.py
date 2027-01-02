"""Generated from Smithy shape ``com.amazonaws.proton#GetResourcesSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.counts_summary


class GetResourcesSummaryOutput(TypedDict, closed=True):
    counts: "capo_proton.types.counts_summary.CountsSummary"
    """<p>Summary counts of each Proton resource type.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetResourcesSummaryOutput:
    out: GetResourcesSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("counts") is not None:
        import capo_proton.types.counts_summary

        out["counts"] = capo_proton.types.counts_summary._deserialize_aws_json_1_0(
            data["counts"]
        )
    else:
        raise DeserializationError("GetResourcesSummaryOutput.counts required")
    return out
