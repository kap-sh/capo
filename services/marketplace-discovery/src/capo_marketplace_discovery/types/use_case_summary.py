"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.use_case_summary_list


class UseCaseSummary(TypedDict, closed=True):
    use_cases: (
        "capo_marketplace_discovery.types.use_case_summary_list.UseCaseSummaryList"
    )
    """<p>The use cases, in the order the seller defined them.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UseCaseSummary) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.use_case_summary_list

    out["useCases"] = (
        capo_marketplace_discovery.types.use_case_summary_list.serialize_json(
            value["use_cases"]
        )
    )
    return out


def deserialize_json(data: dict) -> UseCaseSummary:
    out: UseCaseSummary = {}  # type: ignore[typeddict-item]
    if data.get("useCases") is not None:
        import capo_marketplace_discovery.types.use_case_summary_list

        out["use_cases"] = (
            capo_marketplace_discovery.types.use_case_summary_list.deserialize_json(
                data["useCases"]
            )
        )
    else:
        out["use_cases"] = []
    return out
