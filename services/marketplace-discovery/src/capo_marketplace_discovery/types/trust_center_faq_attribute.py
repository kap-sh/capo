"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterFaqAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string


class TrustCenterFaqAttribute(TypedDict, closed=True):
    question: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The question.</p>"""
    answer: "str"
    """<p>The answer.</p>"""
    subject_area: NotRequired[
        "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    ]
    """<p>The subject area of the question.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TrustCenterFaqAttribute) -> dict:
    out: dict = {}
    out["question"] = value["question"]
    out["answer"] = value["answer"]
    if "subject_area" in value:
        out["subjectArea"] = value["subject_area"]
    return out


def deserialize_json(data: dict) -> TrustCenterFaqAttribute:
    out: TrustCenterFaqAttribute = {}  # type: ignore[typeddict-item]
    if data.get("question") is not None:
        out["question"] = data["question"]
    else:
        out["question"] = ""
    if data.get("answer") is not None:
        out["answer"] = data["answer"]
    else:
        out["answer"] = ""
    if data.get("subjectArea") is not None:
        out["subject_area"] = data["subjectArea"]
    return out
