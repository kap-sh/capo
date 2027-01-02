"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListTestsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.tests


class ListTestsResult(TypedDict, closed=True):
    tests: NotRequired["capo_device_farm.types.tests.Tests"]
    """<p>Information about the tests.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTestsResult:
    out: ListTestsResult = {}  # type: ignore[typeddict-item]
    if data.get("tests") is not None:
        import capo_device_farm.types.tests

        out["tests"] = capo_device_farm.types.tests._deserialize_aws_json_1_1(
            data["tests"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
