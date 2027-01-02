"""Generated from Smithy shape ``com.amazonaws.glacier#GetDataRetrievalPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.data_retrieval_policy


class GetDataRetrievalPolicyOutput(TypedDict, closed=True):
    policy: NotRequired["capo_glacier.types.data_retrieval_policy.DataRetrievalPolicy"]
    """<p>Contains the returned data retrieval policy in JSON format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataRetrievalPolicyOutput:
    out: GetDataRetrievalPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_glacier.types.data_retrieval_policy

        out["policy"] = capo_glacier.types.data_retrieval_policy._deserialize_json(
            data["Policy"]
        )
    return out
