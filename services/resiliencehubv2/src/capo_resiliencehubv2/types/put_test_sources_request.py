"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#PutTestSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.test_id
    import capo_resiliencehubv2.types.test_source_input_list


class PutTestSourcesRequest(TypedDict, closed=True):
    test_id: "capo_resiliencehubv2.types.test_id.TestId"
    """<p>The identifier of the test to add sources to.</p>"""
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service the test belongs to.</p>"""
    test_sources: (
        "capo_resiliencehubv2.types.test_source_input_list.TestSourceInputList"
    )
    """<p>The monitoring sources to add or update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTestSourcesRequest) -> dict:
    out: dict = {}
    out["testId"] = value["test_id"]
    out["serviceArn"] = value["service_arn"]
    import capo_resiliencehubv2.types.test_source_input_list

    out["testSources"] = (
        capo_resiliencehubv2.types.test_source_input_list._serialize_json(
            value["test_sources"]
        )
    )
    return out
