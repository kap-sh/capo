"""Generated from Smithy shape ``com.amazonaws.support#Service``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.category_list
    import capo_support.types.service_code
    import capo_support.types.service_name


class Service(TypedDict, closed=True):
    code: NotRequired["capo_support.types.service_code.ServiceCode"]
    """<p>The code for an Amazon Web Services service returned by the <a>DescribeServices</a> response. The <code>name</code> element contains the corresponding friendly name.</p>"""
    name: NotRequired["capo_support.types.service_name.ServiceName"]
    """<p>The friendly name for an Amazon Web Services service. The <code>code</code> element contains the corresponding code.</p>"""
    categories: NotRequired["capo_support.types.category_list.CategoryList"]
    """<p>A list of categories that describe the type of support issue a case describes. Categories consist of a category name and a category code. Category names and codes are passed to Amazon Web Services Support when you call <a>CreateCase</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Service:
    out: Service = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("categories") is not None:
        import capo_support.types.category_list

        out["categories"] = capo_support.types.category_list._deserialize_aws_json_1_1(
            data["categories"]
        )
    return out
